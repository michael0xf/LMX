# Документы BSON

Библиотека libbson обрабатывает двоичные документы BSON. [Клиент MongoDB](db-mongodb.ru.md#example) возвращает их в виде Extended JSON.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.bson`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| libbson | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L17682) | Построение, обход и проверка BSON, включая Decimal128, OID и векторные значения. |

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

- [`document.bson\bson_array_builder_append_array`](../../docs/core_catalog/bindings/document.lm2#L19039)

  **Форма вызова [`bson_array_builder_append_array`](../../docs/core_catalog/bindings/document.lm2#L19039):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_array(input_bab input_array)
  ```

  **Реализация C:** [bson.c:2599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2599)

  Источник: [bson.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-597) · [LMX adapter: document.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19030) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19030)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ada667ccff964679).

  <a id="reading-method-capi_ada667ccff964679"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L19080)

  **Форма вызова [`bson_array_builder_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L19080):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_array_builder_begin(input_bab input_child)
  ```

  **Реализация C:** [bson.c:2818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2818)

  Источник: [bson.h:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1262) · [LMX adapter: document.lm2:19071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19071) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5c25ab3cfc0c7ece).

  <a id="reading-method-capi_5c25ab3cfc0c7ece"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L21037)

  **Форма вызова [`bson_array_builder_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L21037):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_array_builder_end(input_bab input_child)
  ```

  **Реализация C:** [bson.c:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2824)

  Источник: [bson.h:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1268) · [LMX adapter: document.lm2:21029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21029) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1364a91bc3c4e77f).

  <a id="reading-method-capi_1364a91bc3c4e77f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L19004)

  **Форма вызова [`bson_array_builder_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L19004):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_array_from_vector(input_bab input_iter)
  ```

  **Реализация C:** [bson.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2606)

  Источник: [bson.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-616) · [LMX adapter: document.lm2:18995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18995) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_927350e4683dedc4).

  <a id="reading-method-capi_927350e4683dedc4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_binary`](../../docs/core_catalog/bindings/document.lm2#L18768)

  **Форма вызова [`bson_array_builder_append_binary`](../../docs/core_catalog/bindings/document.lm2#L18768):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_binary(input_bab input_subtype input_binary input_length)
  ```

  **Реализация C:** [bson.c:2613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2613)

  Источник: [bson.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-638) · [LMX adapter: document.lm2:18756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18756) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2dd22ac80be014e1).

  <a id="reading-method-capi_2dd22ac80be014e1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L18785)

  **Форма вызова [`bson_array_builder_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L18785):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_binary_uninit(input_bab input_subtype input_binary input_length)
  ```

  **Реализация C:** [bson.c:2623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2623)

  Источник: [bson.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-662) · [LMX adapter: document.lm2:18773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18773) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_94b88d2df2cdbbbe).

  <a id="reading-method-capi_94b88d2df2cdbbbe"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_bool`](../../docs/core_catalog/bindings/document.lm2#L18942)

  **Форма вызова [`bson_array_builder_append_bool`](../../docs/core_catalog/bindings/document.lm2#L18942):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_bool(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2633)

  Источник: [bson.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-683) · [LMX adapter: document.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18934) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b809e34ea9bed012).

  <a id="reading-method-capi_b809e34ea9bed012"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_code`](../../docs/core_catalog/bindings/document.lm2#L18798)

  **Форма вызова [`bson_array_builder_append_code`](../../docs/core_catalog/bindings/document.lm2#L18798):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_code(input_bab input_javascript)
  ```

  **Реализация C:** [bson.c:2640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2640)

  Источник: [bson.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-702) · [LMX adapter: document.lm2:18790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18790) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_744621fcfc374fd4).

  <a id="reading-method-capi_744621fcfc374fd4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L18883)

  **Форма вызова [`bson_array_builder_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L18883):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_code_with_scope(input_bab input_javascript input_scope)
  ```

  **Реализация C:** [bson.c:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2647)

  Источник: [bson.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-723) · [LMX adapter: document.lm2:18872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18872) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a84c1cd60bef3251).

  <a id="reading-method-capi_a84c1cd60bef3251"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L18922)

  **Форма вызова [`bson_array_builder_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L18922):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_date_time(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2790)

  Источник: [bson.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1189) · [LMX adapter: document.lm2:18914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18914) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_82da6e1d320c24ca).

  <a id="reading-method-capi_82da6e1d320c24ca"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L18867)

  **Форма вызова [`bson_array_builder_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L18867):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_dbpointer(input_bab input_collection input_oid)
  ```

  **Реализация C:** [bson.c:2654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2654)

  Источник: [bson.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-743) · [LMX adapter: document.lm2:18857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18857) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1c5d02e3f433b13c).

  <a id="reading-method-capi_1c5d02e3f433b13c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L18990)

  **Форма вызова [`bson_array_builder_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L18990):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_decimal128(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2703)

  Источник: [bson.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-921) · [LMX adapter: document.lm2:18982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18982) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bf2bf15d5520b0d3).

  <a id="reading-method-capi_bf2bf15d5520b0d3"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_document`](../../docs/core_catalog/bindings/document.lm2#L19052)

  **Форма вызова [`bson_array_builder_append_document`](../../docs/core_catalog/bindings/document.lm2#L19052):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_document(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2668)

  Источник: [bson.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-779) · [LMX adapter: document.lm2:19043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19043) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d2f50ece0a4a49e3).

  <a id="reading-method-capi_d2f50ece0a4a49e3"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L18956)

  **Форма вызова [`bson_array_builder_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L18956):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_document_begin(input_bab input_child)
  ```

  **Реализация C:** [bson.c:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2675)

  Источник: [bson.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-804) · [LMX adapter: document.lm2:18947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18947) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_02519f4e88645b68).

  <a id="reading-method-capi_02519f4e88645b68"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L18964)

  **Форма вызова [`bson_array_builder_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L18964):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_document_end(input_bab input_child)
  ```

  **Реализация C:** [bson.c:2682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2682)

  Источник: [bson.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-820) · [LMX adapter: document.lm2:18947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18947) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f646393ffb18ced4).

  <a id="reading-method-capi_f646393ffb18ced4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_double`](../../docs/core_catalog/bindings/document.lm2#L18896)

  **Форма вызова [`bson_array_builder_append_double`](../../docs/core_catalog/bindings/document.lm2#L18896):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_double(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2661)

  Источник: [bson.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-760) · [LMX adapter: document.lm2:18888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18888) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2bc765e694217ebe).

  <a id="reading-method-capi_2bc765e694217ebe"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_int32`](../../docs/core_catalog/bindings/document.lm2#L18909)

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

  **Форма вызова [`bson_array_builder_append_int32`](../../docs/core_catalog/bindings/document.lm2#L18909):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_int32(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2689)

  Источник: [bson.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-885) · [LMX adapter: document.lm2:18901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18901) · [creating.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7313b4768635e3aa).

  <a id="reading-method-capi_7313b4768635e3aa"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_int64`](../../docs/core_catalog/bindings/document.lm2#L18929)

  **Форма вызова [`bson_array_builder_append_int64`](../../docs/core_catalog/bindings/document.lm2#L18929):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_int64(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2696)

  Источник: [bson.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-903) · [LMX adapter: document.lm2:18914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18914) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9827922c69fd775e).

  <a id="reading-method-capi_9827922c69fd775e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_iter`](../../docs/core_catalog/bindings/document.lm2#L19012)

  **Форма вызова [`bson_array_builder_append_iter`](../../docs/core_catalog/bindings/document.lm2#L19012):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_iter(input_bab input_iter)
  ```

  **Реализация C:** [bson.c:2710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2710)

  Источник: [bson.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-941) · [LMX adapter: document.lm2:18995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18995) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_15d022f970615990).

  <a id="reading-method-capi_15d022f970615990"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L21047)

  **Форма вызова [`bson_array_builder_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L21047):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_maxkey(input_bab)
  ```

  **Реализация C:** [bson.c:2724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2724)

  Источник: [bson.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-981) · [LMX adapter: document.lm2:21041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21041) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_75b6f878e5dc252a).

  <a id="reading-method-capi_75b6f878e5dc252a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L21053)

  **Форма вызова [`bson_array_builder_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L21053):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_minkey(input_bab)
  ```

  **Реализация C:** [bson.c:2717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2717)

  Источник: [bson.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-961) · [LMX adapter: document.lm2:21041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21041) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_75ddf02020f1d6d6).

  <a id="reading-method-capi_75ddf02020f1d6d6"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L21059)

  **Форма вызова [`bson_array_builder_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L21059):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_now_utc(input_bab)
  ```

  **Реализация C:** [bson.c:2797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2797)

  Источник: [bson.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1208) · [LMX adapter: document.lm2:21041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21041) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1813a6c5ed51c3b1).

  <a id="reading-method-capi_1813a6c5ed51c3b1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_null`](../../docs/core_catalog/bindings/document.lm2#L21065)

  **Форма вызова [`bson_array_builder_append_null`](../../docs/core_catalog/bindings/document.lm2#L21065):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_null(input_bab)
  ```

  <a id="worked-capi_987a0345c0bb7f75"></a>
  **Пример на LMX · `bson_array_builder_append_null`**

  Сохраним ответ `bson_array_builder_append_null` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document.bson\mongo_c_driver\bson_array_builder_append_null(bab)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bson.c:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2731)

  Источник: [bson.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-998) · [LMX adapter: document.lm2:21041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21041) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_987a0345c0bb7f75).

  <a id="reading-method-capi_987a0345c0bb7f75"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_oid`](../../docs/core_catalog/bindings/document.lm2#L19025)

  **Форма вызова [`bson_array_builder_append_oid`](../../docs/core_catalog/bindings/document.lm2#L19025):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_oid(input_bab input_oid)
  ```

  **Реализация C:** [bson.c:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2738)

  Источник: [bson.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1017) · [LMX adapter: document.lm2:19017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19017) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b80c74849c899d21).

  <a id="reading-method-capi_b80c74849c899d21"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_regex`](../../docs/core_catalog/bindings/document.lm2#L18812)

  **Форма вызова [`bson_array_builder_append_regex`](../../docs/core_catalog/bindings/document.lm2#L18812):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_regex(input_bab input_regex input_options)
  ```

  **Реализация C:** [bson.c:2745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2745)

  Источник: [bson.h:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1048) · [LMX adapter: document.lm2:18803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18803) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a170a646e14d11bb).

  <a id="reading-method-capi_a170a646e14d11bb"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L18852)

  **Форма вызова [`bson_array_builder_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L18852):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_regex_w_len(input_bab input_regex input_regex_length input_options)
  ```

  **Реализация C:** [bson.c:2752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2752)

  Источник: [bson.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1080) · [LMX adapter: document.lm2:18840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18840) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6d244af6a444dec0).

  <a id="reading-method-capi_6d244af6a444dec0"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L18827)

  **Форма вызова [`bson_array_builder_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L18827):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_symbol(input_bab input_value input_length)
  ```

  **Реализация C:** [bson.c:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2769)

  Источник: [bson.h:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1130) · [LMX adapter: document.lm2:18817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18817) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e333da4f0f148b7c).

  <a id="reading-method-capi_e333da4f0f148b7c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L19106)

  **Форма вызова [`bson_array_builder_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L19106):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_time_t(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2776)

  Источник: [bson.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1151) · [LMX adapter: document.lm2:19098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19098) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_02f36d7e30c2a10a).

  <a id="reading-method-capi_02f36d7e30c2a10a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L19120)

  **Форма вызова [`bson_array_builder_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L19120):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_timestamp(input_bab input_timestamp input_increment)
  ```

  **Реализация C:** [bson.c:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2804)

  Источник: [bson.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1232) · [LMX adapter: document.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19111) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_27818f210082feaf).

  <a id="reading-method-capi_27818f210082feaf"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L19093)

  **Форма вызова [`bson_array_builder_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L19093):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_timeval(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2783)

  Источник: [bson.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1170) · [LMX adapter: document.lm2:19085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19085) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_57c8cb9d5b173f1e).

  <a id="reading-method-capi_57c8cb9d5b173f1e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L21071)

  **Форма вызова [`bson_array_builder_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L21071):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_undefined(input_bab)
  ```

  **Реализация C:** [bson.c:2811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2811)

  Источник: [bson.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1251) · [LMX adapter: document.lm2:21041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21041) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_895a48be22855a86).

  <a id="reading-method-capi_895a48be22855a86"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L18835)

  **Форма вызова [`bson_array_builder_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L18835):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_utf8(input_bab input_value input_length)
  ```

  **Реализация C:** [bson.c:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2762)

  Источник: [bson.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1106) · [LMX adapter: document.lm2:18817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18817) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_17cef4508d5295d1).

  <a id="reading-method-capi_17cef4508d5295d1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_value`](../../docs/core_catalog/bindings/document.lm2#L19066)

  **Форма вызова [`bson_array_builder_append_value`](../../docs/core_catalog/bindings/document.lm2#L19066):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_value(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2592)

  Источник: [bson.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-577) · [LMX adapter: document.lm2:19057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19057) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_48ac620a98d1d7dd).

  <a id="reading-method-capi_48ac620a98d1d7dd"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_vector_elements`](../../docs/core_catalog/bindings/document.lm2#L20912)

  **Форма вызова [`bson_array_builder_append_vector_elements`](../../docs/core_catalog/bindings/document.lm2#L20912):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_vector_elements(input_builder input_iter)
  ```

  **Реализация C:** [bson-vector.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-602)

  Источник: [bson-vector.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-193) · [LMX adapter: document.lm2:20903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20903) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_018836c37459d594).

  <a id="reading-method-capi_018836c37459d594"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_vector_float32_elements`](../../docs/core_catalog/bindings/document.lm2#L20872)

  **Форма вызова [`bson_array_builder_append_vector_float32_elements`](../../docs/core_catalog/bindings/document.lm2#L20872):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_vector_float32_elements(input_builder input_view)
  ```

  **Реализация C:** [bson-vector.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-570)

  Источник: [bson-vector.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-185) · [LMX adapter: document.lm2:20864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20864) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4f1d6d129e0f4981).

  <a id="reading-method-capi_4f1d6d129e0f4981"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_vector_int8_elements`](../../docs/core_catalog/bindings/document.lm2#L20885)

  **Форма вызова [`bson_array_builder_append_vector_int8_elements`](../../docs/core_catalog/bindings/document.lm2#L20885):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_vector_int8_elements(input_builder input_view)
  ```

  **Реализация C:** [bson-vector.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-553)

  Источник: [bson-vector.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-181) · [LMX adapter: document.lm2:20877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20877) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8ce0626cbfc14827).

  <a id="reading-method-capi_8ce0626cbfc14827"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_append_vector_packed_bit_elements`](../../docs/core_catalog/bindings/document.lm2#L20898)

  **Форма вызова [`bson_array_builder_append_vector_packed_bit_elements`](../../docs/core_catalog/bindings/document.lm2#L20898):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_append_vector_packed_bit_elements(input_builder input_view)
  ```

  **Реализация C:** [bson-vector.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-585)

  Источник: [bson-vector.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-189) · [LMX adapter: document.lm2:20890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20890) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_02db472fe81aa4f8).

  <a id="reading-method-capi_02db472fe81aa4f8"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_build`](../../docs/core_catalog/bindings/document.lm2#L18977)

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

  **Форма вызова [`bson_array_builder_build`](../../docs/core_catalog/bindings/document.lm2#L18977):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_build(input_bab input_out)
  ```

  **Реализация C:** [bson.c:2831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2831)

  Источник: [bson.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-566) · [LMX adapter: document.lm2:18968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18968) · [creating.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cde2fb8373c7681f).

  <a id="reading-method-capi_cde2fb8373c7681f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_destroy`](../../docs/core_catalog/bindings/document.lm2#L21080)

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

  **Форма вызова [`bson_array_builder_destroy`](../../docs/core_catalog/bindings/document.lm2#L21080):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_destroy(input_bab)
  ```

  **Реализация C:** [bson.c:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2844)

  Источник: [bson.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-569) · [LMX adapter: document.lm2:21075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21075) · [creating.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f1af81c47ed0e607).

  <a id="reading-method-capi_f1af81c47ed0e607"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_builder_new`](../../docs/core_catalog/bindings/document.lm2#L20990)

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

  **Форма вызова [`bson_array_builder_new`](../../docs/core_catalog/bindings/document.lm2#L20990):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_builder_new()
  ```

  **Реализация C:** [bson.c:2546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2546)

  Источник: [bson.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-557) · [LMX adapter: document.lm2:20983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20983) · [bson.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-561) · [LMX adapter: document.lm2:20983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20983)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c4b770e8779e3486).

  <a id="reading-method-capi_c4b770e8779e3486"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

### Плотные векторные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `iter` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `key_length` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `view_out`, `view`, `element_count` | Представление плотного вектора и массив элементов. element_count и vector_offset_elements измеряются в элементах; view_out получает созданное представление. |
| `binary_data`, `binary_data_len` | Двоичное или упакованное представление вектора. Длины и смещения с bytes/byte измеряются в байтах, отдельно от количества логических элементов. |

- [`document.bson\bson_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L19875)

  **Форма вызова [`bson_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L19875):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_array_from_vector(input_bson input_key input_key_length input_iter)
  ```

  **Реализация C:** [bson-vector.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-678)

  Источник: [bson.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-611) · [LMX adapter: document.lm2:19864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19864) · [bson.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-601) · [LMX adapter: document.lm2:19864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19864)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_288d72de02d1e680).

  <a id="reading-method-capi_288d72de02d1e680"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_array_from_vector_float32`](../../docs/core_catalog/bindings/document.lm2#L19595)

  **Форма вызова [`bson_append_array_from_vector_float32`](../../docs/core_catalog/bindings/document.lm2#L19595):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_array_from_vector_float32(input_bson input_key input_key_length input_view)
  ```

  **Реализация C:** [bson-vector.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-643)

  Источник: [bson-vector.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-247) · [LMX adapter: document.lm2:19583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19583) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:19583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19583)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b800bef23686e8c4).

  <a id="reading-method-capi_b800bef23686e8c4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_array_from_vector_int8`](../../docs/core_catalog/bindings/document.lm2#L19612)

  **Форма вызова [`bson_append_array_from_vector_int8`](../../docs/core_catalog/bindings/document.lm2#L19612):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_array_from_vector_int8(input_bson input_key input_key_length input_view)
  ```

  **Реализация C:** [bson-vector.c:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-629)

  Источник: [bson-vector.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-241) · [LMX adapter: document.lm2:19600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19600) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:19600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19600)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3dc26361beef8dcf).

  <a id="reading-method-capi_3dc26361beef8dcf"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_array_from_vector_packed_bit`](../../docs/core_catalog/bindings/document.lm2#L19629)

  **Форма вызова [`bson_append_array_from_vector_packed_bit`](../../docs/core_catalog/bindings/document.lm2#L19629):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_array_from_vector_packed_bit(input_bson input_key input_key_length input_view)
  ```

  **Реализация C:** [bson-vector.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-660)

  Источник: [bson-vector.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-256) · [LMX adapter: document.lm2:19617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19617) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:19617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19617)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0d4f44d286916fcd).

  <a id="reading-method-capi_0d4f44d286916fcd"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_vector_float32_from_array`](../../docs/core_catalog/bindings/document.lm2#L19904)

  **Форма вызова [`bson_append_vector_float32_from_array`](../../docs/core_catalog/bindings/document.lm2#L19904):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_vector_float32_from_array(input_bson input_key input_key_length input_iter input_error)
  ```

  **Реализация C:** [bson-vector.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-458)

  Источник: [bson-vector.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-226) · [LMX adapter: document.lm2:19888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19888) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:19888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19888)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f9675704973f5bb5).

  <a id="reading-method-capi_f9675704973f5bb5"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_vector_float32_uninit`](../../docs/core_catalog/bindings/document.lm2#L20046)

  **Форма вызова [`bson_append_vector_float32_uninit`](../../docs/core_catalog/bindings/document.lm2#L20046):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_vector_float32_uninit(input_bson input_key input_key_length input_element_count input_view_out)
  ```

  **Реализация C:** [bson-vector.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-321)

  Источник: [bson-vector.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-204) · [LMX adapter: document.lm2:20032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20032) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:20032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20032)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_114a3b2594e916da).

  <a id="reading-method-capi_114a3b2594e916da"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_vector_int8_from_array`](../../docs/core_catalog/bindings/document.lm2#L19916)

  **Форма вызова [`bson_append_vector_int8_from_array`](../../docs/core_catalog/bindings/document.lm2#L19916):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_vector_int8_from_array(input_bson input_key input_key_length input_iter input_error)
  ```

  **Реализация C:** [bson-vector.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-406)

  Источник: [bson-vector.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-219) · [LMX adapter: document.lm2:19888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19888) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:19888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19888)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1b2f6c5788750083).

  <a id="reading-method-capi_1b2f6c5788750083"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_vector_int8_uninit`](../../docs/core_catalog/bindings/document.lm2#L20065)

  **Форма вызова [`bson_append_vector_int8_uninit`](../../docs/core_catalog/bindings/document.lm2#L20065):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_vector_int8_uninit(input_bson input_key input_key_length input_element_count input_view_out)
  ```

  **Реализация C:** [bson-vector.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-296)

  Источник: [bson-vector.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-197) · [LMX adapter: document.lm2:20051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20051) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:20051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20051)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2d3c96f5cd9442dc).

  <a id="reading-method-capi_2d3c96f5cd9442dc"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_vector_packed_bit_from_array`](../../docs/core_catalog/bindings/document.lm2#L19928)

  **Форма вызова [`bson_append_vector_packed_bit_from_array`](../../docs/core_catalog/bindings/document.lm2#L19928):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_vector_packed_bit_from_array(input_bson input_key input_key_length input_iter input_error)
  ```

  **Реализация C:** [bson-vector.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-500)

  Источник: [bson-vector.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-233) · [LMX adapter: document.lm2:19888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19888) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:19888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19888)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_54e4bbfa7ba0ab29).

  <a id="reading-method-capi_54e4bbfa7ba0ab29"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_vector_packed_bit_uninit`](../../docs/core_catalog/bindings/document.lm2#L20084)

  **Форма вызова [`bson_append_vector_packed_bit_uninit`](../../docs/core_catalog/bindings/document.lm2#L20084):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_vector_packed_bit_uninit(input_bson input_key input_key_length input_element_count input_view_out)
  ```

  **Реализация C:** [bson-vector.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-346)

  Источник: [bson-vector.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-211) · [LMX adapter: document.lm2:20070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20070) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:20070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20070)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_aa68d0d4fb004f31).

  <a id="reading-method-capi_aa68d0d4fb004f31"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_float32_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20219)

  **Форма вызова [`bson_vector_float32_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20219):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_float32_const_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  **Реализация C:** [bson-vector.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-139)

  Источник: [bson-vector.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-146) · [LMX adapter: document.lm2:20209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20209)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fbae0889daf04f65).

  <a id="reading-method-capi_fbae0889daf04f65"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_float32_view_init`](../../docs/core_catalog/bindings/document.lm2#L20259)

  **Форма вызова [`bson_vector_float32_view_init`](../../docs/core_catalog/bindings/document.lm2#L20259):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_float32_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  **Реализация C:** [bson-vector.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-121)

  Источник: [bson-vector.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-142) · [LMX adapter: document.lm2:20250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20250)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a973af5d055014c7).

  <a id="reading-method-capi_a973af5d055014c7"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_int8_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20274)

  **Форма вызова [`bson_vector_int8_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20274):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_int8_const_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  <a id="worked-capi_3d8c9848db716794"></a>
  **Пример на LMX · `bson_vector_int8_const_view_init`**

  Сохраним ответ `bson_vector_int8_const_view_init` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document.bson\mongo_c_driver\bson_vector_int8_const_view_init(view_out binary_data binary_data_len)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bson-vector.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-101)

  Источник: [bson-vector.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-137) · [LMX adapter: document.lm2:20264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20264)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3d8c9848db716794).

  <a id="reading-method-capi_3d8c9848db716794"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_int8_view_init`](../../docs/core_catalog/bindings/document.lm2#L20314)

  **Форма вызова [`bson_vector_int8_view_init`](../../docs/core_catalog/bindings/document.lm2#L20314):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_int8_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  **Реализация C:** [bson-vector.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-83)

  Источник: [bson-vector.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-134) · [LMX adapter: document.lm2:20305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20305)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a86ca992f2b71f1b).

  <a id="reading-method-capi_a86ca992f2b71f1b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20329)

  **Форма вызова [`bson_vector_packed_bit_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20329):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_const_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  **Реализация C:** [bson-vector.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-179)

  Источник: [bson-vector.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-156) · [LMX adapter: document.lm2:20319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20319)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6953c3b99a81e101).

  <a id="reading-method-capi_6953c3b99a81e101"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_view_init`](../../docs/core_catalog/bindings/document.lm2#L20369)

  **Форма вызова [`bson_vector_packed_bit_view_init`](../../docs/core_catalog/bindings/document.lm2#L20369):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  **Реализация C:** [bson-vector.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-159)

  Источник: [bson-vector.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-151) · [LMX adapter: document.lm2:20360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20360)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2780fc8e44cb9b5f).

  <a id="reading-method-capi_2780fc8e44cb9b5f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

### Вложенные документы и массивы

| Аргументы | Назначение и использование |
| --- | --- |
| `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `key_length` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `child`, `value`, `array` | Добавляемое значение, готовый массив/документ или дочерний документ для пары begin/end. Child строится в памяти родителя и завершается соответствующим end. |

- [`document.bson\bson_append_array`](../../docs/core_catalog/bindings/document.lm2#L19960)

  **Форма вызова [`bson_append_array`](../../docs/core_catalog/bindings/document.lm2#L19960):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_array(input_bson input_key input_key_length input_array)
  ```

  **Реализация C:** [bson.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-659)

  Источник: [bson.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-592) · [LMX adapter: document.lm2:19949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19949) · [bson.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-583) · [LMX adapter: document.lm2:19949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19949)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c23578a4abd3540b).

  <a id="reading-method-capi_c23578a4abd3540b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_array_begin`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_86d8096c51438810)

  **Форма вызова `bson_append_array_begin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bson.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-519)

  Источник: [bson.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-846) · [Описание LMX: databases_mongo_c_driver.lmx:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1055) · [bson.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-825) · [Описание LMX: databases_mongo_c_driver.lmx:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_86d8096c51438810).

  <a id="reading-method-capi_86d8096c51438810"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L20011)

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

  **Форма вызова [`bson_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L20011):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_array_builder_begin(input_bson input_key input_key_length input_child)
  ```

  **Реализация C:** [bson.c:2854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2854)

  Источник: [bson.h:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1257) · [LMX adapter: document.lm2:19998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19998) · [creating.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_de0321af91c5d9ba).

  <a id="reading-method-capi_de0321af91c5d9ba"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L20177)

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

  **Форма вызова [`bson_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L20177):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_array_builder_end(input_bson input_child)
  ```

  **Реализация C:** [bson.c:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2869)

  Источник: [bson.h:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1265) · [LMX adapter: document.lm2:20168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20168) · [creating.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fad70e7a6561a1c0).

  <a id="reading-method-capi_fad70e7a6561a1c0"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_array_end`](../../docs/core_catalog/bindings/document.lm2#L21197)

  **Форма вызова [`bson_append_array_end`](../../docs/core_catalog/bindings/document.lm2#L21197):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_array_end(input_bson input_child)
  ```

  <a id="worked-capi_cee4358a3d95c185"></a>
  **Пример на LMX · `bson_append_array_end`**

  Сохраним ответ `bson_append_array_end` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document.bson\mongo_c_driver\bson_append_array_end(bson child)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bson.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-561)

  Источник: [bson.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-866) · [LMX adapter: document.lm2:21191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21191) · [bson.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-857) · [LMX adapter: document.lm2:21191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21191)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cee4358a3d95c185).

  <a id="reading-method-capi_cee4358a3d95c185"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_array_unsafe_begin`](../../docs/core_catalog/bindings/document.lm2#L19835)

  **Форма вызова [`bson_append_array_unsafe_begin`](../../docs/core_catalog/bindings/document.lm2#L19835):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_array_unsafe_begin(input_bson input_key input_key_length input_child)
  ```

  **Реализация C:** [bson.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-528)

  Источник: [bson.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-851) · [LMX adapter: document.lm2:19822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19822) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:19822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19822)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_625e160f57c04665).

  <a id="reading-method-capi_625e160f57c04665"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_document`](../../docs/core_catalog/bindings/document.lm2#L19975)

  **Форма вызова [`bson_append_document`](../../docs/core_catalog/bindings/document.lm2#L19975):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_document(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1119)

  Источник: [bson.h:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-774) · [LMX adapter: document.lm2:19964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19964) · [bson.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-764) · [LMX adapter: document.lm2:19964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19964)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_aa3cdd1915db9347).

  <a id="reading-method-capi_aa3cdd1915db9347"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L19843)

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

  **Форма вызова [`bson_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L19843):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_document_begin(input_bson input_key input_key_length input_child)
  ```

  **Реализация C:** [bson.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-596)

  Источник: [bson.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-799) · [LMX adapter: document.lm2:19822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19822) · [creating.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-28)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d6e24f4e86509837).

  <a id="reading-method-capi_d6e24f4e86509837"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L21203)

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

  **Форма вызова [`bson_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L21203):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_document_end(input_bson input_child)
  ```

  **Реализация C:** [bson.c:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-629)

  Источник: [bson.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-817) · [LMX adapter: document.lm2:21191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21191) · [creating.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_47cb74e6dc38adfb).

  <a id="reading-method-capi_47cb74e6dc38adfb"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

### Скалярные поля

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `iter` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `key_length` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `value`, `scope`, `iter` | Добавляемое значение, готовый массив/документ или дочерний документ для пары begin/end. Child строится в памяти родителя и завершается соответствующим end. |
| `length`, `binary`, `subtype`, `javascript`, `oid`, `regex`, `options`, `regex_length` | Содержимое выбранного BSON-типа: binary с subtype и длиной, ObjectId, regex с опциями или timestamp из секунд и increment. |

- [`document.bson\bson_append_binary`](../../docs/core_catalog/bindings/document.lm2#L19557)

  **Форма вызова [`bson_append_binary`](../../docs/core_catalog/bindings/document.lm2#L19557):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_binary(input_bson input_key input_key_length input_subtype input_binary input_length)
  ```

  **Реализация C:** [bson.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-804)

  Источник: [bson.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-632) · [LMX adapter: document.lm2:19542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19542) · [bson.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-791)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3ad0c947acc27329).

  <a id="reading-method-capi_3ad0c947acc27329"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L19578)

  **Форма вызова [`bson_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L19578):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_binary_uninit(input_bson input_key input_key_length input_subtype input_binary input_length)
  ```

  **Реализация C:** [bson.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-844)

  Источник: [bson.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-655) · [LMX adapter: document.lm2:19562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19562) · [bson.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-831)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_330949e13a7a6b60).

  <a id="reading-method-capi_330949e13a7a6b60"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_bool`](../../docs/core_catalog/bindings/document.lm2#L19817)

  **Форма вызова [`bson_append_bool`](../../docs/core_catalog/bindings/document.lm2#L19817):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_bool(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-879)

  Источник: [bson.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-678) · [LMX adapter: document.lm2:19806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19806) · [bson.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-669) · [LMX adapter: document.lm2:19806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19806)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8da70cb5a688286d).

  <a id="reading-method-capi_8da70cb5a688286d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_code`](../../docs/core_catalog/bindings/document.lm2#L19645)

  **Форма вызова [`bson_append_code`](../../docs/core_catalog/bindings/document.lm2#L19645):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_code(input_bson input_key input_key_length input_javascript)
  ```

  **Реализация C:** [bson.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-931)

  Источник: [bson.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-697) · [LMX adapter: document.lm2:19634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19634) · [bson.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-687) · [LMX adapter: document.lm2:19634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19634)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f7c39bdd1c4a3bcd).

  <a id="reading-method-capi_f7c39bdd1c4a3bcd"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L19745)

  **Форма вызова [`bson_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L19745):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_code_with_scope(input_bson input_key input_key_length input_javascript input_scope)
  ```

  **Реализация C:** [bson.c:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-984)

  Источник: [bson.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-717) · [LMX adapter: document.lm2:19732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19732) · [bson.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-706) · [LMX adapter: document.lm2:19732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19732)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f634c5b11530df6e).

  <a id="reading-method-capi_f634c5b11530df6e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L19793)

  **Форма вызова [`bson_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L19793):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_date_time(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1695)

  Источник: [bson.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1184) · [LMX adapter: document.lm2:19782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19782) · [bson.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1174) · [LMX adapter: document.lm2:19782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19782)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c58e7c8009ab340e).

  <a id="reading-method-capi_c58e7c8009ab340e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L19727)

  **Форма вызова [`bson_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L19727):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_dbpointer(input_bson input_key input_key_length input_collection input_oid)
  ```

  **Реализация C:** [bson.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1057)

  Источник: [bson.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-738) · [LMX adapter: document.lm2:19714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19714) · [bson.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-727) · [LMX adapter: document.lm2:19714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19714)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_300a3ab9d1679118).

  <a id="reading-method-capi_300a3ab9d1679118"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L19859)

  **Форма вызова [`bson_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L19859):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_decimal128(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1225)

  Источник: [bson.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-916) · [LMX adapter: document.lm2:19848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19848) · [bson.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-907) · [LMX adapter: document.lm2:19848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19848)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_df6791738468562c).

  <a id="reading-method-capi_df6791738468562c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_double`](../../docs/core_catalog/bindings/document.lm2#L19761)

  **Форма вызова [`bson_append_double`](../../docs/core_catalog/bindings/document.lm2#L19761):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_double(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1147)

  Источник: [bson.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-755) · [LMX adapter: document.lm2:19750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19750) · [bson.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-747) · [LMX adapter: document.lm2:19750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19750)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8edbaaff940637db).

  <a id="reading-method-capi_8edbaaff940637db"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_int32`](../../docs/core_catalog/bindings/document.lm2#L19777)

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

  **Форма вызова [`bson_append_int32`](../../docs/core_catalog/bindings/document.lm2#L19777):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_int32(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1173)

  Источник: [bson.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-880) · [LMX adapter: document.lm2:19766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19766) · [creating.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b7d22fef2ff1eebb).

  <a id="reading-method-capi_b7d22fef2ff1eebb"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

  <a id="scenario-more_data_bson_document"></a>
  **Собрать BSON-документ без соединения с сервером**

  BSON хранит поля документа вместе с их двоичными типами. Создадим локальный документ с именем датчика north и целой частотой 42; для этих операций сервер MongoDB не требуется.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"

  BsonDocument:
      return: int
      run:
          sensorDocument :@document.bson\mongo_c_driver\bson_t document.bson\bson_new()
          field :document.bson\mongo_c_driver\bson_iter_t
          length :uint32_t
          standard.assert(sensorDocument != 0)
          standard.assert(document.bson\bson_append_utf8(sensorDocument, "name", -1, "north", -1))
          standard.assert(document.bson\bson_append_int32(sensorDocument, "rate", -1, 42))
          standard.assert(document.bson\bson_iter_init_find(@field, sensorDocument, "rate") && document.bson\bson_iter_int32(@field) = 42)
          standard.assert(document.bson\bson_iter_init_find(@field, sensorDocument, "name"))
          const: name :@char document.bson\bson_iter_utf8(@field, @length)
          standard.assert(length = 5 && standard.strcmp(name, "north") = 0)
          document.bson\bson_destroy(sensorDocument)
          standard.puts("BSON sensor north: rate 42")
          return: 0
  ```

  Итератор находит поля по имени и возвращает ожидаемые значения. Строка принадлежит документу и читается до bson_destroy.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_bson_document.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_bson_document.lm3&lang=ru&ref=main#line-1)

- [`document.bson\bson_append_int64`](../../docs/core_catalog/bindings/document.lm2#L19801)

  **Форма вызова [`bson_append_int64`](../../docs/core_catalog/bindings/document.lm2#L19801):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_int64(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1199)

  Источник: [bson.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-898) · [LMX adapter: document.lm2:19782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19782) · [bson.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-889) · [LMX adapter: document.lm2:19782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19782)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_27de59c4bff59954).

  <a id="reading-method-capi_27de59c4bff59954"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_iter`](../../docs/core_catalog/bindings/document.lm2#L19883)

  **Форма вызова [`bson_append_iter`](../../docs/core_catalog/bindings/document.lm2#L19883):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_iter(input_bson input_key input_key_length input_iter)
  ```

  **Реализация C:** [bson.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1254)

  Источник: [bson.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-936) · [LMX adapter: document.lm2:19864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19864) · [bson.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-925) · [LMX adapter: document.lm2:19864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19864)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a954e29acf323b17).

  <a id="reading-method-capi_a954e29acf323b17"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L19509)

  **Форма вызова [`bson_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L19509):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_maxkey(input_bson input_key input_key_length)
  ```

  **Реализация C:** [bson.c:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1406)

  Источник: [bson.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-976) · [LMX adapter: document.lm2:19500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19500) · [bson.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-965) · [LMX adapter: document.lm2:19500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19500)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c67e5c8b5e90430d).

  <a id="reading-method-capi_c67e5c8b5e90430d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L19516)

  **Форма вызова [`bson_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L19516):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_minkey(input_bson input_key input_key_length)
  ```

  **Реализация C:** [bson.c:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1429)

  Источник: [bson.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-956) · [LMX adapter: document.lm2:19500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19500) · [bson.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-945) · [LMX adapter: document.lm2:19500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19500)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bc2917a06b1044d1).

  <a id="reading-method-capi_bc2917a06b1044d1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L19523)

  **Форма вызова [`bson_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L19523):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_now_utc(input_bson input_key input_key_length)
  ```

  **Реализация C:** [bson.c:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1684)

  Источник: [bson.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1203) · [LMX adapter: document.lm2:19500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19500) · [bson.h:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1193) · [LMX adapter: document.lm2:19500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19500)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5bcd1805661d4baf).

  <a id="reading-method-capi_5bcd1805661d4baf"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_null`](../../docs/core_catalog/bindings/document.lm2#L19530)

  **Форма вызова [`bson_append_null`](../../docs/core_catalog/bindings/document.lm2#L19530):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_null(input_bson input_key input_key_length)
  ```

  <a id="worked-capi_63bbe01d450d0ecc"></a>
  **Пример на LMX · `bson_append_null`**

  Сохраним ответ `bson_append_null` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document.bson\mongo_c_driver\bson_append_null(bson key key_length)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bson.c:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1452)

  Источник: [bson.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-993) · [LMX adapter: document.lm2:19500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19500) · [bson.h:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-985) · [LMX adapter: document.lm2:19500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19500)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_63bbe01d450d0ecc).

  <a id="reading-method-capi_63bbe01d450d0ecc"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_oid`](../../docs/core_catalog/bindings/document.lm2#L19944)

  **Форма вызова [`bson_append_oid`](../../docs/core_catalog/bindings/document.lm2#L19944):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_oid(input_bson input_key input_key_length input_oid)
  ```

  **Реализация C:** [bson.c:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1475)

  Источник: [bson.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1012) · [LMX adapter: document.lm2:19933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19933) · [bson.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1002) · [LMX adapter: document.lm2:19933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_61e61fba4f988619).

  <a id="reading-method-capi_61e61fba4f988619"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_regex`](../../docs/core_catalog/bindings/document.lm2#L19662)

  **Форма вызова [`bson_append_regex`](../../docs/core_catalog/bindings/document.lm2#L19662):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_regex(input_bson input_key input_key_length input_regex input_options)
  ```

  **Реализация C:** [bson.c:1500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1500)

  Источник: [bson.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1043) · [LMX adapter: document.lm2:19650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19650) · [bson.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1021) · [LMX adapter: document.lm2:19650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19650)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_105d417e6d8b9917).

  <a id="reading-method-capi_105d417e6d8b9917"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L19709)

  **Форма вызова [`bson_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L19709):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_regex_w_len(input_bson input_key input_key_length input_regex input_regex_length input_options)
  ```

  **Реализация C:** [bson.c:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1507)

  Источник: [bson.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1076) · [LMX adapter: document.lm2:19694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19694) · [bson.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1052) · [LMX adapter: document.lm2:19694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19694)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_89d7d417518eb74e).

  <a id="reading-method-capi_89d7d417518eb74e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L19680)

  **Форма вызова [`bson_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L19680):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_symbol(input_bson input_key input_key_length input_value input_length)
  ```

  **Реализация C:** [bson.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1598)

  Источник: [bson.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1125) · [LMX adapter: document.lm2:19667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19667) · [bson.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1112) · [LMX adapter: document.lm2:19667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19667)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6b7cf28c01b0c486).

  <a id="reading-method-capi_6b7cf28c01b0c486"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L20100)

  **Форма вызова [`bson_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L20100):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_time_t(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1642)

  Источник: [bson.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1146) · [LMX adapter: document.lm2:20089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20089) · [bson.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1136) · [LMX adapter: document.lm2:20089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20089)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1101fa6c2b752813).

  <a id="reading-method-capi_1101fa6c2b752813"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L20117)

  **Форма вызова [`bson_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L20117):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_timestamp(input_bson input_key input_key_length input_timestamp input_increment)
  ```

  **Реализация C:** [bson.c:1658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1658)

  Источник: [bson.h:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1227) · [LMX adapter: document.lm2:20105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20105) · [bson.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1212) · [LMX adapter: document.lm2:20105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20105)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b7350d493cb882df).

  <a id="reading-method-capi_b7350d493cb882df"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L20027)

  **Форма вызова [`bson_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L20027):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_timeval(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1721)

  Источник: [bson.h:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1165) · [LMX adapter: document.lm2:20016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20016) · [bson.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1155) · [LMX adapter: document.lm2:20016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20016)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f6491ebf4d5df973).

  <a id="reading-method-capi_f6491ebf4d5df973"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L19537)

  **Форма вызова [`bson_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L19537):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_undefined(input_bson input_key input_key_length)
  ```

  **Реализация C:** [bson.c:1735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1735)

  Источник: [bson.h:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1246) · [LMX adapter: document.lm2:19500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19500) · [bson.h:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1236) · [LMX adapter: document.lm2:19500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19500)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1396984c546e9f83).

  <a id="reading-method-capi_1396984c546e9f83"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L19689)

  **Форма вызова [`bson_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L19689):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_utf8(input_bson input_key input_key_length input_value input_length)
  ```

  **Реализация C:** [bson.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1554)

  Источник: [bson.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1101) · [LMX adapter: document.lm2:19667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19667) · [bson.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1087) · [LMX adapter: document.lm2:19667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19667)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3c3e48fd6b2411ba).

  <a id="reading-method-capi_3c3e48fd6b2411ba"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_append_value`](../../docs/core_catalog/bindings/document.lm2#L19993)

  **Форма вызова [`bson_append_value`](../../docs/core_catalog/bindings/document.lm2#L19993):**

  ```lm2
  document.bson\mongo_c_driver\bson_append_value(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1758)

  Источник: [bson.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-572) · [LMX adapter: document.lm2:19980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19980) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:19980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19980)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1621ff04bb3e4191).

  <a id="reading-method-capi_1621ff04bb3e4191"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

### Создание и копирование документа

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `iter`, `b`, `context` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `keylen`, `first_exclude` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `data`, `src`, `dst`, `length`, `buf`, `str`, `len`, `size` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |
| `error`, `allow_multiple`, `fd`, `close_on_destroy`, `realloc_func`, `realloc_func_ctx`, `flags`, `mode` | Режим чтения/JSON-вывода, предел длины, диагностика и callbacks памяти. close_on_destroy определяет закрытие файлового дескриптора вместе с reader. |

- [`document.bson\bson_concat`](../../docs/core_catalog/bindings/document.lm2#L20191)

  **Форма вызова [`bson_concat`](../../docs/core_catalog/bindings/document.lm2#L20191):**

  ```lm2
  document.bson\mongo_c_driver\bson_concat(input_dst input_src)
  ```

  **Реализация C:** [bson.c:2521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2521)

  Источник: [bson.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1254) · [LMX adapter: document.lm2:20182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20182) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:20182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20182)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e1e41ec2f3b71a76).

  <a id="reading-method-capi_e1e41ec2f3b71a76"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_context_new`](../../docs/core_catalog/bindings/document.lm2#L18032)

  **Форма вызова [`bson_context_new`](../../docs/core_catalog/bindings/document.lm2#L18032):**

  ```lm2
  document.bson\mongo_c_driver\bson_context_new(input_flags)
  ```

  **Реализация C:** [bson-context.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.c&lang=ru#line-312)

  Источник: [bson-context.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.h&lang=ru#line-44) · [LMX adapter: document.lm2:18026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18026) · [bson-context.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.h&lang=ru#line-34) · [LMX adapter: document.lm2:18026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18026)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_15b47c35928adc47).

  <a id="reading-method-capi_15b47c35928adc47"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_copy`](../../docs/core_catalog/bindings/document.lm2#L21587)

  **Форма вызова [`bson_copy`](../../docs/core_catalog/bindings/document.lm2#L21587):**

  ```lm2
  document.bson\mongo_c_driver\bson_copy(input_bson)
  ```

  **Реализация C:** [bson.c:2067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2067)

  Источник: [bson.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-277) · [LMX adapter: document.lm2:21582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21582) · [bson.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-269) · [LMX adapter: document.lm2:21582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21582)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6d6edaad2cc5578a).

  <a id="reading-method-capi_6d6edaad2cc5578a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_copy_to`](../../docs/core_catalog/bindings/document.lm2#L20736)

  **Форма вызова [`bson_copy_to`](../../docs/core_catalog/bindings/document.lm2#L20736):**

  ```lm2
  document.bson\mongo_c_driver\bson_copy_to(input_src input_dst)
  ```

  **Реализация C:** [bson.c:2079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2079)

  Источник: [bson.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-288) · [LMX adapter: document.lm2:20730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20730) · [bson.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-283) · [LMX adapter: document.lm2:20730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20730)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_02d546972639ecc3).

  <a id="reading-method-capi_02d546972639ecc3"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_copy_to_excluding_noinit`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_41cb49475db49c0b)

  **Форма вызова `bson_copy_to_excluding_noinit`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson.c:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2159)

  Источник: [bson.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-299) · [Описание LMX: databases_mongo_c_driver.lmx:1160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1160) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Описание LMX: databases_mongo_c_driver.lmx:1160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1160)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_41cb49475db49c0b).

  <a id="reading-method-capi_41cb49475db49c0b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_copy_to_excluding_noinit_va`](../../docs/core_catalog/bindings/document.lm2#L20753)

  **Форма вызова [`bson_copy_to_excluding_noinit_va`](../../docs/core_catalog/bindings/document.lm2#L20753):**

  ```lm2
  document.bson\mongo_c_driver\bson_copy_to_excluding_noinit_va(input_src input_dst input_first_exclude input_args)
  ```

  **Реализация C:** [bson.c:2137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2137)

  Источник: [bson.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-302) · [LMX adapter: document.lm2:20741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20741) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:20741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20741)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1b474b647316e458).

  <a id="reading-method-capi_1b474b647316e458"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_init`](../../docs/core_catalog/bindings/document.lm2#L21182)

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

  **Форма вызова [`bson_init`](../../docs/core_catalog/bindings/document.lm2#L21182):**

  ```lm2
  document.bson\mongo_c_driver\bson_init(input_b)
  ```

  **Реализация C:** [bson.c:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1857)

  Источник: [bson.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-205) · [LMX adapter: document.lm2:21178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21178) · [example-client.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-50)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ae4425d06b4845ff).

  <a id="reading-method-capi_ae4425d06b4845ff"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_init_from_json`](../../docs/core_catalog/bindings/document.lm2#L20135)

  **Форма вызова [`bson_init_from_json`](../../docs/core_catalog/bindings/document.lm2#L20135):**

  ```lm2
  document.bson\mongo_c_driver\bson_init_from_json(input_bson input_data input_len input_error)
  ```

  **Реализация C:** [bson-json.c:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2304)

  Источник: [bson.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-172) · [LMX adapter: document.lm2:20122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20122) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:20122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20122)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2c7158b64156023a).

  <a id="reading-method-capi_2c7158b64156023a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_init_static`](../../docs/core_catalog/bindings/document.lm2#L20149)

  **Форма вызова [`bson_init_static`](../../docs/core_catalog/bindings/document.lm2#L20149):**

  ```lm2
  document.bson\mongo_c_driver\bson_init_static(input_b input_data input_length)
  ```

  **Реализация C:** [bson.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1893)

  Источник: [bson.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-188) · [LMX adapter: document.lm2:20140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20140) · [bson.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-177) · [LMX adapter: document.lm2:20140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20140)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_589e61fe26ab993e).

  <a id="reading-method-capi_589e61fe26ab993e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_init`](../../docs/core_catalog/bindings/document.lm2#L19309)

  **Форма вызова [`bson_iter_init`](../../docs/core_catalog/bindings/document.lm2#L19309):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_init(input_iter input_bson)
  ```

  **Реализация C:** [bson-iter.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-47)

  Источник: [bson-iter.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-199) · [LMX adapter: document.lm2:19300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19300) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:19300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19300)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_23b0d6b6bba5c325).

  <a id="reading-method-capi_23b0d6b6bba5c325"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_init_find`](../../docs/core_catalog/bindings/document.lm2#L19324)

  **Форма вызова [`bson_iter_init_find`](../../docs/core_catalog/bindings/document.lm2#L19324):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_init_find(input_iter input_bson input_key)
  ```

  **Реализация C:** [bson-iter.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-206)

  Источник: [bson-iter.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-206) · [LMX adapter: document.lm2:19314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19314) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:19314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19314)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dfabb47221468d98).

  <a id="reading-method-capi_dfabb47221468d98"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_init_find_case`](../../docs/core_catalog/bindings/document.lm2#L19332)

  **Форма вызова [`bson_iter_init_find_case`](../../docs/core_catalog/bindings/document.lm2#L19332):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_init_find_case(input_iter input_bson input_key)
  ```

  **Реализация C:** [bson-iter.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-266)

  Источник: [bson-iter.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-214) · [LMX adapter: document.lm2:19314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19314) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:19314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19314)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a3393611f1c77b20).

  <a id="reading-method-capi_a3393611f1c77b20"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_init_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L19349)

  **Форма вызова [`bson_iter_init_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L19349):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_init_find_w_len(input_iter input_bson input_key input_keylen)
  ```

  **Реализация C:** [bson-iter.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-236)

  Источник: [bson-iter.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-210) · [LMX adapter: document.lm2:19337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19337) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:19337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19337)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e6b6c17efdea6aa4).

  <a id="reading-method-capi_e6b6c17efdea6aa4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L19197)

  **Форма вызова [`bson_iter_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L19197):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_init_from_data(input_iter input_data input_length)
  ```

  **Реализация C:** [bson-iter.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-92)

  Источник: [bson-iter.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-202) · [LMX adapter: document.lm2:19187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19187) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:19187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19187)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e2ba4bb5af7ba8ef).

  <a id="reading-method-capi_e2ba4bb5af7ba8ef"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_init_from_data_at_offset`](../../docs/core_catalog/bindings/document.lm2#L19215)

  **Форма вызова [`bson_iter_init_from_data_at_offset`](../../docs/core_catalog/bindings/document.lm2#L19215):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_init_from_data_at_offset(input_iter input_data input_length input_offset input_keylen)
  ```

  **Реализация C:** [bson-iter.c:2590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2590)

  Источник: [bson-iter.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-217) · [LMX adapter: document.lm2:19202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19202) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:19202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19202)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f70a5d2e3f2c8168).

  <a id="reading-method-capi_f70a5d2e3f2c8168"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_json_data_reader_new`](../../docs/core_catalog/bindings/document.lm2#L18679)

  **Форма вызова [`bson_json_data_reader_new`](../../docs/core_catalog/bindings/document.lm2#L18679):**

  ```lm2
  document.bson\mongo_c_driver\bson_json_data_reader_new(input_allow_multiple input_size)
  ```

  **Реализация C:** [bson-json.c:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2247)

  Источник: [bson-json.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-83) · [LMX adapter: document.lm2:18671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18671)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9c9d0d4a3d5d23f4).

  <a id="reading-method-capi_9c9d0d4a3d5d23f4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_json_opts_new`](../../docs/core_catalog/bindings/document.lm2#L18255)

  **Форма вызова [`bson_json_opts_new`](../../docs/core_catalog/bindings/document.lm2#L18255):**

  ```lm2
  document.bson\mongo_c_driver\bson_json_opts_new(input_mode input_max_len)
  ```

  **Реализация C:** [bson-json.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-404)

  Источник: [bson-json.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-61) · [LMX adapter: document.lm2:18248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18248)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_81c7113963f9adf9).

  <a id="reading-method-capi_81c7113963f9adf9"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_json_reader_new`](../../docs/core_catalog/bindings/document.lm2#L18697)

  **Форма вызова [`bson_json_reader_new`](../../docs/core_catalog/bindings/document.lm2#L18697):**

  ```lm2
  document.bson\mongo_c_driver\bson_json_reader_new(input_data input_cb input_dcb input_allow_multiple input_buf_size)
  ```

  **Реализация C:** [bson-json.c:2133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2133)

  Источник: [bson-json.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-72) · [LMX adapter: document.lm2:18684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18684) · [bson-json.c:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2136)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a3b19f2dcdbc3344).

  <a id="reading-method-capi_a3b19f2dcdbc3344"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_json_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L18641)

  **Форма вызова [`bson_json_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L18641):**

  ```lm2
  document.bson\mongo_c_driver\bson_json_reader_new_from_fd(input_fd input_close_on_destroy)
  ```

  **Реализация C:** [bson-json.c:2382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2382)

  Источник: [bson-json.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-75) · [LMX adapter: document.lm2:18634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18634)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1b688ec52799faf5).

  <a id="reading-method-capi_1b688ec52799faf5"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_json_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L18502)

  **Форма вызова [`bson_json_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L18502):**

  ```lm2
  document.bson\mongo_c_driver\bson_json_reader_new_from_file(input_filename input_error)
  ```

  **Реализация C:** [bson-json.c:2399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2399)

  Источник: [bson-json.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-77) · [LMX adapter: document.lm2:18494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18494) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: document.lm2:18494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18494)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6fea08e9ed8f0a7a).

  <a id="reading-method-capi_6fea08e9ed8f0a7a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_new`](../../docs/core_catalog/bindings/document.lm2#L21008)

  bson_new:

  **Результат:** Недавно выделенный bson_t, который следует освободить с помощью bson_destroy().

  **Форма вызова [`bson_new`](../../docs/core_catalog/bindings/document.lm2#L21008):**

  ```lm2
  document.bson\mongo_c_driver\bson_new()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделяет новую structure bson_t. Вызовите различные function bson_append_*(), чтобы добавить field в bson. Вы можете повторить bson_t в любое время, используя bson_iter_t и bson_iter_init().

  </details>

  **Реализация C:** [bson.c:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1931)

  Источник: [bson.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-155) · [LMX adapter: document.lm2:21001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21001) · [bson.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-164) · [LMX adapter: document.lm2:21001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21001)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_16f0a1130b980983).

  <a id="reading-method-capi_16f0a1130b980983"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_new_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L20841)

  **Форма вызова [`bson_new_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L20841):**

  ```lm2
  document.bson\mongo_c_driver\bson_new_from_buffer(input_buf input_buf_len input_realloc_func input_realloc_func_ctx)
  ```

  **Реализация C:** [bson.c:2016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2016)

  Источник: [bson.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-251) · [LMX adapter: document.lm2:20830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20830) · [bson.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-239) · [LMX adapter: document.lm2:20830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20830)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d3d4812aa711dd62).

  <a id="reading-method-capi_d3d4812aa711dd62"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L18629)

  **Форма вызова [`bson_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L18629):**

  ```lm2
  document.bson\mongo_c_driver\bson_new_from_data(input_data input_length)
  ```

  **Реализация C:** [bson.c:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1991)

  Источник: [bson.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-234) · [LMX adapter: document.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18622) · [bson.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-223) · [LMX adapter: document.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18622)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f3e1e2a499113a02).

  <a id="reading-method-capi_f3e1e2a499113a02"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_new_from_json`](../../docs/core_catalog/bindings/document.lm2#L18606)

  **Форма вызова [`bson_new_from_json`](../../docs/core_catalog/bindings/document.lm2#L18606):**

  ```lm2
  document.bson\mongo_c_driver\bson_new_from_json(input_data input_len input_error)
  ```

  **Реализация C:** [bson-json.c:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2270)

  Источник: [bson.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-168) · [LMX adapter: document.lm2:18596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18596) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: document.lm2:18596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18596)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c49ec1d0553b01ab).

  <a id="reading-method-capi_c49ec1d0553b01ab"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_copy`](../../docs/core_catalog/bindings/document.lm2#L20660)

  **Форма вызова [`bson_oid_copy`](../../docs/core_catalog/bindings/document.lm2#L20660):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_copy(input_src input_dst)
  ```

  **Реализация C:** [bson-oid.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-213)

  Источник: [bson-oid.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-38) · [LMX adapter: document.lm2:20654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20654)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6ec278566a2052c2).

  <a id="reading-method-capi_6ec278566a2052c2"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_copy_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20669)

  bson_oid_copy_unsafe:

  **Форма вызова [`bson_oid_copy_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20669):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_copy_unsafe(input_src input_dst)
  ```

  **Реализация в заголовке:** [bson-oid.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-135) · [LMX adapter: document.lm2:20654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20654)

  Источник: [bson-oid.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-124) · [LMX adapter: document.lm2:20654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20654) · [bson-oid.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-135) · [LMX adapter: document.lm2:20654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20654)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6407199d4da10429).

  <a id="reading-method-capi_6407199d4da10429"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_init`](../../docs/core_catalog/bindings/document.lm2#L19461)

  **Форма вызова [`bson_oid_init`](../../docs/core_catalog/bindings/document.lm2#L19461):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_init(input_oid input_context)
  ```

  **Реализация C:** [bson-oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-82)

  Источник: [bson-oid.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-48) · [LMX adapter: document.lm2:19455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19455)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c3298f1f82d38e15).

  <a id="reading-method-capi_c3298f1f82d38e15"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L19450)

  **Форма вызова [`bson_oid_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L19450):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_init_from_data(input_oid input_data)
  ```

  **Реализация C:** [bson-oid.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-103)

  Источник: [bson-oid.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-50) · [LMX adapter: document.lm2:19444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19444)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c65b565aad2600a5).

  <a id="reading-method-capi_c65b565aad2600a5"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_init_from_string`](../../docs/core_catalog/bindings/document.lm2#L19429)

  **Форма вызова [`bson_oid_init_from_string`](../../docs/core_catalog/bindings/document.lm2#L19429):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_init_from_string(input_oid input_str)
  ```

  **Реализация C:** [bson-oid.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-114)

  Источник: [bson-oid.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-52) · [LMX adapter: document.lm2:19423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19423)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_66c67186ced119db).

  <a id="reading-method-capi_66c67186ced119db"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_init_from_string_unsafe`](../../docs/core_catalog/bindings/document.lm2#L19439)

  bson_oid_init_from_string_unsafe:

  **Форма вызова [`bson_oid_init_from_string_unsafe`](../../docs/core_catalog/bindings/document.lm2#L19439):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_init_from_string_unsafe(input_oid input_str)
  ```

  **Реализация в заголовке:** [bson-oid.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-211) · [LMX adapter: document.lm2:19423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19423)

  Источник: [bson-oid.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-199) · [LMX adapter: document.lm2:19423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19423) · [bson-oid.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-211) · [LMX adapter: document.lm2:19423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19423)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3ec5b41843bf1303).

  <a id="reading-method-capi_3ec5b41843bf1303"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_reader_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L18618)

  **Форма вызова [`bson_reader_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L18618):**

  ```lm2
  document.bson\mongo_c_driver\bson_reader_new_from_data(input_data input_length)
  ```

  **Реализация C:** [bson-reader.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-521)

  Источник: [bson-reader.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-97) · [LMX adapter: document.lm2:18611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18611) · [bson-reader.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-507)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c379ca0372ff8292).

  <a id="reading-method-capi_c379ca0372ff8292"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L18652)

  **Форма вызова [`bson_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L18652):**

  ```lm2
  document.bson\mongo_c_driver\bson_reader_new_from_fd(input_fd input_close_on_destroy)
  ```

  **Реализация C:** [bson-reader.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-292)

  Источник: [bson-reader.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-93) · [LMX adapter: document.lm2:18645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18645) · [bson-reader.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-279)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ea83eae1a7083409).

  <a id="reading-method-capi_ea83eae1a7083409"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L18514)

  **Форма вызова [`bson_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L18514):**

  ```lm2
  document.bson\mongo_c_driver\bson_reader_new_from_file(input_path input_error)
  ```

  **Реализация C:** [bson-reader.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-768)

  Источник: [bson-reader.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-95) · [LMX adapter: document.lm2:18506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18506) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: document.lm2:18506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18506)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_61e6cd9a1a795d41).

  <a id="reading-method-capi_61e6cd9a1a795d41"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_reader_new_from_handle`](../../docs/core_catalog/bindings/document.lm2#L18715)

  --------------------------------------------------------------------------

  **Результат:** Вновь выделенный bson_reader_t в случае успеха, в противном случае NULL.
  Освободите успешный результат с помощью bson_reader_destroy().

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`bson_reader_new_from_handle`](../../docs/core_catalog/bindings/document.lm2#L18715):**

  ```lm2
  document.bson\mongo_c_driver\bson_reader_new_from_handle(input_handle input_rf input_df)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  bson_reader_new_from_handle --

  Выделяет и инициализирует новый bson_reader_t с использованием переданного
  opaque handle.

  Parameters:

  </details>

  **Реализация C:** [bson-reader.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-163)

  Источник: [bson-reader.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-139) · [bson-reader.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-91) · [LMX adapter: document.lm2:18702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18702)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9a5ed374b45c27d0).

  <a id="reading-method-capi_9a5ed374b45c27d0"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_reinit`](../../docs/core_catalog/bindings/document.lm2#L21187)

  **Форма вызова [`bson_reinit`](../../docs/core_catalog/bindings/document.lm2#L21187):**

  ```lm2
  document.bson\mongo_c_driver\bson_reinit(input_b)
  ```

  **Реализация C:** [bson.c:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1874)

  Источник: [bson.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-218) · [LMX adapter: document.lm2:21178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21178) · [bson.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-210) · [LMX adapter: document.lm2:21178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21178)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dac63a2d3e95552e).

  <a id="reading-method-capi_dac63a2d3e95552e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_sized_new`](../../docs/core_catalog/bindings/document.lm2#L21690)

  **Форма вызова [`bson_sized_new`](../../docs/core_catalog/bindings/document.lm2#L21690):**

  ```lm2
  document.bson\mongo_c_driver\bson_sized_new(input_size)
  ```

  <a id="worked-capi_3e2380ee66efd6c6"></a>
  **Пример на LMX · `bson_sized_new`**

  Сохраним адрес, возвращённый `bson_sized_new`, и проверим его перед обращением к данным.

  ```lm2
  address :@document.bson\mongo_c_driver\bson_t document.bson\mongo_c_driver\bson_sized_new(size)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [bson.c:1952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1952)

  Источник: [bson.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-264) · [LMX adapter: document.lm2:21685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21685) · [bson.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-256) · [LMX adapter: document.lm2:21685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21685)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3e2380ee66efd6c6).

  <a id="reading-method-capi_3e2380ee66efd6c6"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_value_copy`](../../docs/core_catalog/bindings/document.lm2#L20825)

  **Форма вызова [`bson_value_copy`](../../docs/core_catalog/bindings/document.lm2#L20825):**

  ```lm2
  document.bson\mongo_c_driver\bson_value_copy(input_src input_dst)
  ```

  **Реализация C:** [bson-value.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-value.c&lang=ru#line-29)

  Источник: [bson-value.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-value.h&lang=ru#line-32) · [LMX adapter: document.lm2:20817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20817) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-263) · [LMX adapter: document.lm2:20817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20817)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7ff4cbfd50dee2fe).

  <a id="reading-method-capi_7ff4cbfd50dee2fe"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_writer_new`](../../docs/core_catalog/bindings/document.lm2#L20859)

  **Форма вызова [`bson_writer_new`](../../docs/core_catalog/bindings/document.lm2#L20859):**

  ```lm2
  document.bson\mongo_c_driver\bson_writer_new(input_buf input_buflen input_offset input_realloc_func input_realloc_func_ctx)
  ```

  **Реализация C:** [bson-writer.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-62)

  Источник: [bson-writer.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=ru#line-43) · [LMX adapter: document.lm2:20846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20846) · [bson-writer.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bc74c9a6aa814cf5).

  <a id="reading-method-capi_bc74c9a6aa814cf5"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

<a id="purpose-values"></a>
## Значения и преобразования

OID, Decimal128, строки и векторы имеют отдельные представления. Extended JSON переводит BSON в текст с выбранной степенью сохранения информации о типах.

### JSON-представление и чтение документов

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `reader` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `length`, `data`, `len` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |
| `opts`, `error` | Режим чтения/JSON-вывода, предел длины, диагностика и callbacks памяти. close_on_destroy определяет закрытие файлового дескриптора вместе с reader. |

- [`document.bson\bson_array_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20766)

  **Форма вызова [`bson_array_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20766):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_as_canonical_extended_json(input_bson input_length)
  ```

  **Реализация C:** [bson.c:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2477)

  Источник: [bson.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-551) · [LMX adapter: document.lm2:20758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20758) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:20758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20758)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_385f84f4905aff9d).

  <a id="reading-method-capi_385f84f4905aff9d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20773)

  **Форма вызова [`bson_array_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20773):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_as_legacy_extended_json(input_bson input_length)
  ```

  **Реализация C:** [bson.c:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2461)

  Источник: [bson.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-541) · [LMX adapter: document.lm2:20758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20758) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:20758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20758)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3af1ad69afeff830).

  <a id="reading-method-capi_3af1ad69afeff830"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20780)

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

  **Форма вызова [`bson_array_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20780):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_as_relaxed_extended_json(input_bson input_length)
  ```

  **Реализация C:** [bson.c:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2469)

  Источник: [bson.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-546) · [LMX adapter: document.lm2:20758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20758) · [creating.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_46846cb1066ea3a4).

  <a id="reading-method-capi_46846cb1066ea3a4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20786)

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

  **Форма вызова [`bson_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20786):**

  ```lm2
  document.bson\mongo_c_driver\bson_as_canonical_extended_json(input_bson input_length)
  ```

  **Реализация C:** [bson.c:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2437)

  Источник: [bson.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-496) · [LMX adapter: document.lm2:20758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20758) · [hello_bson.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fhello_bson.c&lang=ru#line-28)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_25d289b90608df01).

  <a id="reading-method-capi_25d289b90608df01"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_as_json_with_opts`](../../docs/core_catalog/bindings/document.lm2#L20812)

  **Форма вызова [`bson_as_json_with_opts`](../../docs/core_catalog/bindings/document.lm2#L20812):**

  ```lm2
  document.bson\mongo_c_driver\bson_as_json_with_opts(input_bson input_length input_opts)
  ```

  **Реализация C:** [bson.c:2400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2400)

  Источник: [bson.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-474) · [LMX adapter: document.lm2:20803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20803) · [bson.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-456) · [LMX adapter: document.lm2:20803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20803)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a7a3d7dfe32787d9).

  <a id="reading-method-capi_a7a3d7dfe32787d9"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20792)

  **Форма вызова [`bson_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20792):**

  ```lm2
  document.bson\mongo_c_driver\bson_as_legacy_extended_json(input_bson input_length)
  ```

  **Реализация C:** [bson.c:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2445)

  Источник: [bson.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-514) · [LMX adapter: document.lm2:20758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20758) · [bson.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-501) · [LMX adapter: document.lm2:20758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20758)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fcd89a35c82a6e88).

  <a id="reading-method-capi_fcd89a35c82a6e88"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20798)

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

  **Форма вызова [`bson_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20798):**

  ```lm2
  document.bson\mongo_c_driver\bson_as_relaxed_extended_json(input_bson input_length)
  ```

  **Реализация C:** [bson.c:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2453)

  Источник: [bson.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-536) · [LMX adapter: document.lm2:20758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20758) · [creating.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_052eae64cf706020).

  <a id="reading-method-capi_052eae64cf706020"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_json_data_reader_ingest`](../../docs/core_catalog/bindings/document.lm2#L19402)

  **Форма вызова [`bson_json_data_reader_ingest`](../../docs/core_catalog/bindings/document.lm2#L19402):**

  ```lm2
  document.bson\mongo_c_driver\bson_json_data_reader_ingest(input_reader input_data input_len)
  ```

  **Реализация C:** [bson-json.c:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2257)

  Источник: [bson-json.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-85) · [LMX adapter: document.lm2:19394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19394)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5b51aa55706d94dc).

  <a id="reading-method-capi_5b51aa55706d94dc"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_json_opts_destroy`](../../docs/core_catalog/bindings/document.lm2#L21140)

  **Форма вызова [`bson_json_opts_destroy`](../../docs/core_catalog/bindings/document.lm2#L21140):**

  ```lm2
  document.bson\mongo_c_driver\bson_json_opts_destroy(input_opts)
  ```

  **Реализация C:** [bson-json.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-419)

  Источник: [bson-json.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-63) · [LMX adapter: document.lm2:21136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21136) · [bson-json.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-419)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c8b46c5b442327f1).

  <a id="reading-method-capi_c8b46c5b442327f1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_json_opts_set_outermost_array`](../../docs/core_catalog/bindings/document.lm2#L19389)

  **Форма вызова [`bson_json_opts_set_outermost_array`](../../docs/core_catalog/bindings/document.lm2#L19389):**

  ```lm2
  document.bson\mongo_c_driver\bson_json_opts_set_outermost_array(input_opts input_is_outermost_array)
  ```

  **Реализация C:** [bson-json.c:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2213)

  Источник: [bson-json.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-65) · [LMX adapter: document.lm2:19382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19382)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dc09ce35fbac9dbb).

  <a id="reading-method-capi_dc09ce35fbac9dbb"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_json_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L21149)

  **Форма вызова [`bson_json_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L21149):**

  ```lm2
  document.bson\mongo_c_driver\bson_json_reader_destroy(input_reader)
  ```

  **Реализация C:** [bson-json.c:2166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2166)

  Источник: [bson-json.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-79) · [LMX adapter: document.lm2:21145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21145)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e4f65e99cf1349f4).

  <a id="reading-method-capi_e4f65e99cf1349f4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_json_reader_read`](../../docs/core_catalog/bindings/document.lm2#L19418)

  **Форма вызова [`bson_json_reader_read`](../../docs/core_catalog/bindings/document.lm2#L19418):**

  ```lm2
  document.bson\mongo_c_driver\bson_json_reader_read(input_reader input_bson input_error)
  ```

  **Реализация C:** [bson-json.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2040)

  Источник: [bson-json.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-81) · [LMX adapter: document.lm2:19407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19407) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:19407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19407)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dd83901bd53965b8).

  <a id="reading-method-capi_dd83901bd53965b8"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_reader_set_destroy_func`](../../docs/core_catalog/bindings/document.lm2#L19472)

  **Форма вызова [`bson_reader_set_destroy_func`](../../docs/core_catalog/bindings/document.lm2#L19472):**

  ```lm2
  document.bson\mongo_c_driver\bson_reader_set_destroy_func(input_reader input_func)
  ```

  **Реализация C:** [bson-reader.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-366)

  Источник: [bson-reader.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-103) · [LMX adapter: document.lm2:19466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19466)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cdc1f46e3553adad).

  <a id="reading-method-capi_cdc1f46e3553adad"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_reader_set_read_func`](../../docs/core_catalog/bindings/document.lm2#L19483)

  **Форма вызова [`bson_reader_set_read_func`](../../docs/core_catalog/bindings/document.lm2#L19483):**

  ```lm2
  document.bson\mongo_c_driver\bson_reader_set_read_func(input_reader input_func)
  ```

  **Реализация C:** [bson-reader.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-335)

  Источник: [bson-reader.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-101) · [LMX adapter: document.lm2:19477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19477) · [bson-reader.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-309)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0d5471d36c1c330a).

  <a id="reading-method-capi_0d5471d36c1c330a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_utf8_escape_for_json`](../../docs/core_catalog/bindings/document.lm2#L18476)

  **Форма вызова [`bson_utf8_escape_for_json`](../../docs/core_catalog/bindings/document.lm2#L18476):**

  ```lm2
  document.bson\mongo_c_driver\bson_utf8_escape_for_json(input_utf8 input_utf8_len)
  ```

  <a id="worked-capi_938bc0703f6911dc"></a>
  **Пример на LMX · `bson_utf8_escape_for_json`**

  Сохраним адрес, возвращённый `bson_utf8_escape_for_json`, и проверим его перед обращением к данным.

  ```lm2
  address :@char document.bson\mongo_c_driver\bson_utf8_escape_for_json(utf8 utf8_len)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [bson-utf8.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-217)

  Источник: [bson-utf8.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.h&lang=ru#line-34) · [LMX adapter: document.lm2:18469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18469) · [bson-utf8.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-204)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_938bc0703f6911dc).

  <a id="reading-method-capi_938bc0703f6911dc"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

### ObjectId и Decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `oid`, `oid1`, `oid2`, `dec`, `str`, `string`, `len`, `length` | ObjectId или Decimal128 и их текстовое представление. ObjectId записывается 24 шестнадцатеричными символами; функции сравнения получают два OID. |

- [`document.bson\bson_decimal128_from_string`](../../docs/core_catalog/bindings/document.lm2#L18489)

  **Форма вызова [`bson_decimal128_from_string`](../../docs/core_catalog/bindings/document.lm2#L18489):**

  ```lm2
  document.bson\mongo_c_driver\bson_decimal128_from_string(input_string input_dec)
  ```

  **Реализация C:** [bson-decimal128.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.c&lang=ru#line-448)

  Источник: [bson-decimal128.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.h&lang=ru#line-54) · [LMX adapter: document.lm2:18481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18481) · [bson-types.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-129) · [LMX adapter: document.lm2:18481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18481)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d102000482ecbead).

  <a id="reading-method-capi_d102000482ecbead"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_decimal128_from_string_w_len`](../../docs/core_catalog/bindings/document.lm2#L18464)

  **Форма вызова [`bson_decimal128_from_string_w_len`](../../docs/core_catalog/bindings/document.lm2#L18464):**

  ```lm2
  document.bson\mongo_c_driver\bson_decimal128_from_string_w_len(input_string input_len input_dec)
  ```

  **Реализация C:** [bson-decimal128.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.c&lang=ru#line-481)

  Источник: [bson-decimal128.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.h&lang=ru#line-57) · [LMX adapter: document.lm2:18454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18454) · [bson-types.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-129) · [LMX adapter: document.lm2:18454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18454)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4687f7f88da3e190).

  <a id="reading-method-capi_4687f7f88da3e190"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_decimal128_to_string`](../../docs/core_catalog/bindings/document.lm2#L20422)

  **Форма вызова [`bson_decimal128_to_string`](../../docs/core_catalog/bindings/document.lm2#L20422):**

  ```lm2
  document.bson\mongo_c_driver\bson_decimal128_to_string(input_dec input_str)
  ```

  **Реализация C:** [bson-decimal128.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.c&lang=ru#line-131)

  Источник: [bson-decimal128.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.h&lang=ru#line-49) · [LMX adapter: document.lm2:20415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20415) · [bson-types.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-129) · [LMX adapter: document.lm2:20415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20415)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_97be4b1508bb3303).

  <a id="reading-method-capi_97be4b1508bb3303"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_compare`](../../docs/core_catalog/bindings/document.lm2#L21482)

  **Форма вызова [`bson_oid_compare`](../../docs/core_catalog/bindings/document.lm2#L21482):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_compare(input_oid1 input_oid2)
  ```

  **Реализация C:** [bson-oid.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-191)

  Источник: [bson-oid.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-36) · [LMX adapter: document.lm2:21476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21476)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_544d783a73a094e4).

  <a id="reading-method-capi_544d783a73a094e4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_compare_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21493)

  bson_oid_compare_unsafe:

  **Результат:** integer < 0, если @oid1 меньше @oid2. Ноль, если они равны.
  integer > 0, если @oid1 больше @oid2.

  **Форма вызова [`bson_oid_compare_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21493):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_compare_unsafe(input_oid1 input_oid2)
  ```

  **Реализация в заголовке:** [bson-oid.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-71) · [LMX adapter: document.lm2:21476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21476)

  Источник: [bson-oid.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-57) · [LMX adapter: document.lm2:21476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21476) · [bson-oid.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-71) · [LMX adapter: document.lm2:21476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21476)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_58ac9aa634226614).

  <a id="reading-method-capi_58ac9aa634226614"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_equal`](../../docs/core_catalog/bindings/document.lm2#L21503)

  **Форма вызова [`bson_oid_equal`](../../docs/core_catalog/bindings/document.lm2#L21503):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_equal(input_oid1 input_oid2)
  ```

  **Реализация C:** [bson-oid.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-202)

  Источник: [bson-oid.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-40) · [LMX adapter: document.lm2:21497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21497)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0bb5775a7421fcdb).

  <a id="reading-method-capi_0bb5775a7421fcdb"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_equal_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21513)

  bson_oid_equal_unsafe:

  **Результат:** true, если @oid1 и @oid2 равны; в противном случае ложь.

  **Форма вызова [`bson_oid_equal_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21513):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_equal_unsafe(input_oid1 input_oid2)
  ```

  <a id="worked-capi_4c00eede778f1dfd"></a>
  **Пример на LMX · `bson_oid_equal_unsafe`**

  Сохраним ответ `bson_oid_equal_unsafe` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document.bson\mongo_c_driver\bson_oid_equal_unsafe(oid1 oid2)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [bson-oid.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-90) · [LMX adapter: document.lm2:21497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21497)

  Источник: [bson-oid.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-77) · [LMX adapter: document.lm2:21497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21497) · [bson-oid.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-90) · [LMX adapter: document.lm2:21497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21497)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4c00eede778f1dfd).

  <a id="reading-method-capi_4c00eede778f1dfd"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_get_time_t`](../../docs/core_catalog/bindings/document.lm2#L21522)

  **Форма вызова [`bson_oid_get_time_t`](../../docs/core_catalog/bindings/document.lm2#L21522):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_get_time_t(input_oid)
  ```

  **Реализация C:** [bson-oid.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-125)

  Источник: [bson-oid.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-44) · [LMX adapter: document.lm2:21517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21517)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0da7e12e0aa2050d).

  <a id="reading-method-capi_0da7e12e0aa2050d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_get_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21529)

  bson_oid_get_time_t_unsafe:

  **Результат:** time_t, содержащий timestamp создания UNIX.

  **Форма вызова [`bson_oid_get_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21529):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_get_time_t_unsafe(input_oid)
  ```

  **Реализация в заголовке:** [bson-oid.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-232) · [LMX adapter: document.lm2:21517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21517)

  Источник: [bson-oid.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-223) · [LMX adapter: document.lm2:21517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21517) · [bson-oid.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-232) · [LMX adapter: document.lm2:21517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21517)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_590bfc24e9dbc2b0).

  <a id="reading-method-capi_590bfc24e9dbc2b0"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_hash`](../../docs/core_catalog/bindings/document.lm2#L21538)

  **Форма вызова [`bson_oid_hash`](../../docs/core_catalog/bindings/document.lm2#L21538):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_hash(input_oid)
  ```

  **Реализация C:** [bson-oid.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-182)

  Источник: [bson-oid.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-46) · [LMX adapter: document.lm2:21533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21533)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ea4c4998906e5d06).

  <a id="reading-method-capi_ea4c4998906e5d06"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_hash_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21548)

  bson_oid_hash_unsafe:

  **Результат:** uint32_t, содержащий хеш-код.

  **Форма вызова [`bson_oid_hash_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21548):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_hash_unsafe(input_oid)
  ```

  **Реализация в заголовке:** [bson-oid.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-109) · [LMX adapter: document.lm2:21533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21533)

  Источник: [bson-oid.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-95) · [LMX adapter: document.lm2:21533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21533) · [bson-oid.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-109) · [LMX adapter: document.lm2:21533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21533)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5cb7fd1d724f8eeb).

  <a id="reading-method-capi_5cb7fd1d724f8eeb"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_is_valid`](../../docs/core_catalog/bindings/document.lm2#L18554)

  **Форма вызова [`bson_oid_is_valid`](../../docs/core_catalog/bindings/document.lm2#L18554):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_is_valid(input_str input_length)
  ```

  **Реализация C:** [bson-oid.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-224)

  Источник: [bson-oid.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-42) · [LMX adapter: document.lm2:18547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18547)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3d648f6f66147eba).

  <a id="reading-method-capi_3d648f6f66147eba"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_parse_hex_char`](../../docs/core_catalog/bindings/document.lm2#L18183)

  bson_oid_parse_hex_char:

  **Результат:** integer между 0 и 15.

  **Форма вызова [`bson_oid_parse_hex_char`](../../docs/core_catalog/bindings/document.lm2#L18183):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_parse_hex_char(input_hex)
  ```

  **Реализация в заголовке:** [bson-oid.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-152) · [LMX adapter: document.lm2:18174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18174)

  Источник: [bson-oid.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-141) · [LMX adapter: document.lm2:18174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18174) · [bson-oid.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-152) · [LMX adapter: document.lm2:18174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18174)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b507257395e7b727).

  <a id="reading-method-capi_b507257395e7b727"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_oid_to_string`](../../docs/core_catalog/bindings/document.lm2#L20649)

  **Форма вызова [`bson_oid_to_string`](../../docs/core_catalog/bindings/document.lm2#L20649):**

  ```lm2
  document.bson\mongo_c_driver\bson_oid_to_string(input_oid input_str)
  ```

  **Реализация C:** [bson-oid.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-134)

  Источник: [bson-oid.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-54) · [LMX adapter: document.lm2:20643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20643)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5484ce8e8cf58652).

  <a id="reading-method-capi_5484ce8e8cf58652"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

### UTF-8

| Аргументы | Назначение и использование |
| --- | --- |
| `utf8`, `utf8_len`, `len`, `unichar`, `allow_null` | UTF-8 с длиной в байтах либо одна кодовая точка Unicode. allow_null разрешает байт NUL внутри проверяемого диапазона. |

- [`document.bson\bson_utf8_from_unichar`](../../docs/core_catalog/bindings/document.lm2#L18268)

  **Форма вызова [`bson_utf8_from_unichar`](../../docs/core_catalog/bindings/document.lm2#L18268):**

  ```lm2
  document.bson\mongo_c_driver\bson_utf8_from_unichar(input_unichar input_utf8 input_len)
  ```

  **Реализация C:** [bson-utf8.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-358)

  Источник: [bson-utf8.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.h&lang=ru#line-40) · [LMX adapter: document.lm2:18260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18260)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_41d16f89f6f004dd).

  <a id="reading-method-capi_41d16f89f6f004dd"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_utf8_get_char`](../../docs/core_catalog/bindings/document.lm2#L18221)

  **Форма вызова [`bson_utf8_get_char`](../../docs/core_catalog/bindings/document.lm2#L18221):**

  ```lm2
  document.bson\mongo_c_driver\bson_utf8_get_char(input_utf8)
  ```

  **Реализация C:** [bson-utf8.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-280)

  Источник: [bson-utf8.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.h&lang=ru#line-36) · [LMX adapter: document.lm2:18216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18216) · [bson-utf8.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-268)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_53681e44c21d31fa).

  <a id="reading-method-capi_53681e44c21d31fa"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_utf8_next_char`](../../docs/core_catalog/bindings/document.lm2#L18212)

  **Форма вызова [`bson_utf8_next_char`](../../docs/core_catalog/bindings/document.lm2#L18212):**

  ```lm2
  document.bson\mongo_c_driver\bson_utf8_next_char(input_utf8)
  ```

  **Реализация C:** [bson-utf8.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-321)

  Источник: [bson-utf8.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.h&lang=ru#line-38) · [LMX adapter: document.lm2:18207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18207) · [bson-utf8.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-309)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_73a2bbd8935ee33b).

  <a id="reading-method-capi_73a2bbd8935ee33b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_utf8_validate`](../../docs/core_catalog/bindings/document.lm2#L18579)

  **Форма вызова [`bson_utf8_validate`](../../docs/core_catalog/bindings/document.lm2#L18579):**

  ```lm2
  document.bson\mongo_c_driver\bson_utf8_validate(input_utf8 input_utf8_len input_allow_null)
  ```

  <a id="worked-capi_8d00c5b16d2bf8be"></a>
  **Пример на LMX · `bson_utf8_validate`**

  Сохраним ответ `bson_utf8_validate` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document.bson\mongo_c_driver\bson_utf8_validate(utf8 utf8_len allow_null)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bson-utf8.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-66)

  Источник: [bson-utf8.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.h&lang=ru#line-32) · [LMX adapter: document.lm2:18570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18570) · [bson-utf8.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8d00c5b16d2bf8be).

  <a id="reading-method-capi_8d00c5b16d2bf8be"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

### Представления, память и сведения о версии

| Аргументы | Назначение и использование |
| --- | --- |
| `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `view`, `v`, `value`, `key`, `vtable`, `error`, `domain`, `code` | Значение/представление BSON, ключ поиска либо таблица аллокаторов. Domain/code и format формируют диагностическую ошибку. |

- [`document.bson\bson_context_get_default`](../../docs/core_catalog/bindings/document.lm2#L20998)

  **Форма вызова [`bson_context_get_default`](../../docs/core_catalog/bindings/document.lm2#L20998):**

  ```lm2
  document.bson\mongo_c_driver\bson_context_get_default()
  ```

  **Реализация C:** [bson-context.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.c&lang=ru#line-337)

  Источник: [bson-context.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.h&lang=ru#line-58) · [LMX adapter: document.lm2:20993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20993)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9536a00f9d8450ac).

  <a id="reading-method-capi_9536a00f9d8450ac"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_get_data`](../../docs/core_catalog/bindings/document.lm2#L21578)

  **Форма вызова [`bson_get_data`](../../docs/core_catalog/bindings/document.lm2#L21578):**

  ```lm2
  document.bson\mongo_c_driver\bson_get_data(input_bson)
  ```

  **Реализация C:** [bson.c:2320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2320)

  Источник: [bson.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-353) · [LMX adapter: document.lm2:21573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21573) · [bson.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-346) · [LMX adapter: document.lm2:21573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21573)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_81c1dccd6b0d0fd2).

  <a id="reading-method-capi_81c1dccd6b0d0fd2"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_get_major_version`](../../docs/core_catalog/bindings/document.lm2#L20957)

  bson_get_major_version:

  **Форма вызова [`bson_get_major_version`](../../docs/core_catalog/bindings/document.lm2#L20957):**

  ```lm2
  document.bson\mongo_c_driver\bson_get_major_version()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательная function для возврата основной версии библиотеки во время выполнения.

  </details>

  **Реализация C:** [bson-version-functions.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-27)

  Источник: [bson-version-functions.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-21) · [bson-version-functions.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.h&lang=ru#line-29) · [LMX adapter: document.lm2:20951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20951)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_198a741c0cd2d423).

  <a id="reading-method-capi_198a741c0cd2d423"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_get_micro_version`](../../docs/core_catalog/bindings/document.lm2#L20963)

  bson_get_micro_version:

  **Форма вызова [`bson_get_micro_version`](../../docs/core_catalog/bindings/document.lm2#L20963):**

  ```lm2
  document.bson\mongo_c_driver\bson_get_micro_version()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательная function для возврата микроверсии библиотеки во время выполнения.

  </details>

  **Реализация C:** [bson-version-functions.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-49)

  Источник: [bson-version-functions.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-43) · [bson-version-functions.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.h&lang=ru#line-33) · [LMX adapter: document.lm2:20951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20951)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_644d8d6ec642bb68).

  <a id="reading-method-capi_644d8d6ec642bb68"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_get_minor_version`](../../docs/core_catalog/bindings/document.lm2#L20969)

  bson_get_minor_version:

  **Форма вызова [`bson_get_minor_version`](../../docs/core_catalog/bindings/document.lm2#L20969):**

  ```lm2
  document.bson\mongo_c_driver\bson_get_minor_version()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательная function для возврата дополнительной версии библиотеки во время выполнения.

  </details>

  **Реализация C:** [bson-version-functions.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-38)

  Источник: [bson-version-functions.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-32) · [bson-version-functions.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.h&lang=ru#line-31) · [LMX adapter: document.lm2:20951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20951)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3477be4ff319dfda).

  <a id="reading-method-capi_3477be4ff319dfda"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_get_monotonic_time`](../../docs/core_catalog/bindings/document.lm2#L20980)

  --------------------------------------------------------------------------

  **Результат:** Монотонные часы в микросекундах.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`bson_get_monotonic_time`](../../docs/core_catalog/bindings/document.lm2#L20980):**

  ```lm2
  document.bson\mongo_c_driver\bson_get_monotonic_time()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  bson_get_monotonic_time --

  Возвращает монотонное системное время, если оно доступно. По возможности
  используются monotonic clock. Однако некоторые системы могут
  не поддерживать такую возможность.

  </details>

  **Реализация C:** [bson-clock.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-clock.c&lang=ru#line-114)

  Источник: [bson-clock.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-clock.c&lang=ru#line-95) · [bson-clock.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-clock.h&lang=ru#line-33) · [LMX adapter: document.lm2:20972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20972)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4a769ac09f1854f1).

  <a id="reading-method-capi_4a769ac09f1854f1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_get_version`](../../docs/core_catalog/bindings/document.lm2#L20948)

  bson_get_version:

  **Форма вызова [`bson_get_version`](../../docs/core_catalog/bindings/document.lm2#L20948):**

  ```lm2
  document.bson\mongo_c_driver\bson_get_version()
  ```

  <a id="worked-capi_7ee1338abd8c6261"></a>
  **Пример на LMX · `bson_get_version`**

  Сохраним адрес, возвращённый `bson_get_version`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char document.bson\mongo_c_driver\bson_get_version()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательная function для возврата строковой версии библиотеки во время выполнения.

  </details>

  **Реализация C:** [bson-version-functions.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-60)

  Источник: [bson-version-functions.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-54) · [bson-version-functions.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.h&lang=ru#line-35) · [LMX adapter: document.lm2:20932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20932)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7ee1338abd8c6261).

  <a id="reading-method-capi_7ee1338abd8c6261"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_has_field`](../../docs/core_catalog/bindings/document.lm2#L20725)

  **Форма вызова [`bson_has_field`](../../docs/core_catalog/bindings/document.lm2#L20725):**

  ```lm2
  document.bson\mongo_c_driver\bson_has_field(input_bson input_key)
  ```

  **Реализация C:** [bson.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2347)

  Источник: [bson.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-378) · [LMX adapter: document.lm2:20718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20718) · [bson.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-368) · [LMX adapter: document.lm2:20718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20718)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5f44bfe8a2946141).

  <a id="reading-method-capi_5f44bfe8a2946141"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_is_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L21712)

  **Форма вызова [`bson_is_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L21712):**

  ```lm2
  document.bson\mongo_c_driver\bson_is_power_of_two(input_v)
  ```

  **Реализация в заголовке:** [bson-types.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-466) · [LMX adapter: document.lm2:21707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21707)

  Источник: [bson-types.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-466) · [LMX adapter: document.lm2:21707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21707)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_88e7b6a8dd1bdc55).

  <a id="reading-method-capi_88e7b6a8dd1bdc55"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_mem_set_vtable`](../../docs/core_catalog/bindings/document.lm2#L21471)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`bson_mem_set_vtable`](../../docs/core_catalog/bindings/document.lm2#L21471):**

  ```lm2
  document.bson\mongo_c_driver\bson_mem_set_vtable(input_vtable)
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

  Источник: [memory.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-461) · [memory.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-39) · [LMX adapter: document.lm2:21465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21465)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cb4e6427fa92f7b3).

  <a id="reading-method-capi_cb4e6427fa92f7b3"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_next_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L21702)

  bson_next_power_of_two:

  **Результат:** Очередная сила 2 от @v.

  **Форма вызова [`bson_next_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L21702):**

  ```lm2
  document.bson\mongo_c_driver\bson_next_power_of_two(input_v)
  ```

  **Реализация в заголовке:** [bson-types.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-448) · [LMX adapter: document.lm2:21694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21694)

  Источник: [bson-types.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-436) · [LMX adapter: document.lm2:21694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21694) · [bson-types.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-448) · [LMX adapter: document.lm2:21694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21694)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_540eb701685154e0).

  <a id="reading-method-capi_540eb701685154e0"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_set_error`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a2e8e6ae5474efe1)

  **Форма вызова `bson_set_error`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [error.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.c&lang=ru#line-67)

  Источник: [error.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-45) · [Описание LMX: databases_mongo_c_driver.lmx:1309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1309) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Описание LMX: databases_mongo_c_driver.lmx:1309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1309)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a2e8e6ae5474efe1).

  <a id="reading-method-capi_a2e8e6ae5474efe1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_value_destroy`](../../docs/core_catalog/bindings/document.lm2#L21233)

  **Форма вызова [`bson_value_destroy`](../../docs/core_catalog/bindings/document.lm2#L21233):**

  ```lm2
  document.bson\mongo_c_driver\bson_value_destroy(input_value)
  ```

  **Реализация C:** [bson-value.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-value.c&lang=ru#line-152)

  Источник: [bson-value.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-value.h&lang=ru#line-34) · [LMX adapter: document.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21228) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-263) · [LMX adapter: document.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21228)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a3f2ffe826b515df).

  <a id="reading-method-capi_a3f2ffe826b515df"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_binary_view_impl_as_const`](../../docs/core_catalog/bindings/document.lm2#L18044)

  Деталь реализации. Получите константную ссылку из неконстантной ссылки без повторной проверки.

  **Форма вызова [`bson_vector_binary_view_impl_as_const`](../../docs/core_catalog/bindings/document.lm2#L18044):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_binary_view_impl_as_const(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-67) · [LMX adapter: document.lm2:18037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18037)

  Источник: [bson-vector.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-65) · [LMX adapter: document.lm2:18037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18037) · [bson-vector.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-67) · [LMX adapter: document.lm2:18037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18037)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_62db4ed9dd33d10d).

  <a id="reading-method-capi_62db4ed9dd33d10d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_float32_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18064)

  **Форма вызова [`bson_vector_float32_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18064):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_float32_view_as_const(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-117) · [LMX adapter: document.lm2:18059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18059)

  Источник: [bson-vector.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-117) · [LMX adapter: document.lm2:18059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18059)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ca81305b1753ef36).

  <a id="reading-method-capi_ca81305b1753ef36"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_int8_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18102)

  **Форма вызова [`bson_vector_int8_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18102):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_int8_view_as_const(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-109) · [LMX adapter: document.lm2:18097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18097)

  Источник: [bson-vector.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-109) · [LMX adapter: document.lm2:18097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18097)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_91d503d7c4fb4325).

  <a id="reading-method-capi_91d503d7c4fb4325"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18150)

  **Форма вызова [`bson_vector_packed_bit_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18150):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_view_as_const(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-125) · [LMX adapter: document.lm2:18145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18145)

  Источник: [bson-vector.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-125) · [LMX adapter: document.lm2:18145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18145)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5e208409477d38d6).

  <a id="reading-method-capi_5e208409477d38d6"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

<a id="example-capi_198a741c0cd2d423"></a>
#### Пример на LMX · `bson_get_major_version`

Проверим, относится ли библиотека для двоичных документов BSON к ветке 2.x.

```lm2
BsonSeriesTwo:
    return: int
    run:
        major :int document.bson\mongo_c_driver\bson_get_major_version()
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

- [`document.bson\bson_iter_find`](../../docs/core_catalog/bindings/document.lm2#L19147)

  **Форма вызова [`bson_iter_find`](../../docs/core_catalog/bindings/document.lm2#L19147):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_find(input_iter input_key)
  ```

  **Реализация C:** [bson-iter.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-338)

  Источник: [bson-iter.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-281) · [LMX adapter: document.lm2:19140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19140) · [bson-iter.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-338)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_60720ea7833f6ad3).

  <a id="reading-method-capi_60720ea7833f6ad3"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_find_case`](../../docs/core_catalog/bindings/document.lm2#L19153)

  **Форма вызова [`bson_iter_find_case`](../../docs/core_catalog/bindings/document.lm2#L19153):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_find_case(input_iter input_key)
  ```

  **Реализация C:** [bson-iter.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-367)

  Источник: [bson-iter.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-289) · [LMX adapter: document.lm2:19140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19140) · [bson-iter.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-367)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5ed59baac22c2e70).

  <a id="reading-method-capi_5ed59baac22c2e70"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_find_descendant`](../../docs/core_catalog/bindings/document.lm2#L19182)

  **Форма вызова [`bson_iter_find_descendant`](../../docs/core_catalog/bindings/document.lm2#L19182):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_find_descendant(input_iter input_dotkey input_descendant)
  ```

  **Реализация C:** [bson-iter.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-402)

  Источник: [bson-iter.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-293) · [LMX adapter: document.lm2:19172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19172) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:19172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19172)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_42b1efdee2c467bb).

  <a id="reading-method-capi_42b1efdee2c467bb"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L19167)

  **Форма вызова [`bson_iter_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L19167):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_find_w_len(input_iter input_key input_keylen)
  ```

  **Реализация C:** [bson-iter.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-297)

  Источник: [bson-iter.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-285) · [LMX adapter: document.lm2:19158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19158) · [bson-iter.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-297)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b9ecd3bd881d1b44).

  <a id="reading-method-capi_b9ecd3bd881d1b44"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_key`](../../docs/core_catalog/bindings/document.lm2#L21308)

  **Форма вызова [`bson_iter_key`](../../docs/core_catalog/bindings/document.lm2#L21308):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_key(input_iter)
  ```

  **Реализация C:** [bson-iter.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-455)

  Источник: [bson-iter.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-350) · [LMX adapter: document.lm2:21302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21302) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:21302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21302)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9fbe7e321df42efe).

  <a id="reading-method-capi_9fbe7e321df42efe"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L21452)

  **Форма вызова [`bson_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L21452):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_key_len(input_iter)
  ```

  **Реализация C:** [bson-iter.c:2576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2576)

  Источник: [bson-iter.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-353) · [LMX adapter: document.lm2:21446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21446) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:21446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21446)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cb79603ed85b9dfc).

  <a id="reading-method-capi_cb79603ed85b9dfc"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_key_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21315)

  bson_iter_key_unsafe:

  **Результат:** string, которую не следует изменять или освобождать.

  **Форма вызова [`bson_iter_key_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21315):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_key_unsafe(input_iter)
  ```

  **Реализация в заголовке:** [bson-iter.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-365) · [LMX adapter: document.lm2:21302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21302)

  Источник: [bson-iter.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-356) · [LMX adapter: document.lm2:21302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21302) · [bson-iter.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-365) · [LMX adapter: document.lm2:21302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21302)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_90b8873a8bcdf0fe).

  <a id="reading-method-capi_90b8873a8bcdf0fe"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_next`](../../docs/core_catalog/bindings/document.lm2#L21111)

  **Форма вызова [`bson_iter_next`](../../docs/core_catalog/bindings/document.lm2#L21111):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_next(input_iter)
  ```

  <a id="worked-capi_dceece65b10dd4fa"></a>
  **Пример на LMX · `bson_iter_next`**

  Сохраним ответ `bson_iter_next` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document.bson\mongo_c_driver\bson_iter_next(iter)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bson-iter.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-843)

  Источник: [bson-iter.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-297) · [LMX adapter: document.lm2:21105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21105) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:21105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21105)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dceece65b10dd4fa).

  <a id="reading-method-capi_dceece65b10dd4fa"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_offset`](../../docs/core_catalog/bindings/document.lm2#L21131)

  **Форма вызова [`bson_iter_offset`](../../docs/core_catalog/bindings/document.lm2#L21131):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_offset(input_iter)
  ```

  **Реализация C:** [bson-iter.c:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2622)

  Источник: [bson-iter.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-548) · [LMX adapter: document.lm2:21125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21125) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:21125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21125)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_883de86d45c3f591).

  <a id="reading-method-capi_883de86d45c3f591"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_overwrite_binary`](../../docs/core_catalog/bindings/document.lm2#L19135)

  **Форма вызова [`bson_iter_overwrite_binary`](../../docs/core_catalog/bindings/document.lm2#L19135):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_overwrite_binary(input_iter input_subtype input_binary_len input_binary)
  ```

  **Реализация C:** [bson-iter.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-964)

  Источник: [bson-iter.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-128) · [LMX adapter: document.lm2:19125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19125) · [bson-iter.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-949)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_378ef0171070989e).

  <a id="reading-method-capi_378ef0171070989e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_overwrite_bool`](../../docs/core_catalog/bindings/document.lm2#L19270)

  **Форма вызова [`bson_iter_overwrite_bool`](../../docs/core_catalog/bindings/document.lm2#L19270):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_overwrite_bool(input_iter input_value)
  ```

  **Реализация C:** [bson-iter.c:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2306)

  Источник: [bson-iter.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-529) · [LMX adapter: document.lm2:19263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19263) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:19263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19263)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f804b16bda2b027d).

  <a id="reading-method-capi_f804b16bda2b027d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_overwrite_date_time`](../../docs/core_catalog/bindings/document.lm2#L19251)

  **Форма вызова [`bson_iter_overwrite_date_time`](../../docs/core_catalog/bindings/document.lm2#L19251):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_overwrite_date_time(input_iter input_value)
  ```

  **Реализация C:** [bson-iter.c:2341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2341)

  Источник: [bson-iter.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-541) · [LMX adapter: document.lm2:19244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19244) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:19244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19244)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f2945e39f08023af).

  <a id="reading-method-capi_f2945e39f08023af"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_overwrite_decimal128`](../../docs/core_catalog/bindings/document.lm2#L19283)

  **Форма вызова [`bson_iter_overwrite_decimal128`](../../docs/core_catalog/bindings/document.lm2#L19283):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_overwrite_decimal128(input_iter input_value)
  ```

  **Реализация C:** [bson-iter.c:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2455)

  Источник: [bson-iter.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-525) · [LMX adapter: document.lm2:19275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19275) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:19275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19275)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b75b4273557bfd99).

  <a id="reading-method-capi_b75b4273557bfd99"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_overwrite_double`](../../docs/core_catalog/bindings/document.lm2#L19227)

  **Форма вызова [`bson_iter_overwrite_double`](../../docs/core_catalog/bindings/document.lm2#L19227):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_overwrite_double(input_iter input_value)
  ```

  **Реализация C:** [bson-iter.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2427)

  Источник: [bson-iter.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-521) · [LMX adapter: document.lm2:19220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19220) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:19220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19220)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_eac57ea174cf5de9).

  <a id="reading-method-capi_eac57ea174cf5de9"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_overwrite_int32`](../../docs/core_catalog/bindings/document.lm2#L19239)

  **Форма вызова [`bson_iter_overwrite_int32`](../../docs/core_catalog/bindings/document.lm2#L19239):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_overwrite_int32(input_iter input_value)
  ```

  **Реализация C:** [bson-iter.c:2369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2369)

  Источник: [bson-iter.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-513) · [LMX adapter: document.lm2:19232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19232) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:19232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19232)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1e21253425891569).

  <a id="reading-method-capi_1e21253425891569"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_overwrite_int64`](../../docs/core_catalog/bindings/document.lm2#L19258)

  **Форма вызова [`bson_iter_overwrite_int64`](../../docs/core_catalog/bindings/document.lm2#L19258):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_overwrite_int64(input_iter input_value)
  ```

  **Реализация C:** [bson-iter.c:2398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2398)

  Источник: [bson-iter.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-517) · [LMX adapter: document.lm2:19244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19244) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:19244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19244)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_05cb96b26fa648b1).

  <a id="reading-method-capi_05cb96b26fa648b1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_overwrite_oid`](../../docs/core_catalog/bindings/document.lm2#L19295)

  **Форма вызова [`bson_iter_overwrite_oid`](../../docs/core_catalog/bindings/document.lm2#L19295):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_overwrite_oid(input_iter input_value)
  ```

  **Реализация C:** [bson-iter.c:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2318)

  Источник: [bson-iter.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-533) · [LMX adapter: document.lm2:19288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19288) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:19288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19288)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_87aed7d9cf859057).

  <a id="reading-method-capi_87aed7d9cf859057"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_overwrite_timestamp`](../../docs/core_catalog/bindings/document.lm2#L19377)

  **Форма вызова [`bson_iter_overwrite_timestamp`](../../docs/core_catalog/bindings/document.lm2#L19377):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_overwrite_timestamp(input_iter input_timestamp input_increment)
  ```

  **Реализация C:** [bson-iter.c:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2329)

  Источник: [bson-iter.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-537) · [LMX adapter: document.lm2:19369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19369) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:19369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19369)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_50ff7e52c29b311e).

  <a id="reading-method-capi_50ff7e52c29b311e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_recurse`](../../docs/core_catalog/bindings/document.lm2#L20477)

  **Форма вызова [`bson_iter_recurse`](../../docs/core_catalog/bindings/document.lm2#L20477):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_recurse(input_iter input_child)
  ```

  **Реализация C:** [bson-iter.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-155)

  Источник: [bson-iter.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-509) · [LMX adapter: document.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20468) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20468)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_754c3b01dc0afd9d).

  <a id="reading-method-capi_754c3b01dc0afd9d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_type`](../../docs/core_catalog/bindings/document.lm2#L21291)

  **Форма вызова [`bson_iter_type`](../../docs/core_catalog/bindings/document.lm2#L21291):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_type(input_iter)
  ```

  **Реализация C:** [bson-iter.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-481)

  Источник: [bson-iter.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-488) · [LMX adapter: document.lm2:21285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21285) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:21285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21285)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1e409c8e9d83e5e7).

  <a id="reading-method-capi_1e409c8e9d83e5e7"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_type_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21298)

  bson_iter_type_unsafe:

  **Результат:** А bson_type_t.

  **Форма вызова [`bson_iter_type_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21298):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_type_unsafe(input_iter)
  ```

  **Реализация в заголовке:** [bson-iter.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-500) · [LMX adapter: document.lm2:21285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21285)

  Источник: [bson-iter.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-491) · [LMX adapter: document.lm2:21285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21285) · [bson-iter.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-500) · [LMX adapter: document.lm2:21285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21285)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_81d3cf6e81973718).

  <a id="reading-method-capi_81d3cf6e81973718"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_visit_all`](../../docs/core_catalog/bindings/document.lm2#L19364)

  **Форма вызова [`bson_iter_visit_all`](../../docs/core_catalog/bindings/document.lm2#L19364):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_visit_all(input_iter input_visitor input_data)
  ```

  **Реализация C:** [bson-iter.c:2016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2016)

  Источник: [bson-iter.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-545) · [LMX adapter: document.lm2:19354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19354) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:19354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19354)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a57051ccec106266).

  <a id="reading-method-capi_a57051ccec106266"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

### Чтение типизированного значения

| Аргументы | Назначение и использование |
| --- | --- |
| `iter`, `writer`, `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `length`, `array_len`, `array`, `document_len`, `document`, `binary_len`, `binary`, `subtype` | Места для прочитанного значения и его длины. Диапазоны массива, документа, binary и scope ссылаются на данные BSON; их время жизни связано с документом. |
| `view_out`, `dec`, `tv`, `collection_len`, `collection`, `timestamp`, `increment`, `iter_a` | Представление вектора, Decimal128, время или части специального значения; iter_a/iter_b задают два binary-значения для проверки равенства. |

- [`document.bson\bson_iter_array`](../../docs/core_catalog/bindings/document.lm2#L20599)

  **Форма вызова [`bson_iter_array`](../../docs/core_catalog/bindings/document.lm2#L20599):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_array(input_iter input_array_len input_array)
  ```

  **Реализация C:** [bson-iter.c:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1968)

  Источник: [bson-iter.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-121) · [LMX adapter: document.lm2:20591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20591) · [bson-iter.c:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1929)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7fc1997b6e04254d).

  <a id="reading-method-capi_7fc1997b6e04254d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_as_bool`](../../docs/core_catalog/bindings/document.lm2#L21395)

  **Форма вызова [`bson_iter_as_bool`](../../docs/core_catalog/bindings/document.lm2#L21395):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_as_bool(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1123)

  Источник: [bson-iter.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-476) · [LMX adapter: document.lm2:21389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21389) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:21389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21389)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5f2c994278443913).

  <a id="reading-method-capi_5f2c994278443913"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_as_double`](../../docs/core_catalog/bindings/document.lm2#L21325)

  **Форма вызова [`bson_iter_as_double`](../../docs/core_catalog/bindings/document.lm2#L21325):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_as_double(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1197)

  Источник: [bson-iter.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-176) · [LMX adapter: document.lm2:21319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21319) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:21319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21319)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3012111229181444).

  <a id="reading-method-capi_3012111229181444"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_as_int64`](../../docs/core_catalog/bindings/document.lm2#L21366)

  **Форма вызова [`bson_iter_as_int64`](../../docs/core_catalog/bindings/document.lm2#L21366):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_as_int64(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1296)

  Источник: [bson-iter.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-253) · [LMX adapter: document.lm2:21360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21360) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:21360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21360)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4bd51adc930a1dd8).

  <a id="reading-method-capi_4bd51adc930a1dd8"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_binary`](../../docs/core_catalog/bindings/document.lm2#L20492)

  **Форма вызова [`bson_iter_binary`](../../docs/core_catalog/bindings/document.lm2#L20492):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_binary(input_iter input_subtype input_binary_len input_binary)
  ```

  **Реализация C:** [bson-iter.c:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-886)

  Источник: [bson-iter.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-125) · [LMX adapter: document.lm2:20482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20482) · [bson-iter.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-874)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_231af2806ceba699).

  <a id="reading-method-capi_231af2806ceba699"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_binary_equal`](../../docs/core_catalog/bindings/document.lm2#L21272)

  **Форма вызова [`bson_iter_binary_equal`](../../docs/core_catalog/bindings/document.lm2#L21272):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_binary_equal(input_iter_a input_iter_b)
  ```

  **Реализация C:** [bson-iter.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1055)

  Источник: [bson-iter.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-134) · [LMX adapter: document.lm2:21266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21266) · [bson-iter.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1041)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cfc8f8a00dd45d1f).

  <a id="reading-method-capi_cfc8f8a00dd45d1f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_binary_subtype`](../../docs/core_catalog/bindings/document.lm2#L21281)

  **Форма вызова [`bson_iter_binary_subtype`](../../docs/core_catalog/bindings/document.lm2#L21281):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_binary_subtype(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1025)

  Источник: [bson-iter.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-131) · [LMX adapter: document.lm2:21276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21276) · [bson-iter.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1011)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_db5c235298410eb4).

  <a id="reading-method-capi_db5c235298410eb4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_bool`](../../docs/core_catalog/bindings/document.lm2#L21401)

  **Форма вызова [`bson_iter_bool`](../../docs/core_catalog/bindings/document.lm2#L21401):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_bool(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1090)

  Источник: [bson-iter.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-452) · [LMX adapter: document.lm2:21389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21389) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:21389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21389)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7ed3b77373d21200).

  <a id="reading-method-capi_7ed3b77373d21200"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_bool_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21408)

  bson_iter_bool_unsafe:

  **Результат:** истина или ложь.

  **Форма вызова [`bson_iter_bool_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21408):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_bool_unsafe(input_iter)
  ```

  <a id="worked-capi_bea4310726c3eb09"></a>
  **Пример на LMX · `bson_iter_bool_unsafe`**

  Сохраним ответ `bson_iter_bool_unsafe` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document.bson\mongo_c_driver\bson_iter_bool_unsafe(iter)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [bson-iter.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-464) · [LMX adapter: document.lm2:21389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21389)

  Источник: [bson-iter.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-455) · [LMX adapter: document.lm2:21389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21389) · [bson-iter.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-464) · [LMX adapter: document.lm2:21389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21389)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bea4310726c3eb09).

  <a id="reading-method-capi_bea4310726c3eb09"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_code`](../../docs/core_catalog/bindings/document.lm2#L20538)

  **Форма вызова [`bson_iter_code`](../../docs/core_catalog/bindings/document.lm2#L20538):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_code(input_iter input_length)
  ```

  **Реализация C:** [bson-iter.c:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1525)

  Источник: [bson-iter.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-138) · [LMX adapter: document.lm2:20531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20531) · [bson-iter.c:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1511)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ea092c5ff93272a5).

  <a id="reading-method-capi_ea092c5ff93272a5"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_code_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20547)

  bson_iter_code_unsafe:

  **Результат:** string, которую не следует изменять или освобождать.

  **Форма вызова [`bson_iter_code_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20547):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_code_unsafe(input_iter input_length)
  ```

  **Реализация в заголовке:** [bson-iter.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-151) · [LMX adapter: document.lm2:20531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20531)

  Источник: [bson-iter.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-141) · [LMX adapter: document.lm2:20531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20531) · [bson-iter.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-151) · [LMX adapter: document.lm2:20531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20531)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_66ddf140c5fb4ac8).

  <a id="reading-method-capi_66ddf140c5fb4ac8"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_codewscope`](../../docs/core_catalog/bindings/document.lm2#L20638)

  **Форма вызова [`bson_iter_codewscope`](../../docs/core_catalog/bindings/document.lm2#L20638):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_codewscope(input_iter input_length input_scope_len input_scope)
  ```

  **Реализация C:** [bson-iter.c:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1574)

  Источник: [bson-iter.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-161) · [LMX adapter: document.lm2:20628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20628) · [bson-iter.c:1556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1556)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_161596caa78aa80d).

  <a id="reading-method-capi_161596caa78aa80d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_date_time`](../../docs/core_catalog/bindings/document.lm2#L21372)

  **Форма вызова [`bson_iter_date_time`](../../docs/core_catalog/bindings/document.lm2#L21372):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_date_time(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1738)

  Источник: [bson-iter.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-399) · [LMX adapter: document.lm2:21360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21360) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:21360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21360)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_083d8c0e3bb92064).

  <a id="reading-method-capi_083d8c0e3bb92064"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L20586)

  **Форма вызова [`bson_iter_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L20586):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_dbpointer(input_iter input_collection_len input_collection input_oid)
  ```

  **Реализация C:** [bson-iter.c:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1641)

  Источник: [bson-iter.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-165) · [LMX adapter: document.lm2:20576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20576) · [bson-iter.c:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1624)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7e172cf3a97caab2).

  <a id="reading-method-capi_7e172cf3a97caab2"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_decimal128`](../../docs/core_catalog/bindings/document.lm2#L20449)

  **Форма вызова [`bson_iter_decimal128`](../../docs/core_catalog/bindings/document.lm2#L20449):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_decimal128(input_iter input_dec)
  ```

  **Реализация C:** [bson-iter.c:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1334)

  Источник: [bson-iter.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-322) · [LMX adapter: document.lm2:20440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20440) · [bson-types.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-129) · [LMX adapter: document.lm2:20440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20440)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9864a79c00423727).

  <a id="reading-method-capi_9864a79c00423727"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_decimal128_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20463)

  bson_iter_decimal128_unsafe:

  **Результат:** А #bson_decimal128_t.

  **Форма вызова [`bson_iter_decimal128_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20463):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_decimal128_unsafe(input_iter input_dec)
  ```

  **Реализация в заголовке:** [bson-iter.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-334) · [LMX adapter: document.lm2:20453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20453)

  Источник: [bson-iter.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-325) · [LMX adapter: document.lm2:20453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20453) · [bson-iter.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-334) · [LMX adapter: document.lm2:20453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20453)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6fc1c17a31589647).

  <a id="reading-method-capi_6fc1c17a31589647"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_document`](../../docs/core_catalog/bindings/document.lm2#L20611)

  **Форма вызова [`bson_iter_document`](../../docs/core_catalog/bindings/document.lm2#L20611):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_document(input_iter input_document_len input_document)
  ```

  **Реализация C:** [bson-iter.c:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1907)

  Источник: [bson-iter.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-169) · [LMX adapter: document.lm2:20603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20603) · [bson-iter.c:1867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1867)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4a139b12bf88197b).

  <a id="reading-method-capi_4a139b12bf88197b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_double`](../../docs/core_catalog/bindings/document.lm2#L21331)

  **Форма вызова [`bson_iter_double`](../../docs/core_catalog/bindings/document.lm2#L21331):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_double(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1164)

  Источник: [bson-iter.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-173) · [LMX adapter: document.lm2:21319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21319) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:21319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21319)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8c31f236d85eee8b).

  <a id="reading-method-capi_8c31f236d85eee8b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_double_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21339)

  bson_iter_double_unsafe:

  **Результат:** А double.

  **Форма вызова [`bson_iter_double_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21339):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_double_unsafe(input_iter)
  ```

  **Реализация в заголовке:** [bson-iter.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-187) · [LMX adapter: document.lm2:21319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21319)

  Источник: [bson-iter.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-178) · [LMX adapter: document.lm2:21319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21319) · [bson-iter.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-187) · [LMX adapter: document.lm2:21319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21319)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_220c2b386a0d3a03).

  <a id="reading-method-capi_220c2b386a0d3a03"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_dup_utf8`](../../docs/core_catalog/bindings/document.lm2#L20571)

  **Форма вызова [`bson_iter_dup_utf8`](../../docs/core_catalog/bindings/document.lm2#L20571):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_dup_utf8(input_iter input_length)
  ```

  **Реализация C:** [bson-iter.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1479)

  Источник: [bson-iter.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-395) · [LMX adapter: document.lm2:20563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20563) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:20563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20563)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2e0e6b897c42b812).

  <a id="reading-method-capi_2e0e6b897c42b812"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_int32`](../../docs/core_catalog/bindings/document.lm2#L21349)

  **Форма вызова [`bson_iter_int32`](../../docs/core_catalog/bindings/document.lm2#L21349):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_int32(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1233)

  Источник: [bson-iter.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-221) · [LMX adapter: document.lm2:21343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21343) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:21343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21343)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9e261f56da985841).

  <a id="reading-method-capi_9e261f56da985841"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_int32_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21356)

  bson_iter_int32_unsafe:

  **Результат:** 32-битное integer со знаком.

  **Форма вызова [`bson_iter_int32_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21356):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_int32_unsafe(input_iter)
  ```

  **Реализация в заголовке:** [bson-iter.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-233) · [LMX adapter: document.lm2:21343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21343)

  Источник: [bson-iter.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-224) · [LMX adapter: document.lm2:21343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21343) · [bson-iter.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-233) · [LMX adapter: document.lm2:21343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21343)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_03bcc75a88ce6f6c).

  <a id="reading-method-capi_03bcc75a88ce6f6c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_int64`](../../docs/core_catalog/bindings/document.lm2#L21378)

  **Форма вызова [`bson_iter_int64`](../../docs/core_catalog/bindings/document.lm2#L21378):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_int64(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1262)

  Источник: [bson-iter.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-249) · [LMX adapter: document.lm2:21360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21360) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:21360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21360)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6139a0c23082e5f9).

  <a id="reading-method-capi_6139a0c23082e5f9"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_int64_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21385)

  bson_iter_int64_unsafe:

  **Результат:** 64-битное integer со знаком.

  **Форма вызова [`bson_iter_int64_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21385):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_int64_unsafe(input_iter)
  ```

  **Реализация в заголовке:** [bson-iter.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-265) · [LMX adapter: document.lm2:21360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21360)

  Источник: [bson-iter.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-256) · [LMX adapter: document.lm2:21360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21360) · [bson-iter.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-265) · [LMX adapter: document.lm2:21360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21360)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6646ea38eedead56).

  <a id="reading-method-capi_6646ea38eedead56"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_oid`](../../docs/core_catalog/bindings/document.lm2#L21418)

  **Форма вызова [`bson_iter_oid`](../../docs/core_catalog/bindings/document.lm2#L21418):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_oid(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1366)

  Источник: [bson-iter.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-301) · [LMX adapter: document.lm2:21412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21412) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:21412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21412)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_90bc50d20e7565f2).

  <a id="reading-method-capi_90bc50d20e7565f2"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_oid_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21425)

  bson_iter_oid_unsafe:

  **Результат:** #bson_oid_t, который не следует изменять или освобождать.

  **Форма вызова [`bson_iter_oid_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21425):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_oid_unsafe(input_iter)
  ```

  **Реализация в заголовке:** [bson-iter.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-313) · [LMX adapter: document.lm2:21412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21412)

  Источник: [bson-iter.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-304) · [LMX adapter: document.lm2:21412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21412) · [bson-iter.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-313) · [LMX adapter: document.lm2:21412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21412)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8f5c53f88a373ac2).

  <a id="reading-method-capi_8f5c53f88a373ac2"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_regex`](../../docs/core_catalog/bindings/document.lm2#L20435)

  **Форма вызова [`bson_iter_regex`](../../docs/core_catalog/bindings/document.lm2#L20435):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_regex(input_iter input_options)
  ```

  **Реализация C:** [bson-iter.c:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1396)

  Источник: [bson-iter.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-480) · [LMX adapter: document.lm2:20427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20427) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:20427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20427)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_63b4cc432c5c727b).

  <a id="reading-method-capi_63b4cc432c5c727b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_symbol`](../../docs/core_catalog/bindings/document.lm2#L20553)

  **Форма вызова [`bson_iter_symbol`](../../docs/core_catalog/bindings/document.lm2#L20553):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_symbol(input_iter input_length)
  ```

  **Реализация C:** [bson-iter.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1699)

  Источник: [bson-iter.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-484) · [LMX adapter: document.lm2:20531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20531) · [bson-iter.c:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1684)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5c122c1d25eb062c).

  <a id="reading-method-capi_5c122c1d25eb062c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_time_t`](../../docs/core_catalog/bindings/document.lm2#L21435)

  **Форма вызова [`bson_iter_time_t`](../../docs/core_catalog/bindings/document.lm2#L21435):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_time_t(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1768)

  Источник: [bson-iter.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-403) · [LMX adapter: document.lm2:21429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21429) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:21429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21429)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_013820a5ce7b99ee).

  <a id="reading-method-capi_013820a5ce7b99ee"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21442)

  bson_iter_time_t_unsafe:

  **Результат:** time_t, содержащий количество секунд, прошедших с эпохи UNIX в UTC.

  **Форма вызова [`bson_iter_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21442):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_time_t_unsafe(input_iter)
  ```

  **Реализация в заголовке:** [bson-iter.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-416) · [LMX adapter: document.lm2:21429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21429)

  Источник: [bson-iter.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-406) · [LMX adapter: document.lm2:21429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21429) · [bson-iter.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-416) · [LMX adapter: document.lm2:21429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21429)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_49fa56c8628c589e).

  <a id="reading-method-capi_49fa56c8628c589e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_timestamp`](../../docs/core_catalog/bindings/document.lm2#L20623)

  **Форма вызова [`bson_iter_timestamp`](../../docs/core_catalog/bindings/document.lm2#L20623):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_timestamp(input_iter input_timestamp input_increment)
  ```

  **Реализация C:** [bson-iter.c:1803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1803)

  Источник: [bson-iter.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-448) · [LMX adapter: document.lm2:20616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20616) · [bson-iter.c:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1790)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a11dbe54a4e44afd).

  <a id="reading-method-capi_a11dbe54a4e44afd"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_timeval`](../../docs/core_catalog/bindings/document.lm2#L20519)

  **Форма вызова [`bson_iter_timeval`](../../docs/core_catalog/bindings/document.lm2#L20519):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_timeval(input_iter input_tv)
  ```

  **Реализация C:** [bson-iter.c:1849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1849)

  Источник: [bson-iter.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-423) · [LMX adapter: document.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20512) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20512)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f7b4100bed66fa49).

  <a id="reading-method-capi_f7b4100bed66fa49"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_timeval_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20526)

  bson_iter_timeval_unsafe:

  **Форма вызова [`bson_iter_timeval_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20526):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_timeval_unsafe(input_iter input_tv)
  ```

  **Реализация в заголовке:** [bson-iter.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-434) · [LMX adapter: document.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20512)

  Источник: [bson-iter.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-426) · [LMX adapter: document.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20512) · [bson-iter.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-434) · [LMX adapter: document.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20512)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fe8f9fca4fe74911).

  <a id="reading-method-capi_fe8f9fca4fe74911"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_utf8`](../../docs/core_catalog/bindings/document.lm2#L20559)

  **Форма вызова [`bson_iter_utf8`](../../docs/core_catalog/bindings/document.lm2#L20559):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_utf8(input_iter input_length)
  ```

  **Реализация C:** [bson-iter.c:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1439)

  Источник: [bson-iter.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-374) · [LMX adapter: document.lm2:20531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20531) · [bson-iter.c:1426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1426)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_73c32af600cde95b).

  <a id="reading-method-capi_73c32af600cde95b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_utf8_len_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21460)

  bson_iter_utf8_len_unsafe:

  **Форма вызова [`bson_iter_utf8_len_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21460):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_utf8_len_unsafe(input_iter)
  ```

  **Реализация в заголовке:** [bson-iter.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-104) · [LMX adapter: document.lm2:21446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21446)

  Источник: [bson-iter.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-95) · [LMX adapter: document.lm2:21446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21446) · [bson-iter.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-104) · [LMX adapter: document.lm2:21446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21446)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dce0fdbd6471e48e).

  <a id="reading-method-capi_dce0fdbd6471e48e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_utf8_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20507)

  bson_iter_utf8_unsafe:

  **Результат:** string, которую не следует изменять или освобождать.

  **Форма вызова [`bson_iter_utf8_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20507):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_utf8_unsafe(input_iter input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Аналогично bson_iter_utf8(), но не выполняет проверку целостности.

  </details>

  **Реализация в заголовке:** [bson-iter.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-385) · [LMX adapter: document.lm2:20497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20497)

  Источник: [bson-iter.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-377) · [LMX adapter: document.lm2:20497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20497) · [bson-iter.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-385) · [LMX adapter: document.lm2:20497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20497)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f9b17180c191a23b).

  <a id="reading-method-capi_f9b17180c191a23b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_iter_value`](../../docs/core_catalog/bindings/document.lm2#L21121)

  **Форма вызова [`bson_iter_value`](../../docs/core_catalog/bindings/document.lm2#L21121):**

  ```lm2
  document.bson\mongo_c_driver\bson_iter_value(input_iter)
  ```

  **Реализация C:** [bson-iter.c:2489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2489)

  Источник: [bson-iter.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-92) · [LMX adapter: document.lm2:21115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21115) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:21115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21115)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_663bcdd3e8ffb134).

  <a id="reading-method-capi_663bcdd3e8ffb134"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_float32_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20232)

  **Форма вызова [`bson_vector_float32_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20232):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_float32_const_view_from_iter(input_view_out input_iter)
  ```

  **Реализация C:** [bson-vector.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-246)

  Источник: [bson-vector.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-171) · [LMX adapter: document.lm2:20224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20224) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:20224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20224)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d282e9e237746148).

  <a id="reading-method-capi_d282e9e237746148"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_float32_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20245)

  **Форма вызова [`bson_vector_float32_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20245):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_float32_view_from_iter(input_view_out input_iter)
  ```

  **Реализация C:** [bson-vector.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-231)

  Источник: [bson-vector.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-168) · [LMX adapter: document.lm2:20237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20237) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:20237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20237)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d782c8895d9b5983).

  <a id="reading-method-capi_d782c8895d9b5983"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_int8_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20287)

  **Форма вызова [`bson_vector_int8_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20287):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_int8_const_view_from_iter(input_view_out input_iter)
  ```

  **Реализация C:** [bson-vector.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-215)

  Источник: [bson-vector.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-165) · [LMX adapter: document.lm2:20279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20279) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:20279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20279)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2ae7dfaef2a8eb28).

  <a id="reading-method-capi_2ae7dfaef2a8eb28"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_int8_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20300)

  **Форма вызова [`bson_vector_int8_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20300):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_int8_view_from_iter(input_view_out input_iter)
  ```

  **Реализация C:** [bson-vector.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-200)

  Источник: [bson-vector.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-162) · [LMX adapter: document.lm2:20292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20292) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:20292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20292)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fb33562af4103ed7).

  <a id="reading-method-capi_fb33562af4103ed7"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20342)

  **Форма вызова [`bson_vector_packed_bit_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20342):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_const_view_from_iter(input_view_out input_iter)
  ```

  **Реализация C:** [bson-vector.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-278)

  Источник: [bson-vector.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-177) · [LMX adapter: document.lm2:20334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20334) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:20334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20334)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8bb7360351cc38c8).

  <a id="reading-method-capi_8bb7360351cc38c8"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20355)

  **Форма вызова [`bson_vector_packed_bit_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20355):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_view_from_iter(input_view_out input_iter)
  ```

  **Реализация C:** [bson-vector.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-263)

  Источник: [bson-vector.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-174) · [LMX adapter: document.lm2:20347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20347) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: document.lm2:20347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20347)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3be2163b2ec7801d).

  <a id="reading-method-capi_3be2163b2ec7801d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_writer_begin`](../../docs/core_catalog/bindings/document.lm2#L20381)

  **Форма вызова [`bson_writer_begin`](../../docs/core_catalog/bindings/document.lm2#L20381):**

  ```lm2
  document.bson\mongo_c_driver\bson_writer_begin(input_writer input_bson)
  ```

  **Реализация C:** [bson-writer.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-160)

  Источник: [bson-writer.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=ru#line-49) · [LMX adapter: document.lm2:20374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20374) · [bson-writer.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-148)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f61df43bfd84a702).

  <a id="reading-method-capi_f61df43bfd84a702"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L21251)

  **Форма вызова [`bson_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L21251):**

  ```lm2
  document.bson\mongo_c_driver\bson_writer_destroy(input_writer)
  ```

  **Реализация C:** [bson-writer.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-101)

  Источник: [bson-writer.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=ru#line-45) · [LMX adapter: document.lm2:21247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21247) · [bson-writer.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-101)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_96b092e589d3e14a).

  <a id="reading-method-capi_96b092e589d3e14a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_writer_end`](../../docs/core_catalog/bindings/document.lm2#L21256)

  **Форма вызова [`bson_writer_end`](../../docs/core_catalog/bindings/document.lm2#L21256):**

  ```lm2
  document.bson\mongo_c_driver\bson_writer_end(input_writer)
  ```

  **Реализация C:** [bson-writer.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-231)

  Источник: [bson-writer.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=ru#line-51) · [LMX adapter: document.lm2:21247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21247)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d8530b64ad19b28d).

  <a id="reading-method-capi_d8530b64ad19b28d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_writer_get_length`](../../docs/core_catalog/bindings/document.lm2#L21243)

  **Форма вызова [`bson_writer_get_length`](../../docs/core_catalog/bindings/document.lm2#L21243):**

  ```lm2
  document.bson\mongo_c_driver\bson_writer_get_length(input_writer)
  ```

  **Реализация C:** [bson-writer.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-130)

  Источник: [bson-writer.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=ru#line-47) · [LMX adapter: document.lm2:21238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21238)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bfbc5722981dc64d).

  <a id="reading-method-capi_bfbc5722981dc64d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_writer_rollback`](../../docs/core_catalog/bindings/document.lm2#L21261)

  **Форма вызова [`bson_writer_rollback`](../../docs/core_catalog/bindings/document.lm2#L21261):**

  ```lm2
  document.bson\mongo_c_driver\bson_writer_rollback(input_writer)
  ```

  **Реализация C:** [bson-writer.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-262)

  Источник: [bson-writer.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=ru#line-53) · [LMX adapter: document.lm2:21247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21247)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9f966290e99f37de).

  <a id="reading-method-capi_9f966290e99f37de"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

<a id="purpose-validation"></a>
## Проверка и сравнение

Проверка BSON выявляет нарушения формата и может вернуть позицию ошибки. Сравнение документов и подсчёт ключей выполняют отдельные задачи и не заменяют валидацию.

| Аргументы | Назначение и использование |
| --- | --- |
| `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `flags`, `offset`, `error`, `other`, `required_major`, `required_minor`, `required_micro` | Флаги проверки BSON и место ошибки/байтового смещения. Other задаёт второй документ для сравнения, тройка required_* — минимальную проверяемую версию. |

- [`document.bson\bson_check_version`](../../docs/core_catalog/bindings/document.lm2#L18243)

  bson_check_version:

  **Форма вызова [`bson_check_version`](../../docs/core_catalog/bindings/document.lm2#L18243):**

  ```lm2
  document.bson\mongo_c_driver\bson_check_version(input_required_major input_required_minor input_required_micro)
  ```

  <a id="worked-capi_4af9a5c5b9c069a3"></a>
  **Пример на LMX · `bson_check_version`**

  Программа рассчитывает на libbson версии 1.20.0 или новее.

  ```lm2
  int:
      major := 1
      minor := 20
      patch := 0
  compatible :native_bool document.bson\mongo_c_driver\bson_check_version(major minor patch)
  ```

  Проверить версию можно один раз перед обработкой документов.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Истинно, если версия libmongoc больше или равна требуемой версии.

  </details>

  **Реализация C:** [bson-version-functions.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-72)

  Источник: [bson-version-functions.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-65) · [bson-version-functions.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.h&lang=ru#line-37) · [LMX adapter: document.lm2:18235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18235)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4af9a5c5b9c069a3).

  <a id="reading-method-capi_4af9a5c5b9c069a3"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_compare`](../../docs/core_catalog/bindings/document.lm2#L21559)

  **Форма вызова [`bson_compare`](../../docs/core_catalog/bindings/document.lm2#L21559):**

  ```lm2
  document.bson\mongo_c_driver\bson_compare(input_bson input_other)
  ```

  **Реализация C:** [bson.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2364)

  Источник: [bson.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-392) · [LMX adapter: document.lm2:21553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21553) · [bson.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-383) · [LMX adapter: document.lm2:21553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21553)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d9543cd59bfd5bb8).

  <a id="reading-method-capi_d9543cd59bfd5bb8"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_count_keys`](../../docs/core_catalog/bindings/document.lm2#L21596)

  **Форма вызова [`bson_count_keys`](../../docs/core_catalog/bindings/document.lm2#L21596):**

  ```lm2
  document.bson\mongo_c_driver\bson_count_keys(input_bson)
  ```

  **Реализация C:** [bson.c:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2329)

  Источник: [bson.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-363) · [LMX adapter: document.lm2:21591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21591) · [bson.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-358) · [LMX adapter: document.lm2:21591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21591)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_38a53c6d47b65faa).

  <a id="reading-method-capi_38a53c6d47b65faa"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_equal`](../../docs/core_catalog/bindings/document.lm2#L21569)

  **Форма вызова [`bson_equal`](../../docs/core_catalog/bindings/document.lm2#L21569):**

  ```lm2
  document.bson\mongo_c_driver\bson_equal(input_bson input_other)
  ```

  **Реализация C:** [bson.c:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2393)

  Источник: [bson.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-404) · [LMX adapter: document.lm2:21563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21563) · [bson.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-396) · [LMX adapter: document.lm2:21563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21563)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a5c0b524c7263fa1).

  <a id="reading-method-capi_a5c0b524c7263fa1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_validate`](../../docs/core_catalog/bindings/document.lm2#L20697)

  **Форма вызова [`bson_validate`](../../docs/core_catalog/bindings/document.lm2#L20697):**

  ```lm2
  document.bson\mongo_c_driver\bson_validate(input_bson input_flags input_offset)
  ```

  **Реализация C:** [bson.c:2485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2485)

  Источник: [bson.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-418) · [LMX adapter: document.lm2:20688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20688) · [bson.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-409) · [LMX adapter: document.lm2:20688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20688)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f7eba4bbe6a5ce0c).

  <a id="reading-method-capi_f7eba4bbe6a5ce0c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_validate_with_error`](../../docs/core_catalog/bindings/document.lm2#L20683)

  **Форма вызова [`bson_validate_with_error`](../../docs/core_catalog/bindings/document.lm2#L20683):**

  ```lm2
  document.bson\mongo_c_driver\bson_validate_with_error(input_bson input_flags input_error)
  ```

  **Реализация C:** [bson.c:2492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2492)

  Источник: [bson.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-432) · [LMX adapter: document.lm2:20674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20674) · [bson.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-423) · [LMX adapter: document.lm2:20674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20674)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a91a6e7c6643e407).

  <a id="reading-method-capi_a91a6e7c6643e407"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_validate_with_error_and_offset`](../../docs/core_catalog/bindings/document.lm2#L20713)

  **Форма вызова [`bson_validate_with_error_and_offset`](../../docs/core_catalog/bindings/document.lm2#L20713):**

  ```lm2
  document.bson\mongo_c_driver\bson_validate_with_error_and_offset(input_bson input_flags input_offset input_error)
  ```

  **Реализация C:** [bson.c:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2498)

  Источник: [bson.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-448) · [LMX adapter: document.lm2:20702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20702) · [bson.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-437) · [LMX adapter: document.lm2:20702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20702)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_893399d2ad94433b).

  <a id="reading-method-capi_893399d2ad94433b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

<a id="purpose-io"></a>
## Чтение и запись

Reader последовательно читает документы BSON из источника. Векторные представления отдельно читают и записывают элементы упакованных массивов; их доступный диапазон задаётся самим представлением.

| Аргументы | Назначение и использование |
| --- | --- |
| `reader` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `view`, `element_count`, `vector_offset_elements`, `values_out`, `values` | Представление плотного вектора и массив элементов. element_count и vector_offset_elements измеряются в элементах; view_out получает созданное представление. |
| `byte_count`, `vector_offset_bytes`, `packed_values_out`, `packed_values` | Двоичное или упакованное представление вектора. Длины и смещения с bytes/byte измеряются в байтах, отдельно от количества логических элементов. |
| `reader`, `reached_eof` | Reader хранит позицию чтения последовательности BSON; reached_eof получает признак достижения конца источника. |

- [`document.bson\bson_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L21167)

  **Форма вызова [`bson_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L21167):**

  ```lm2
  document.bson\mongo_c_driver\bson_reader_destroy(input_reader)
  ```

  **Реализация C:** [bson-reader.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-631)

  Источник: [bson-reader.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-99) · [LMX adapter: document.lm2:21163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21163)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_530fa5aaf2af062d).

  <a id="reading-method-capi_530fa5aaf2af062d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_reader_read`](../../docs/core_catalog/bindings/document.lm2#L19495)

  **Форма вызова [`bson_reader_read`](../../docs/core_catalog/bindings/document.lm2#L19495):**

  ```lm2
  document.bson\mongo_c_driver\bson_reader_read(input_reader input_reached_eof)
  ```

  **Реализация C:** [bson-reader.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-691)

  Источник: [bson-reader.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-105) · [LMX adapter: document.lm2:19488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19488)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a93f3f0b240c1035).

  <a id="reading-method-capi_a93f3f0b240c1035"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_reader_reset`](../../docs/core_catalog/bindings/document.lm2#L21173)

  --------------------------------------------------------------------------

  **Форма вызова [`bson_reader_reset`](../../docs/core_catalog/bindings/document.lm2#L21173):**

  ```lm2
  document.bson\mongo_c_driver\bson_reader_reset(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  bson_reader_reset --

  Восстанавливает начальное состояние reader. Допустимо только для readers,
  созданных через bson_reader_new_from_data.

  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [bson-reader.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-807)

  Источник: [bson-reader.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-795) · [bson-reader.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-109) · [LMX adapter: document.lm2:21163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21163)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cd991c412aca93ef).

  <a id="reading-method-capi_cd991c412aca93ef"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_reader_tell`](../../docs/core_catalog/bindings/document.lm2#L21159)

  **Форма вызова [`bson_reader_tell`](../../docs/core_catalog/bindings/document.lm2#L21159):**

  ```lm2
  document.bson\mongo_c_driver\bson_reader_tell(input_reader)
  ```

  **Реализация C:** [bson-reader.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-730)

  Источник: [bson-reader.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-107) · [LMX adapter: document.lm2:21154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21154)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ff0e9829707e4d03).

  <a id="reading-method-capi_ff0e9829707e4d03"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_float32_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L18283)

  **Форма вызова [`bson_vector_float32_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L18283):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_float32_const_view_read(input_view input_values_out input_element_count input_vector_offset_elements)
  ```

  **Реализация в заголовке:** [bson-vector.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-427) · [LMX adapter: document.lm2:18273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18273)

  Источник: [bson-vector.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-427) · [LMX adapter: document.lm2:18273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18273)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_49738668c52ab27a).

  <a id="reading-method-capi_49738668c52ab27a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_float32_view_read`](../../docs/core_catalog/bindings/document.lm2#L18313)

  **Форма вызова [`bson_vector_float32_view_read`](../../docs/core_catalog/bindings/document.lm2#L18313):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_float32_view_read(input_view input_values_out input_element_count input_vector_offset_elements)
  ```

  **Реализация в заголовке:** [bson-vector.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-454) · [LMX adapter: document.lm2:18303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18303)

  Источник: [bson-vector.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-454) · [LMX adapter: document.lm2:18303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18303)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_071a738bf19846f4).

  <a id="reading-method-capi_071a738bf19846f4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_float32_view_write`](../../docs/core_catalog/bindings/document.lm2#L18298)

  **Форма вызова [`bson_vector_float32_view_write`](../../docs/core_catalog/bindings/document.lm2#L18298):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_float32_view_write(input_view input_values input_element_count input_vector_offset_elements)
  ```

  **Реализация в заголовке:** [bson-vector.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-464) · [LMX adapter: document.lm2:18288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18288)

  Источник: [bson-vector.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-464) · [LMX adapter: document.lm2:18288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18288)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e5b2c30042a57bf6).

  <a id="reading-method-capi_e5b2c30042a57bf6"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_int8_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L18328)

  **Форма вызова [`bson_vector_int8_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L18328):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_int8_const_view_read(input_view input_values_out input_element_count input_vector_offset_elements)
  ```

  **Реализация в заголовке:** [bson-vector.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-380) · [LMX adapter: document.lm2:18318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18318)

  Источник: [bson-vector.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-380) · [LMX adapter: document.lm2:18318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18318)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8b7f90294351613e).

  <a id="reading-method-capi_8b7f90294351613e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_int8_view_read`](../../docs/core_catalog/bindings/document.lm2#L18359)

  **Форма вызова [`bson_vector_int8_view_read`](../../docs/core_catalog/bindings/document.lm2#L18359):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_int8_view_read(input_view input_values_out input_element_count input_vector_offset_elements)
  ```

  <a id="worked-capi_90d39ee2f8f07c6e"></a>
  **Пример на LMX · `bson_vector_int8_view_read`**

  Сохраним ответ `bson_vector_int8_view_read` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document.bson\mongo_c_driver\bson_vector_int8_view_read(view values_out element_count vector_offset_elements)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [bson-vector.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-397) · [LMX adapter: document.lm2:18348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18348)

  Источник: [bson-vector.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-397) · [LMX adapter: document.lm2:18348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18348)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_90d39ee2f8f07c6e).

  <a id="reading-method-capi_90d39ee2f8f07c6e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_int8_view_write`](../../docs/core_catalog/bindings/document.lm2#L18343)

  **Форма вызова [`bson_vector_int8_view_write`](../../docs/core_catalog/bindings/document.lm2#L18343):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_int8_view_write(input_view input_values input_element_count input_vector_offset_elements)
  ```

  **Реализация в заголовке:** [bson-vector.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-407) · [LMX adapter: document.lm2:18333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18333)

  Источник: [bson-vector.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-407) · [LMX adapter: document.lm2:18333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18333)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ff764d4190bd224a).

  <a id="reading-method-capi_ff764d4190bd224a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_const_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L18389)

  **Форма вызова [`bson_vector_packed_bit_const_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L18389):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_const_view_read_packed(input_view input_packed_values_out input_byte_count input_vector_offset_bytes)
  ```

  **Реализация в заголовке:** [bson-vector.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-491) · [LMX adapter: document.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18379)

  Источник: [bson-vector.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-491) · [LMX adapter: document.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18379)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d9dbf36bd8f5f825).

  <a id="reading-method-capi_d9dbf36bd8f5f825"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L18449)

  **Форма вызова [`bson_vector_packed_bit_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L18449):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_view_read_packed(input_view input_packed_values_out input_byte_count input_vector_offset_bytes)
  ```

  **Реализация в заголовке:** [bson-vector.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-508) · [LMX adapter: document.lm2:18439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18439)

  Источник: [bson-vector.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-508) · [LMX adapter: document.lm2:18439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18439)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0a72c7dc0e57ee90).

  <a id="reading-method-capi_0a72c7dc0e57ee90"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_view_write_packed`](../../docs/core_catalog/bindings/document.lm2#L18434)

  **Форма вызова [`bson_vector_packed_bit_view_write_packed`](../../docs/core_catalog/bindings/document.lm2#L18434):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_view_write_packed(input_view input_packed_values input_byte_count input_vector_offset_bytes)
  ```

  **Реализация в заголовке:** [bson-vector.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-518) · [LMX adapter: document.lm2:18424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18424)

  Источник: [bson-vector.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-518) · [LMX adapter: document.lm2:18424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18424)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f8cd8f6b4ab95c83).

  <a id="reading-method-capi_f8cd8f6b4ab95c83"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

<a id="purpose-resources"></a>
## Память и контексты

Создание, копирование и уничтожение определяют владение документом и его памятью. Представление над внешним буфером сохраняет зависимость от этого буфера; выделенные строки и документы освобождаются своими функциями.

### Документы и контексты

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `context`, `ctx` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `mem`, `num_bytes`, `src`, `dst`, `length`, `total_size`, `steal` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |

- [`document.bson\bson_bcon_magic`](../../docs/core_catalog/bindings/document.lm2#L20937)

  **Форма вызова [`bson_bcon_magic`](../../docs/core_catalog/bindings/document.lm2#L20937):**

  ```lm2
  document.bson\mongo_c_driver\bson_bcon_magic()
  ```

  **Реализация C:** [bson-bcon.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-186)

  Источник: [bson-bcon.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-241) · [LMX adapter: document.lm2:20932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20932)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2da404cb00ffaa6d).

  <a id="reading-method-capi_2da404cb00ffaa6d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_bcone_magic`](../../docs/core_catalog/bindings/document.lm2#L20942)

  **Форма вызова [`bson_bcone_magic`](../../docs/core_catalog/bindings/document.lm2#L20942):**

  ```lm2
  document.bson\mongo_c_driver\bson_bcone_magic()
  ```

  **Реализация C:** [bson-bcon.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-193)

  Источник: [bson-bcon.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-243) · [LMX adapter: document.lm2:20932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20932)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_42961195e2900d40).

  <a id="reading-method-capi_42961195e2900d40"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_context_destroy`](../../docs/core_catalog/bindings/document.lm2#L21089)

  **Форма вызова [`bson_context_destroy`](../../docs/core_catalog/bindings/document.lm2#L21089):**

  ```lm2
  document.bson\mongo_c_driver\bson_context_destroy(input_context)
  ```

  **Реализация C:** [bson-context.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.c&lang=ru#line-324)

  Источник: [bson-context.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.h&lang=ru#line-50) · [LMX adapter: document.lm2:21085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21085) · [bson-context.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.c&lang=ru#line-324)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_28f9bee9cd4b332f).

  <a id="reading-method-capi_28f9bee9cd4b332f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_destroy`](../../docs/core_catalog/bindings/document.lm2#L21211)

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

  **Форма вызова [`bson_destroy`](../../docs/core_catalog/bindings/document.lm2#L21211):**

  ```lm2
  document.bson\mongo_c_driver\bson_destroy(input_bson)
  ```

  **Реализация C:** [bson.c:2173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2173)

  Источник: [bson.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-312) · [LMX adapter: document.lm2:21207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21207) · [hello_bson.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fhello_bson.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a6e2a3766da26d22).

  <a id="reading-method-capi_a6e2a3766da26d22"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_destroy_with_steal`](../../docs/core_catalog/bindings/document.lm2#L20163)

  **Форма вызова [`bson_destroy_with_steal`](../../docs/core_catalog/bindings/document.lm2#L20163):**

  ```lm2
  document.bson\mongo_c_driver\bson_destroy_with_steal(input_bson input_steal input_length)
  ```

  **Реализация C:** [bson.c:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2281)

  Источник: [bson.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-341) · [LMX adapter: document.lm2:20154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20154) · [bson.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-323) · [LMX adapter: document.lm2:20154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20154)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_19f51a373b833db6).

  <a id="reading-method-capi_19f51a373b833db6"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_realloc`](../../docs/core_catalog/bindings/document.lm2#L18727)

  **Форма вызова [`bson_realloc`](../../docs/core_catalog/bindings/document.lm2#L18727):**

  ```lm2
  document.bson\mongo_c_driver\bson_realloc(input_mem input_num_bytes)
  ```

  **Реализация C:** [memory.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-331)

  Источник: [memory.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-55) · [LMX adapter: document.lm2:18720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18720) · [memory.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-317)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dca9b99ba2bc004e).

  <a id="reading-method-capi_dca9b99ba2bc004e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_realloc_ctx`](../../docs/core_catalog/bindings/document.lm2#L18751)

  **Форма вызова [`bson_realloc_ctx`](../../docs/core_catalog/bindings/document.lm2#L18751):**

  ```lm2
  document.bson\mongo_c_driver\bson_realloc_ctx(input_mem input_num_bytes input_ctx)
  ```

  **Реализация C:** [memory.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-380)

  Источник: [memory.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-57) · [LMX adapter: document.lm2:18742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18742) · [memory.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-366)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_546760db6d4ab1b2).

  <a id="reading-method-capi_546760db6d4ab1b2"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_reserve_buffer`](../../docs/core_catalog/bindings/document.lm2#L20204)

  **Форма вызова [`bson_reserve_buffer`](../../docs/core_catalog/bindings/document.lm2#L20204):**

  ```lm2
  document.bson\mongo_c_driver\bson_reserve_buffer(input_bson input_total_size)
  ```

  **Реализация C:** [bson.c:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2195)

  Источник: [bson.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-315) · [LMX adapter: document.lm2:20196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20196) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:20196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20196)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bfdef6ba1038f29e).

  <a id="reading-method-capi_bfdef6ba1038f29e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_steal`](../../docs/core_catalog/bindings/document.lm2#L21223)

  **Форма вызова [`bson_steal`](../../docs/core_catalog/bindings/document.lm2#L21223):**

  ```lm2
  document.bson\mongo_c_driver\bson_steal(input_dst input_src)
  ```

  <a id="worked-capi_f89c3aedbc0fa77f"></a>
  **Пример на LMX · `bson_steal`**

  Сохраним ответ `bson_steal` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document.bson\mongo_c_driver\bson_steal(dst src)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bson.c:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2238)

  Источник: [bson.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-318) · [LMX adapter: document.lm2:21215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21215) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: document.lm2:21215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21215)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f89c3aedbc0fa77f).

  <a id="reading-method-capi_f89c3aedbc0fa77f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

### Представления векторных данных

| Аргументы | Назначение и использование |
| --- | --- |
| `view`, `element_count`, `vector_offset_elements`, `unpacked_values_out`, `unpacked_values` | Представление плотного вектора и массив элементов. element_count и vector_offset_elements измеряются в элементах; view_out получает созданное представление. |
| `byte_1` | Двоичное или упакованное представление вектора. Длины и смещения с bytes/byte измеряются в байтах, отдельно от количества логических элементов. |

- [`document.bson\bson_vector_float32_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L21641)

  **Форма вызова [`bson_vector_float32_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L21641):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_float32_binary_data_length(input_element_count)
  ```

  **Реализация в заголовке:** [bson-vector.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-290) · [LMX adapter: document.lm2:21636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21636)

  Источник: [bson-vector.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-290) · [LMX adapter: document.lm2:21636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21636)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8fa4cb0003d844c8).

  <a id="reading-method-capi_8fa4cb0003d844c8"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_float32_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18054)

  **Форма вызова [`bson_vector_float32_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18054):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_float32_const_view_length(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-322) · [LMX adapter: document.lm2:18049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18049)

  Источник: [bson-vector.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-322) · [LMX adapter: document.lm2:18049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18049)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_aae533d3138c9d7a).

  <a id="reading-method-capi_aae533d3138c9d7a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_float32_view_length`](../../docs/core_catalog/bindings/document.lm2#L18073)

  **Форма вызова [`bson_vector_float32_view_length`](../../docs/core_catalog/bindings/document.lm2#L18073):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_float32_view_length(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-328) · [LMX adapter: document.lm2:18068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18068)

  Источник: [bson-vector.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-328) · [LMX adapter: document.lm2:18068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18068)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a694413a97304186).

  <a id="reading-method-capi_a694413a97304186"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_int8_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L21646)

  **Форма вызова [`bson_vector_int8_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L21646):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_int8_binary_data_length(input_element_count)
  ```

  **Реализация в заголовке:** [bson-vector.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-283) · [LMX adapter: document.lm2:21636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21636)

  Источник: [bson-vector.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-283) · [LMX adapter: document.lm2:21636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21636)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f6dd3041ca17404f).

  <a id="reading-method-capi_f6dd3041ca17404f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_int8_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18092)

  **Форма вызова [`bson_vector_int8_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18092):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_int8_const_view_length(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-310) · [LMX adapter: document.lm2:18087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18087)

  Источник: [bson-vector.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-310) · [LMX adapter: document.lm2:18087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18087)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1a476afbe0805e3b).

  <a id="reading-method-capi_1a476afbe0805e3b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_int8_const_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L18083)

  **Форма вызова [`bson_vector_int8_const_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L18083):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_int8_const_view_pointer(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-266) · [LMX adapter: document.lm2:18078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18078)

  Источник: [bson-vector.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-266) · [LMX adapter: document.lm2:18078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18078)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_819ecd7973b6411b).

  <a id="reading-method-capi_819ecd7973b6411b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_int8_view_length`](../../docs/core_catalog/bindings/document.lm2#L18120)

  **Форма вызова [`bson_vector_int8_view_length`](../../docs/core_catalog/bindings/document.lm2#L18120):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_int8_view_length(input_view)
  ```

  <a id="worked-capi_bb82b5c5ae26e2db"></a>
  **Пример на LMX · `bson_vector_int8_view_length`**

  Сравним результат `bson_vector_int8_view_length` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t document.bson\mongo_c_driver\bson_vector_int8_view_length(view)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [bson-vector.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-316) · [LMX adapter: document.lm2:18115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18115)

  Источник: [bson-vector.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-316) · [LMX adapter: document.lm2:18115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18115)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bb82b5c5ae26e2db).

  <a id="reading-method-capi_bb82b5c5ae26e2db"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_int8_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L18111)

  **Форма вызова [`bson_vector_int8_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L18111):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_int8_view_pointer(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-274) · [LMX adapter: document.lm2:18106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18106)

  Источник: [bson-vector.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-274) · [LMX adapter: document.lm2:18106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18106)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_000b0b5b3488b1ba).

  <a id="reading-method-capi_000b0b5b3488b1ba"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L21651)

  **Форма вызова [`bson_vector_packed_bit_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L21651):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_binary_data_length(input_element_count)
  ```

  **Реализация в заголовке:** [bson-vector.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-299) · [LMX adapter: document.lm2:21636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21636)

  Источник: [bson-vector.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-299) · [LMX adapter: document.lm2:21636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21636)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_89f4665c901cb77c).

  <a id="reading-method-capi_89f4665c901cb77c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18130)

  **Форма вызова [`bson_vector_packed_bit_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18130):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_const_view_length(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-367) · [LMX adapter: document.lm2:18125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18125)

  Источник: [bson-vector.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-367) · [LMX adapter: document.lm2:18125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18125)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_52926d65db195ae6).

  <a id="reading-method-capi_52926d65db195ae6"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_const_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L18135)

  **Форма вызова [`bson_vector_packed_bit_const_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L18135):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_const_view_length_bytes(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-334) · [LMX adapter: document.lm2:18125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18125)

  Источник: [bson-vector.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-334) · [LMX adapter: document.lm2:18125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18125)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_71432da79d9af501).

  <a id="reading-method-capi_71432da79d9af501"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_const_view_padding`](../../docs/core_catalog/bindings/document.lm2#L18140)

  **Форма вызова [`bson_vector_packed_bit_const_view_padding`](../../docs/core_catalog/bindings/document.lm2#L18140):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_const_view_padding(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-353) · [LMX adapter: document.lm2:18125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18125)

  Источник: [bson-vector.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-353) · [LMX adapter: document.lm2:18125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18125)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_de3eb2f9cc7a610d).

  <a id="reading-method-capi_de3eb2f9cc7a610d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_const_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L18374)

  **Форма вызова [`bson_vector_packed_bit_const_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L18374):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_const_view_unpack_bool(input_view input_unpacked_values_out input_element_count input_vector_offset_elements)
  ```

  **Реализация в заголовке:** [bson-vector.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-545) · [LMX adapter: document.lm2:18364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18364)

  Источник: [bson-vector.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-545) · [LMX adapter: document.lm2:18364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18364)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_da9453cd8327d741).

  <a id="reading-method-capi_da9453cd8327d741"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_view_length`](../../docs/core_catalog/bindings/document.lm2#L18159)

  **Форма вызова [`bson_vector_packed_bit_view_length`](../../docs/core_catalog/bindings/document.lm2#L18159):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_view_length(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-373) · [LMX adapter: document.lm2:18154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18154)

  Источник: [bson-vector.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-373) · [LMX adapter: document.lm2:18154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18154)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_584ea7a0fe10932f).

  <a id="reading-method-capi_584ea7a0fe10932f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L18164)

  **Форма вызова [`bson_vector_packed_bit_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L18164):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_view_length_bytes(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-340) · [LMX adapter: document.lm2:18154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18154)

  Источник: [bson-vector.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-340) · [LMX adapter: document.lm2:18154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18154)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_78451cac02c23346).

  <a id="reading-method-capi_78451cac02c23346"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_view_pack_bool`](../../docs/core_catalog/bindings/document.lm2#L18419)

  **Форма вызова [`bson_vector_packed_bit_view_pack_bool`](../../docs/core_catalog/bindings/document.lm2#L18419):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_view_pack_bool(input_view input_unpacked_values input_element_count input_vector_offset_elements)
  ```

  **Реализация в заголовке:** [bson-vector.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-577) · [LMX adapter: document.lm2:18409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18409)

  Источник: [bson-vector.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-577) · [LMX adapter: document.lm2:18409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18409)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_12cc31872596b9ec).

  <a id="reading-method-capi_12cc31872596b9ec"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_view_padding`](../../docs/core_catalog/bindings/document.lm2#L18169)

  **Форма вызова [`bson_vector_packed_bit_view_padding`](../../docs/core_catalog/bindings/document.lm2#L18169):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_view_padding(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-361) · [LMX adapter: document.lm2:18154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18154)

  Источник: [bson-vector.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-361) · [LMX adapter: document.lm2:18154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18154)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2ac84c13b13b1fda).

  <a id="reading-method-capi_2ac84c13b13b1fda"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_packed_bit_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L18404)

  **Форма вызова [`bson_vector_packed_bit_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L18404):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_packed_bit_view_unpack_bool(input_view input_unpacked_values_out input_element_count input_vector_offset_elements)
  ```

  **Реализация в заголовке:** [bson-vector.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-567) · [LMX adapter: document.lm2:18394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18394)

  Источник: [bson-vector.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-567) · [LMX adapter: document.lm2:18394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18394)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5d00866c7dec6006).

  <a id="reading-method-capi_5d00866c7dec6006"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vector_padding_from_header_byte_1`](../../docs/core_catalog/bindings/document.lm2#L21723)

  Деталь реализации, не являющаяся частью документированного API.

  **Форма вызова [`bson_vector_padding_from_header_byte_1`](../../docs/core_catalog/bindings/document.lm2#L21723):**

  ```lm2
  document.bson\mongo_c_driver\bson_vector_padding_from_header_byte_1(input_byte_1)
  ```

  **Реализация в заголовке:** [bson-vector.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-347) · [LMX adapter: document.lm2:21717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21717)

  Источник: [bson-vector.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-345) · [LMX adapter: document.lm2:21717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21717) · [bson-vector.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-347) · [LMX adapter: document.lm2:21717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21717)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_03854bb73eabd964).

  <a id="reading-method-capi_03854bb73eabd964"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

### Память и строки

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `size`, `num_bytes`, `mem`, `src`, `dst`, `buf` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |
| `format`, `alignment`, `num_elems`, `elem_size`, `varargs`, `args`, `ap`, `strv` | Выравнивание/число/размер элементов для памяти, формат и значения для строки либо основание разбора числа. Endptr указывает на первый непрочитанный символ. |

- [`document.bson\bson_aligned_alloc`](../../docs/core_catalog/bindings/document.lm2#L21626)

  **Форма вызова [`bson_aligned_alloc`](../../docs/core_catalog/bindings/document.lm2#L21626):**

  ```lm2
  document.bson\mongo_c_driver\bson_aligned_alloc(input_alignment input_num_bytes)
  ```

  **Реализация C:** [memory.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-181)

  Источник: [memory.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-47) · [LMX adapter: document.lm2:21620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21620) · [memory.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-167)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0dc0ec9621f3915e).

  <a id="reading-method-capi_0dc0ec9621f3915e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_aligned_alloc0`](../../docs/core_catalog/bindings/document.lm2#L21632)

  **Форма вызова [`bson_aligned_alloc0`](../../docs/core_catalog/bindings/document.lm2#L21632):**

  ```lm2
  document.bson\mongo_c_driver\bson_aligned_alloc0(input_alignment input_num_bytes)
  ```

  **Реализация C:** [memory.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-219)

  Источник: [memory.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-49) · [LMX adapter: document.lm2:21620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21620) · [memory.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8523a42aa2053927).

  <a id="reading-method-capi_8523a42aa2053927"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_alloc`](../../docs/core_catalog/bindings/document.lm2#L21675)

  **Форма вызова [`bson_array_alloc`](../../docs/core_catalog/bindings/document.lm2#L21675):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_alloc(input_num_elems input_elem_size)
  ```

  **Реализация C:** [memory.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-257)

  Источник: [memory.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-51) · [LMX adapter: document.lm2:21669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21669) · [memory.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-247)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e6cf5a9def3d52b8).

  <a id="reading-method-capi_e6cf5a9def3d52b8"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_array_alloc0`](../../docs/core_catalog/bindings/document.lm2#L21681)

  **Форма вызова [`bson_array_alloc0`](../../docs/core_catalog/bindings/document.lm2#L21681):**

  ```lm2
  document.bson\mongo_c_driver\bson_array_alloc0(input_num_elems input_elem_size)
  ```

  **Реализация C:** [memory.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-292)

  Источник: [memory.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-53) · [LMX adapter: document.lm2:21669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21669) · [memory.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-279)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_de5be01d1056143a).

  <a id="reading-method-capi_de5be01d1056143a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_ascii_strtoll`](../../docs/core_catalog/bindings/document.lm2#L18531)

  --------------------------------------------------------------------------

  **Результат:** Результат конвертации.

  Побочные эффекты:
  errno будет установлен в случае ошибки.

  --------------------------------------------------------------------------

  **Форма вызова [`bson_ascii_strtoll`](../../docs/core_catalog/bindings/document.lm2#L18531):**

  ```lm2
  document.bson\mongo_c_driver\bson_ascii_strtoll(input_str input_endptr input_base)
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

  Источник: [bson-string.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-400) · [bson-string.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-60) · [LMX adapter: document.lm2:18519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18519)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ed2b18609a08565d).

  <a id="reading-method-capi_ed2b18609a08565d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_error_clear`](../../docs/core_catalog/bindings/document.lm2#L21100)

  Сбросьте содержимое bson_error_t, чтобы указать отсутствие ошибок.

  **Форма вызова [`bson_error_clear`](../../docs/core_catalog/bindings/document.lm2#L21100):**

  ```lm2
  document.bson\mongo_c_driver\bson_error_clear(input_error)
  ```

  **Реализация в заголовке:** [error.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-60) · [LMX adapter: document.lm2:21094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21094)

  Источник: [error.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-50) · [LMX adapter: document.lm2:21094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21094) · [error.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-60) · [LMX adapter: document.lm2:21094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21094)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1bee20b5b919b4c5).

  <a id="reading-method-capi_1bee20b5b919b4c5"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_free`](../../docs/core_catalog/bindings/document.lm2#L21024)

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

  **Форма вызова [`bson_free`](../../docs/core_catalog/bindings/document.lm2#L21024):**

  ```lm2
  document.bson\mongo_c_driver\bson_free(input_mem)
  ```

  **Реализация C:** [memory.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-413)

  Источник: [memory.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-59) · [LMX adapter: document.lm2:21020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21020) · [hello_bson.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fhello_bson.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ce721265f77302ba).

  <a id="reading-method-capi_ce721265f77302ba"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_gettimeofday`](../../docs/core_catalog/bindings/document.lm2#L21615)

  **Форма вызова [`bson_gettimeofday`](../../docs/core_catalog/bindings/document.lm2#L21615):**

  ```lm2
  document.bson\mongo_c_driver\bson_gettimeofday(input_tv)
  ```

  **Реализация C:** [bson-clock.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-clock.c&lang=ru#line-49)

  Источник: [bson-clock.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-clock.h&lang=ru#line-35) · [LMX adapter: document.lm2:21610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21610)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_01dd1d52d8504049).

  <a id="reading-method-capi_01dd1d52d8504049"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_isspace`](../../docs/core_catalog/bindings/document.lm2#L18231)

  **Форма вызова [`bson_isspace`](../../docs/core_catalog/bindings/document.lm2#L18231):**

  ```lm2
  document.bson\mongo_c_driver\bson_isspace(input_c)
  ```

  <a id="worked-capi_066c3c725df59ae6"></a>
  **Пример на LMX · `bson_isspace`**

  Сохраним ответ `bson_isspace` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document.bson\mongo_c_driver\bson_isspace(c)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bson-string.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-552)

  Источник: [bson-string.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-66) · [LMX adapter: document.lm2:18226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18226)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_066c3c725df59ae6).

  <a id="reading-method-capi_066c3c725df59ae6"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_malloc`](../../docs/core_catalog/bindings/document.lm2#L21660)

  **Форма вызова [`bson_malloc`](../../docs/core_catalog/bindings/document.lm2#L21660):**

  ```lm2
  document.bson\mongo_c_driver\bson_malloc(input_num_bytes)
  ```

  **Реализация C:** [memory.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-101)

  Источник: [memory.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-43) · [LMX adapter: document.lm2:21655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21655) · [memory.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-88)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_321d694deec0d88f).

  <a id="reading-method-capi_321d694deec0d88f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_malloc0`](../../docs/core_catalog/bindings/document.lm2#L21665)

  **Форма вызова [`bson_malloc0`](../../docs/core_catalog/bindings/document.lm2#L21665):**

  ```lm2
  document.bson\mongo_c_driver\bson_malloc0(input_num_bytes)
  ```

  **Реализация C:** [memory.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-139)

  Источник: [memory.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-45) · [LMX adapter: document.lm2:21655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21655) · [memory.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-126)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fc2459ffeddf997d).

  <a id="reading-method-capi_fc2459ffeddf997d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_mem_restore_vtable`](../../docs/core_catalog/bindings/document.lm2#L21015)

  **Форма вызова [`bson_mem_restore_vtable`](../../docs/core_catalog/bindings/document.lm2#L21015):**

  ```lm2
  document.bson\mongo_c_driver\bson_mem_restore_vtable()
  ```

  **Реализация C:** [memory.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-502)

  Источник: [memory.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-41) · [LMX adapter: document.lm2:21011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21011)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e1e33f9faac13c42).

  <a id="reading-method-capi_e1e33f9faac13c42"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_snprintf`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_778040cac0392684)

  **Форма вызова `bson_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson-string.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-382)

  Источник: [bson-string.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-51) · [Описание LMX: databases_mongo_c_driver.lmx:1312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1312)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_778040cac0392684).

  <a id="reading-method-capi_778040cac0392684"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_strcasecmp`](../../docs/core_catalog/bindings/document.lm2#L18194)

  **Форма вызова [`bson_strcasecmp`](../../docs/core_catalog/bindings/document.lm2#L18194):**

  ```lm2
  document.bson\mongo_c_driver\bson_strcasecmp(input_s1 input_s2)
  ```

  **Реализация C:** [bson-string.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-541)

  Источник: [bson-string.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-63) · [LMX adapter: document.lm2:18188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18188)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8cfc1764244052f0).

  <a id="reading-method-capi_8cfc1764244052f0"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_strdup`](../../docs/core_catalog/bindings/document.lm2#L18203)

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

  **Форма вызова [`bson_strdup`](../../docs/core_catalog/bindings/document.lm2#L18203):**

  ```lm2
  document.bson\mongo_c_driver\bson_strdup(input_str)
  ```

  **Реализация C:** [bson-string.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-55)

  Источник: [bson-string.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-33) · [LMX adapter: document.lm2:18198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18198) · [mongoc-ping.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fmongoc-ping.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b8d3f61ecb807f09).

  <a id="reading-method-capi_b8d3f61ecb807f09"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_strdup_printf`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5d22b1f93b2295e8)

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

  <a id="reading-method-capi_5d22b1f93b2295e8"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_strdupv_printf`](../../docs/core_catalog/bindings/document.lm2#L18591)

  **Форма вызова [`bson_strdupv_printf`](../../docs/core_catalog/bindings/document.lm2#L18591):**

  ```lm2
  document.bson\mongo_c_driver\bson_strdupv_printf(input_format input_args)
  ```

  **Реализация C:** [bson-string.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-94)

  Источник: [bson-string.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-39) · [LMX adapter: document.lm2:18584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18584)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a398e58eaba01f15).

  <a id="reading-method-capi_a398e58eaba01f15"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_strerror_r`](../../docs/core_catalog/bindings/document.lm2#L18666)

  **Форма вызова [`bson_strerror_r`](../../docs/core_catalog/bindings/document.lm2#L18666):**

  ```lm2
  document.bson\mongo_c_driver\bson_strerror_r(input_err_code input_buf input_buflen)
  ```

  **Реализация C:** [error.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.c&lang=ru#line-108)

  Источник: [error.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-48) · [LMX adapter: document.lm2:18657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18657)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1a72513c40a92232).

  <a id="reading-method-capi_1a72513c40a92232"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_strfreev`](../../docs/core_catalog/bindings/document.lm2#L21605)

  **Форма вызова [`bson_strfreev`](../../docs/core_catalog/bindings/document.lm2#L21605):**

  ```lm2
  document.bson\mongo_c_driver\bson_strfreev(input_strv)
  ```

  **Реализация C:** [bson-string.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-209)

  Источник: [bson-string.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-54) · [LMX adapter: document.lm2:21601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21601)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e0b229260942ada1).

  <a id="reading-method-capi_e0b229260942ada1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_strncpy`](../../docs/core_catalog/bindings/document.lm2#L20394)

  **Форма вызова [`bson_strncpy`](../../docs/core_catalog/bindings/document.lm2#L20394):**

  ```lm2
  document.bson\mongo_c_driver\bson_strncpy(input_dst input_src input_size)
  ```

  **Реализация C:** [bson-string.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-277)

  Источник: [bson-string.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-45) · [LMX adapter: document.lm2:20386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20386)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bf099c62810f0df3).

  <a id="reading-method-capi_bf099c62810f0df3"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_strndup`](../../docs/core_catalog/bindings/document.lm2#L18565)

  **Форма вызова [`bson_strndup`](../../docs/core_catalog/bindings/document.lm2#L18565):**

  ```lm2
  document.bson\mongo_c_driver\bson_strndup(input_str input_n_bytes)
  ```

  **Реализация C:** [bson-string.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-177)

  Источник: [bson-string.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-42) · [LMX adapter: document.lm2:18558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18558)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4e72824d94d09843).

  <a id="reading-method-capi_4e72824d94d09843"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_strnlen`](../../docs/core_catalog/bindings/document.lm2#L18543)

  **Форма вызова [`bson_strnlen`](../../docs/core_catalog/bindings/document.lm2#L18543):**

  ```lm2
  document.bson\mongo_c_driver\bson_strnlen(input_s input_maxlen)
  ```

  **Реализация C:** [bson-string.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-238)

  Источник: [bson-string.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-57) · [LMX adapter: document.lm2:18536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18536)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6b4bafea9a23068a).

  <a id="reading-method-capi_6b4bafea9a23068a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_uint32_to_string`](../../docs/core_catalog/bindings/document.lm2#L20928)

  **Форма вызова [`bson_uint32_to_string`](../../docs/core_catalog/bindings/document.lm2#L20928):**

  ```lm2
  document.bson\mongo_c_driver\bson_uint32_to_string(input_value input_strptr input_str input_size)
  ```

  **Реализация C:** [bson-keys.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-keys.c&lang=ru#line-128)

  Источник: [bson-keys.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-keys.h&lang=ru#line-32) · [LMX adapter: document.lm2:20917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20917) · [bson-keys.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-keys.c&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2ca1bf6dc6048906).

  <a id="reading-method-capi_2ca1bf6dc6048906"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_vsnprintf`](../../docs/core_catalog/bindings/document.lm2#L20410)

  **Форма вызова [`bson_vsnprintf`](../../docs/core_catalog/bindings/document.lm2#L20410):**

  ```lm2
  document.bson\mongo_c_driver\bson_vsnprintf(input_str input_size input_format input_ap)
  ```

  **Реализация C:** [bson-string.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-321)

  Источник: [bson-string.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-48) · [LMX adapter: document.lm2:20399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20399)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a8b9a1ea0a24e75a).

  <a id="reading-method-capi_a8b9a1ea0a24e75a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.bson\bson_zero_free`](../../docs/core_catalog/bindings/document.lm2#L18737)

  **Форма вызова [`bson_zero_free`](../../docs/core_catalog/bindings/document.lm2#L18737):**

  ```lm2
  document.bson\mongo_c_driver\bson_zero_free(input_mem input_size)
  ```

  **Реализация C:** [memory.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-442)

  Источник: [memory.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-61) · [LMX adapter: document.lm2:18731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18731) · [memory.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-429)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2ca7242b6effe33b).

  <a id="reading-method-capi_2ca7242b6effe33b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
