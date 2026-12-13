# Данные JSON

Данные JSON — библиотеки cJSON, Jansson, jsmn и netCDF.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\json`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Jansson | [Справка](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L65439) | Разбор, построение и сериализация JSON со счётчиком ссылок. |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L66737) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| cJSON | [Справка](../../docs/core_catalog/bindings/systems_cjson.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L64351) | Разбор и построение JSON через дерево узлов cJSON с явным владением. |
| jsmn | [Справка](../../docs/core_catalog/bindings/systems_jsmn.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_jsmn.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L66679) | Компактная токенизация JSON без выделения памяти. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Получение функций выделения и освобождения памяти через `json_get_alloc_funcs`](../../docs/core_catalog/signatures/examples/callback_cells.lm2#L6)

## Содержание

- [Разбор и чтение JSON](#purpose-parsing)
- [Объекты и поля](#purpose-objects)
- [Массивы и элементы](#purpose-arrays)
- [Значения и типы](#purpose-values)
- [Сериализация и запись JSON](#purpose-serialization)
- [Контексты, память и сравнение](#purpose-resources)

<a id="purpose-parsing"></a>
## Разбор и чтение JSON

Jansson и cJSON строят дерево значений. jsmn выдаёт токены со смещениями в исходном тексте; этот текст должен сохраняться при чтении токенов. NCJ обслуживает JSON-представление внутри netCDF.

| Аргументы | Назначение и использование |
| --- | --- |
| `value`, `input`, `text`, `len`, `buffer_length`, `require_null_terminated`, `return_parse_end`, `js` | Текст JSON и его длина; return_parse_end получает место остановки, require_null_terminated требует конец строки после JSON. Jsmn использует parser и предоставленный массив tokens ёмкости num_tokens. |
| `flags`, `error`, `buffer`, `buflen`, `callback`, `data`, `path` | Режим разбора/вывода, диагностическая ошибка и текстовый буфер либо callback. Jansson callback получает пользовательское data; output/textp получает выделенный текст там, где это предусмотрено. |

- [`document\json\NCJparse`](../../docs/core_catalog/bindings/document.lm2#L66762)

  Разобрать string в NCjson

  **Форма вызова [`NCJparse`](../../docs/core_catalog/bindings/document.lm2#L66762):**

  ```lm2
  document\json\netcdf\NCJparse(input_text input_flags input_jsonp)
  ```

  **Реализация C:** [ncjson.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-143)

  Источник: [ncjson.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:66752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66752) · [ncjson.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:66752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66752)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c9bf49a1a6b15e60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJparsen`](../../docs/core_catalog/bindings/document.lm2#L67031)

  Разобрать посчитанную string в NCjson

  **Форма вызова [`NCJparsen`](../../docs/core_catalog/bindings/document.lm2#L67031):**

  ```lm2
  document\json\netcdf\NCJparsen(input_len input_text input_flags input_jsonp)
  ```

  **Реализация C:** [ncjson.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-150)

  Источник: [ncjson.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:67019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67019) · [ncjson.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:67019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67019)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_528ac750b599817b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\Parse`](../../docs/core_catalog/bindings/document.lm2#L64562)

  Укажите блок JSON, и он вернет object cJSON, который вы можете запросить.

  **Форма вызова [`cJSON_Parse`](../../docs/core_catalog/bindings/document.lm2#L64562):**

  ```lm2
  document\json\cjson\Parse(input_value)
  ```

  **Реализация C:** [cJSON.c:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1222)

  Источник: [cJSON.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:64556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64556) · [cJSON.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:64556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64556)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c222152e596a3f84).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:154 (cjson: cJSON_Parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:64556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64556)

- [`document\json\ParseWithLength`](../../docs/core_catalog/bindings/document.lm2#L64804)

  **Форма вызова [`cJSON_ParseWithLength`](../../docs/core_catalog/bindings/document.lm2#L64804):**

  ```lm2
  document\json\cjson\ParseWithLength(input_value input_buffer_length)
  ```

  <a id="worked-capi_38d234b288ea6b0c"></a>
  **Пример на LMX · `cJSON_ParseWithLength`**

  Сохраним адрес, возвращённый `ParseWithLength`, и проверим его перед обращением к данным.

  ```lm2
  @document\json\cjson\cJSON: address := document\json\cjson\ParseWithLength(givenValue buffer_length)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [cJSON.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1227)

  Источник: [cJSON.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-155) · [Адаптер LMX: document.lm2:64797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64797)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_38d234b288ea6b0c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:155 (cjson: cJSON_ParseWithLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-155) · [Адаптер LMX: document.lm2:64797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64797)

- [`document\json\ParseWithLengthOpts`](../../docs/core_catalog/bindings/document.lm2#L64822)

  **Форма вызова [`cJSON_ParseWithLengthOpts`](../../docs/core_catalog/bindings/document.lm2#L64822):**

  ```lm2
  document\json\cjson\ParseWithLengthOpts(input_value input_buffer_length input_return_parse_end input_require_null_terminated)
  ```

  **Реализация C:** [cJSON.c:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1142)

  Источник: [cJSON.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:64809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64809)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_2f39b2e2b0a8865a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:159 (cjson: cJSON_ParseWithLengthOpts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:64809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64809)

- [`document\json\ParseWithOpts`](../../docs/core_catalog/bindings/document.lm2#L64780)

  Если передать pointer в return_parse_end и разбор завершится ошибкой, в return_parse_end будет записан pointer на место ошибки, совпадающий с результатом cJSON_GetErrorPtr().

  **Форма вызова [`cJSON_ParseWithOpts`](../../docs/core_catalog/bindings/document.lm2#L64780):**

  ```lm2
  document\json\cjson\ParseWithOpts(input_value input_return_parse_end input_require_null_terminated)
  ```

  **Реализация C:** [cJSON.c:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1126)

  Источник: [cJSON.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-157) · [Адаптер LMX: document.lm2:64767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64767) · [cJSON.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:64767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64767)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_dd90774df991f74c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:158 (cjson: cJSON_ParseWithOpts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:64767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64767)

- [`document\json\jsmn_parse`](../../docs/core_catalog/bindings/document.lm2#L66720)

  Запустите parser JSON. Он анализирует string данных JSON и формирует array token, каждый из которых описывает один object JSON.

  **Форма вызова [`jsmn_parse`](../../docs/core_catalog/bindings/document.lm2#L66720):**

  ```lm2
  document\json\jsmn\jsmn_parse(input_parser input_js input_len input_tokens input_num_tokens)
  ```

  **Реализация в заголовке:** [jsmn.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:66706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66706)

  Источник: [jsmn.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:66706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66706) · [jsmn.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:66706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66706)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_jsmn.ru.md#method-capi_b68087f984a35ebb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jsmn.h:99 (jsmn: jsmn_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:66706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66706)

  <a id="scenario-data_jsmn_incremental"></a>
  **Продолжить разбор неполного JSON**

  Передадим парсеру только начальную часть документа. Он сообщит, что ввод ещё не завершён; сохраним его состояние и повторим вызов с полной строкой, начинающейся с тех же байтов.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"
  include: "../bindings/extensions/jsmn.lm2"

  JsmnIncremental:
      return: int
      run:
          []char: inputBytes := "{\"ok\":true,\"n\":7}\0"
          const: @char: input := @inputBytes[0]
          document\json\jsmn\jsmn_parser: parser
          @document\json\jsmn\jsmntok_t: tokens := Standard\malloc(8 * sizeof(document\json\jsmn\jsmntok_t))
          Standard\assert(tokens != 0)
          document\json\jsmn_init(@parser)
          Standard\assert(document\json\jsmn_parse(@parser, input, 10, tokens, 8) = JsmnNative\JSMN_ERROR_PART())
          int: count := document\json\jsmn_parse(@parser, input, Standard\strlen(input), tokens, 8)
          Standard\assert(count = 5)
          Standard\free(tokens)
          Standard\assert(count = 5)
          Standard\puts("incomplete -> complete: 5 tokens")
          return: 0
  ```

  Первый вызов возвращает JSMN_ERROR_PART, второй — пять токенов полного объекта. Токены описывают участки исходной строки, поэтому и строка, и их буфер живут до конца разбора.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jsmn_incremental.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jsmn_incremental.lm3&lang=ru&ref=main#line-1)

- [`document\json\load_callback`](../../docs/core_catalog/bindings/document.lm2#L65711)

  **Форма вызова [`json_load_callback`](../../docs/core_catalog/bindings/document.lm2#L65711):**

  ```lm2
  document\json\jansson\load_callback(input_callback input_data input_flags input_error)
  ```

  **Реализация C:** [load.c:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-1081)

  Источник: [jansson.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-376) · [Адаптер LMX: document.lm2:65698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65698)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_acbecc7c12490e3c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:376 (jansson: json_load_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-376) · [Адаптер LMX: document.lm2:65698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65698)

- [`document\json\load_file`](../../docs/core_catalog/bindings/document.lm2#L65650)

  **Форма вызова [`json_load_file`](../../docs/core_catalog/bindings/document.lm2#L65650):**

  ```lm2
  document\json\jansson\load_file(input_path input_flags input_error)
  ```

  **Реализация C:** [load.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-1031)

  Источник: [jansson.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:65640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65640)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_36896f715ddbdb93).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:374 (jansson: json_load_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:65640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65640)

- [`document\json\loadb`](../../docs/core_catalog/bindings/document.lm2#L65666)

  **Форма вызова [`json_loadb`](../../docs/core_catalog/bindings/document.lm2#L65666):**

  ```lm2
  document\json\jansson\loadb(input_buffer input_buflen input_flags input_error)
  ```

  **Реализация C:** [load.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-943)

  Источник: [jansson.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:65655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65655)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_5bf3eaac1de535e5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:368 (jansson: json_loadb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:65655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65655)

- [`document\json\loadf`](../../docs/core_catalog/bindings/document.lm2#L65750)

  **Форма вызова [`json_loadf`](../../docs/core_catalog/bindings/document.lm2#L65750):**

  ```lm2
  document\json\jansson\loadf(input_input input_flags input_error)
  ```

  **Реализация C:** [load.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-968)

  Источник: [jansson.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:65740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e3b35f6ca70aec5d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:370 (jansson: json_loadf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:65740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65740)

- [`document\json\loadfd`](../../docs/core_catalog/bindings/document.lm2#L65693)

  **Форма вызова [`json_loadfd`](../../docs/core_catalog/bindings/document.lm2#L65693):**

  ```lm2
  document\json\jansson\loadfd(input_input input_flags input_error)
  ```

  **Реализация C:** [load.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-1003)

  Источник: [jansson.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-372) · [Адаптер LMX: document.lm2:65683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65683)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_28c0cf96ce9ee470).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:372 (jansson: json_loadfd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-372) · [Адаптер LMX: document.lm2:65683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65683)

- [`document\json\loads`](../../docs/core_catalog/bindings/document.lm2#L65636)

  **Форма вызова [`json_loads`](../../docs/core_catalog/bindings/document.lm2#L65636):**

  ```lm2
  document\json\jansson\loads(input_input input_flags input_error)
  ```

  **Реализация C:** [load.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-902)

  Источник: [jansson.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-366) · [Адаптер LMX: document.lm2:65626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65626)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_3e2b03b8970c9712).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:366 (jansson: json_loads)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-366) · [Адаптер LMX: document.lm2:65626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65626)

  <a id="scenario-data_jansson_strict_decode"></a>
  **Отвергнуть повторный ключ и декодировать Unicode**

  Включим запрет повторяющихся ключей: два поля mode в одном объекте дадут ошибку вместо неявного выбора последнего. Затем разберём корректный документ, содержащий Unicode-последовательность \u03b1.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"
  include: "../bindings/extensions/jansson.lm2"

  JanssonStrictDecode:
      return: int
      run:
          []char:
              duplicateKeysJson := "{\"mode\":\"safe\",\"mode\":\"fast\"}\0"
              validJson := "{\"name\":\"\\u03b1\",\"count\":42}\0"
              nameKey := "name\0"
              countKey := "count\0"
          @document\json\jansson\json_t: invalid := document\json\loads(@duplicateKeysJson[0], JanssonNative\JSON_REJECT_DUPLICATES(), 0)
          Standard\assert(invalid = 0)
          @document\json\jansson\json_t: root := document\json\loads(@validJson[0], JanssonNative\JSON_REJECT_DUPLICATES(), 0)
          Standard\assert(root != 0)
          const: @char: name := document\json\string_value(document\json\object_get(root, @nameKey[0]))
          Standard\assert(name != 0 && Standard\strcmp(name, "α") = 0)
          Standard\assert(document\json\integer_value(document\json\object_get(root, @countKey[0])) = 42)
          Standard\assert(Standard\strcmp(name "α") = 0)
          Standard\puts("decoded name: α")
          document\json\decref(root)
          return: 0
  ```

  Документ с повторным ключом отвергается. В корректном документе name становится строкой α, count равен 42; строка принадлежит дереву и читается до его освобождения.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_strict_decode.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_strict_decode.lm3&lang=ru&ref=main#line-1)

<a id="example-capi_b68087f984a35ebb"></a>
### Пример на LMX · `jsmn_parse`

Подготовим разборщик через `jsmn_init`. Объект `{"a":1}` занимает семь байтов. Выделим три записи для описания частей этого объекта.

```lm2
ReadJsonObject:
    @document\json\jsmn\jsmn_parser: parser
    const: @char: json
    @document\json\jsmn\jsmntok_t: tokens
    return: int
    run:
        const: size_t: length := 7
        const: uint: capacity := 3
        return: document\json\jsmn\jsmn_parse(parser json length tokens capacity)
```

Результат 3 показывает, что места хватило для самого объекта, ключа `a` и числа 1. Границы частей указывают на исходный текст, поэтому сохраним его до конца чтения.

[`jsmn_parse`](../../docs/core_catalog/bindings/help/systems_jsmn.ru.md#method-capi_b68087f984a35ebb) · [Исходные данные](../../docs/core_catalog/bindings/systems_jsmn.help.lm2#L88) · [Проверка вызова](../../docs/core_catalog/bindings/systems_jsmn.help.lm2#L169)

**Практические примеры**

- [Продолжить разбор неполного JSON](../../docs/core_catalog/bindings/help/systems_jsmn.ru.md#scenario-data_jsmn_incremental)

<a id="purpose-objects"></a>
## Объекты и поля

Объект связывает строковые ключи со значениями. В cJSON AddItem передаёт контейнеру владение узлом, а AddItemReference добавляет ссылку. В Jansson варианты с _new принимают владение ссылкой, а lookup обычно возвращает заимствованную ссылку.

### Создание и заполнение объекта

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `value`, `item`, `child`, `newitem` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `name`, `key`, `string`, `key_len` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `number`, `boolean`, `raw` | Скалярное значение, исходный текст или массив значений для создания JSON. Sort в NCJ обозначает разновидность JSON-узла. |

- [`document\json\cJSONUtils_SortObject`](../../docs/core_catalog/bindings/document.lm2#L64435)

  Сортирует member object в алфавитном порядке.

  **Форма вызова [`cJSONUtils_SortObject`](../../docs/core_catalog/bindings/document.lm2#L64435):**

  ```lm2
  document\json\cjson\cJSONUtils_SortObject(input_object)
  ```

  **Реализация C:** [cJSON_Utils.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1311)

  Источник: [cJSON_Utils.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:64430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64430) · [cJSON_Utils.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:64430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64430)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_fefb9b455083d88c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:81 (cjson: cJSONUtils_SortObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:64430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64430)

- [`document\json\AddArrayToObject`](../../docs/core_catalog/bindings/document.lm2#L64634)

  **Форма вызова [`cJSON_AddArrayToObject`](../../docs/core_catalog/bindings/document.lm2#L64634):**

  ```lm2
  document\json\cjson\AddArrayToObject(input_object input_name)
  ```

  **Реализация C:** [cJSON.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2231)

  Источник: [cJSON.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-278) · [Адаптер LMX: document.lm2:64627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64627)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c928ad112b484a48).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:278 (cjson: cJSON_AddArrayToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-278) · [Адаптер LMX: document.lm2:64627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64627)

- [`document\json\AddBoolToObject`](../../docs/core_catalog/bindings/document.lm2#L64674)

  **Форма вызова [`cJSON_AddBoolToObject`](../../docs/core_catalog/bindings/document.lm2#L64674):**

  ```lm2
  document\json\cjson\AddBoolToObject(input_object input_name input_boolean)
  ```

  **Реализация C:** [cJSON.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2171)

  Источник: [cJSON.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-273) · [Адаптер LMX: document.lm2:64665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64665)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_ae503c3f6aa00f53).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:273 (cjson: cJSON_AddBoolToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-273) · [Адаптер LMX: document.lm2:64665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64665)

- [`document\json\AddFalseToObject`](../../docs/core_catalog/bindings/document.lm2#L64640)

  **Фрагмент исходного примера:**

  ```c
  cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
  cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
  cJSON_AddStringToObject(fmt, "type", "rect");
  cJSON_AddNumberToObject(fmt, "width", 1920);
  cJSON_AddNumberToObject(fmt, "height", 1080);
  cJSON_AddFalseToObject (fmt, "interlace");
  cJSON_AddNumberToObject(fmt, "frame rate", 24);

  /* Print to text */
  if (print_preallocated(root) != 0) {
      cJSON_Delete(root);
      exit(EXIT_FAILURE);
  }
  ```

  Лицензия примера — MIT.

  **Форма вызова [`cJSON_AddFalseToObject`](../../docs/core_catalog/bindings/document.lm2#L64640):**

  ```lm2
  document\json\cjson\AddFalseToObject(input_object input_name)
  ```

  **Реализация C:** [cJSON.c:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2159)

  Источник: [cJSON.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:64627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64627) · [test.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-174)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_619bfe8fef63a269).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:272 (cjson: cJSON_AddFalseToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:64627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64627)

- [`document\json\AddItemReferenceToObject`](../../docs/core_catalog/bindings/document.lm2#L64952)

  **Форма вызова [`cJSON_AddItemReferenceToObject`](../../docs/core_catalog/bindings/document.lm2#L64952):**

  ```lm2
  document\json\cjson\AddItemReferenceToObject(input_object input_string input_item)
  ```

  **Реализация C:** [cJSON.c:2125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2125)

  Источник: [cJSON.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-236) · [Адаптер LMX: document.lm2:64943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64943)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_ccb9c7b509eb5562).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:236 (cjson: cJSON_AddItemReferenceToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-236) · [Адаптер LMX: document.lm2:64943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64943)

- [`document\json\AddItemToObject`](../../docs/core_catalog/bindings/document.lm2#L64959)

  **Фрагмент исходного примера:**

  ```c

  /* Here we construct some JSON standards, from the JSON site. */

  /* Our "Video" datatype: */
  root = cJSON_CreateObject();
  cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
  cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
  cJSON_AddStringToObject(fmt, "type", "rect");
  cJSON_AddNumberToObject(fmt, "width", 1920);
  cJSON_AddNumberToObject(fmt, "height", 1080);
  cJSON_AddFalseToObject (fmt, "interlace");
  cJSON_AddNumberToObject(fmt, "frame rate", 24);

  ```

  Лицензия примера — MIT.

  **Форма вызова [`cJSON_AddItemToObject`](../../docs/core_catalog/bindings/document.lm2#L64959):**

  ```lm2
  document\json\cjson\AddItemToObject(input_object input_string input_item)
  ```

  **Реализация C:** [cJSON.c:2104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2104)

  Источник: [cJSON.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-229) · [Адаптер LMX: document.lm2:64943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64943) · [test.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_a7bba9352476a968).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:229 (cjson: cJSON_AddItemToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-229) · [Адаптер LMX: document.lm2:64943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64943)

- [`document\json\AddItemToObjectCS`](../../docs/core_catalog/bindings/document.lm2#L64969)

  Используйте это, когда string определенно является константой (т. е. литералом или почти таким же) и определенно переживет object cJSON. предупреждение: при использовании этой function всегда проверяйте, чтобы (item->type & cJSON_StringIsConst) было равно нулю перед записью в `item->string`.

  **Форма вызова [`cJSON_AddItemToObjectCS`](../../docs/core_catalog/bindings/document.lm2#L64969):**

  ```lm2
  document\json\cjson\AddItemToObjectCS(input_object input_string input_item)
  ```

  **Реализация C:** [cJSON.c:2110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2110)

  Источник: [cJSON.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:64943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64943) · [cJSON.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:64943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64943)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_8f0b8b8e2e420729).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:233 (cjson: cJSON_AddItemToObjectCS)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:64943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64943)

- [`document\json\AddNullToObject`](../../docs/core_catalog/bindings/document.lm2#L64648)

  Вспомогательные function для одновременного создания и добавления элементов к object. В случае сбоя они возвращают добавленный элемент или NULL.

  **Форма вызова [`cJSON_AddNullToObject`](../../docs/core_catalog/bindings/document.lm2#L64648):**

  ```lm2
  document\json\cjson\AddNullToObject(input_object input_name)
  ```

  **Реализация C:** [cJSON.c:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2135)

  Источник: [cJSON.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-268) · [Адаптер LMX: document.lm2:64627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64627) · [cJSON.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-270) · [Адаптер LMX: document.lm2:64627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64627)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0b051d5f7a7d4b73).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:270 (cjson: cJSON_AddNullToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-270) · [Адаптер LMX: document.lm2:64627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64627)

- [`document\json\AddNumberToObject`](../../docs/core_catalog/bindings/document.lm2#L64728)

  **Фрагмент исходного примера:**

  ```c
  /* Our "Video" datatype: */
  root = cJSON_CreateObject();
  cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
  cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
  cJSON_AddStringToObject(fmt, "type", "rect");
  cJSON_AddNumberToObject(fmt, "width", 1920);
  cJSON_AddNumberToObject(fmt, "height", 1080);
  cJSON_AddFalseToObject (fmt, "interlace");
  cJSON_AddNumberToObject(fmt, "frame rate", 24);

  /* Print to text */
  if (print_preallocated(root) != 0) {
      cJSON_Delete(root);
  ```

  Лицензия примера — MIT.

  **Форма вызова [`cJSON_AddNumberToObject`](../../docs/core_catalog/bindings/document.lm2#L64728):**

  ```lm2
  document\json\cjson\AddNumberToObject(input_object input_name input_number)
  ```

  <a id="worked-capi_baa5a20a052977bd"></a>
  **Пример на LMX · `cJSON_AddNumberToObject`**

  Сохраним адрес, возвращённый `AddNumberToObject`, и проверим его перед обращением к данным.

  ```lm2
  @document\json\cjson\cJSON: address := document\json\cjson\AddNumberToObject(object name number)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [cJSON.c:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2183)

  Источник: [cJSON.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:64719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64719) · [test.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-172)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_baa5a20a052977bd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:274 (cjson: cJSON_AddNumberToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:64719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64719)

- [`document\json\AddObjectToObject`](../../docs/core_catalog/bindings/document.lm2#L64654)

  **Форма вызова [`cJSON_AddObjectToObject`](../../docs/core_catalog/bindings/document.lm2#L64654):**

  ```lm2
  document\json\cjson\AddObjectToObject(input_object input_name)
  ```

  **Реализация C:** [cJSON.c:2219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2219)

  Источник: [cJSON.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:64627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64627)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_ad1fcafe6f903629).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:277 (cjson: cJSON_AddObjectToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:64627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64627)

- [`document\json\AddRawToObject`](../../docs/core_catalog/bindings/document.lm2#L64687)

  **Форма вызова [`cJSON_AddRawToObject`](../../docs/core_catalog/bindings/document.lm2#L64687):**

  ```lm2
  document\json\cjson\AddRawToObject(input_object input_name input_raw)
  ```

  **Реализация C:** [cJSON.c:2207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2207)

  Источник: [cJSON.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-276) · [Адаптер LMX: document.lm2:64679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64679)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_2b2aade8d745c3fa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:276 (cjson: cJSON_AddRawToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-276) · [Адаптер LMX: document.lm2:64679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64679)

- [`document\json\AddStringToObject`](../../docs/core_catalog/bindings/document.lm2#L64699)

  **Фрагмент исходного примера:**

  ```c

  /* Our "Video" datatype: */
  root = cJSON_CreateObject();
  cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
  cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
  cJSON_AddStringToObject(fmt, "type", "rect");
  cJSON_AddNumberToObject(fmt, "width", 1920);
  cJSON_AddNumberToObject(fmt, "height", 1080);
  cJSON_AddFalseToObject (fmt, "interlace");
  cJSON_AddNumberToObject(fmt, "frame rate", 24);

  /* Print to text */
  if (print_preallocated(root) != 0) {
  ```

  Лицензия примера — MIT.

  **Форма вызова [`cJSON_AddStringToObject`](../../docs/core_catalog/bindings/document.lm2#L64699):**

  ```lm2
  document\json\cjson\AddStringToObject(input_object input_name input_string)
  ```

  **Реализация C:** [cJSON.c:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2195)

  Источник: [cJSON.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:64691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64691) · [test.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-171)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_123a39cfe586905a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:275 (cjson: cJSON_AddStringToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:64691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64691)

- [`document\json\AddTrueToObject`](../../docs/core_catalog/bindings/document.lm2#L64660)

  **Форма вызова [`cJSON_AddTrueToObject`](../../docs/core_catalog/bindings/document.lm2#L64660):**

  ```lm2
  document\json\cjson\AddTrueToObject(input_object input_name)
  ```

  **Реализация C:** [cJSON.c:2147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2147)

  Источник: [cJSON.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:64627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64627)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_96b4a336b95e6828).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:271 (cjson: cJSON_AddTrueToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:64627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64627)

- [`document\json\CreateObject`](../../docs/core_catalog/bindings/document.lm2#L65159)

  **Фрагмент исходного примера:**

  ```c
  volatile double zero = 0.0;

  /* Here we construct some JSON standards, from the JSON site. */

  /* Our "Video" datatype: */
  root = cJSON_CreateObject();
  cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
  cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
  cJSON_AddStringToObject(fmt, "type", "rect");
  cJSON_AddNumberToObject(fmt, "width", 1920);
  cJSON_AddNumberToObject(fmt, "height", 1080);
  cJSON_AddFalseToObject (fmt, "interlace");
  cJSON_AddNumberToObject(fmt, "frame rate", 24);
  ```

  Лицензия примера — MIT.

  **Форма вызова [`cJSON_CreateObject`](../../docs/core_catalog/bindings/document.lm2#L65159):**

  ```lm2
  document\json\cjson\CreateObject()
  ```

  **Реализация C:** [cJSON.c:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2594)

  Источник: [cJSON.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:65138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65138) · [test.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_06f026ea9c0a7001).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:210 (cjson: cJSON_CreateObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:65138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65138)

- [`document\json\CreateObjectReference`](../../docs/core_catalog/bindings/document.lm2#L65250)

  Создайте object/array, который ссылается только на его элементы, чтобы они не были освобождены cJSON_Delete.

  **Форма вызова [`cJSON_CreateObjectReference`](../../docs/core_catalog/bindings/document.lm2#L65250):**

  ```lm2
  document\json\cjson\CreateObjectReference(input_child)
  ```

  **Реализация C:** [cJSON.c:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2545)

  Источник: [cJSON.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:65239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65239) · [cJSON.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:65239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65239)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_4572a5afe012f72c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:217 (cjson: cJSON_CreateObjectReference)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:65239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65239)

- [`document\json\DeleteItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L64920)

  **Форма вызова [`cJSON_DeleteItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L64920):**

  ```lm2
  document\json\cjson\DeleteItemFromObject(input_object input_string)
  ```

  **Реализация C:** [cJSON.c:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2308)

  Источник: [cJSON.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:64914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64914)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_6a81a6b560582431).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:244 (cjson: cJSON_DeleteItemFromObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:64914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64914)

- [`document\json\DetachItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L64904)

  **Форма вызова [`cJSON_DetachItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L64904):**

  ```lm2
  document\json\cjson\DetachItemFromObject(input_object input_string)
  ```

  **Реализация C:** [cJSON.c:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2294)

  Источник: [cJSON.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:64897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64897)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_b7e2e074353e57a1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:242 (cjson: cJSON_DetachItemFromObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:64897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64897)

- [`document\json\IsObject`](../../docs/core_catalog/bindings/document.lm2#L64481)

  **Форма вызова [`cJSON_IsObject`](../../docs/core_catalog/bindings/document.lm2#L64481):**

  ```lm2
  document\json\cjson\IsObject(input_item)
  ```

  **Реализация C:** [cJSON.c:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3037)

  Источник: [cJSON.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_a563c3dcd6c9d40b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:197 (cjson: cJSON_IsObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

- [`document\json\ReplaceItemInObject`](../../docs/core_catalog/bindings/document.lm2#L64982)

  **Форма вызова [`cJSON_ReplaceItemInObject`](../../docs/core_catalog/bindings/document.lm2#L64982):**

  ```lm2
  document\json\cjson\ReplaceItemInObject(input_object input_string input_newitem)
  ```

  **Реализация C:** [cJSON.c:2435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2435)

  Источник: [cJSON.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:64973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64973)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_b287c1ebacdd63b8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:251 (cjson: cJSON_ReplaceItemInObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:64973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64973)

- [`document\json\object`](../../docs/core_catalog/bindings/document.lm2#L66226)

  строительство, разрушение, reference count

  **Форма вызова [`json_object`](../../docs/core_catalog/bindings/document.lm2#L66226):**

  ```lm2
  document\json\jansson\object()
  ```

  **Реализация C:** [value.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-65)

  Источник: [jansson.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:66204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204) · [jansson.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:66204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_df3b87cba35b0d34).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:95 (jansson: json_object)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:66204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)

- [`document\json\object_set`](../../docs/core_catalog/bindings/document.lm2#L65968)

  **Форма вызова [`json_object_set`](../../docs/core_catalog/bindings/document.lm2#L65968):**

  ```lm2
  document\json\jansson\object_set(input_object input_key input_value)
  ```

  **Реализация в заголовке:** [jansson.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:65959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)

  Источник: [jansson.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:65959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_6926838d71aa1297).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:248 (jansson: json_object_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:65959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)

- [`document\json\object_set_new`](../../docs/core_catalog/bindings/document.lm2#L65975)

  **Форма вызова [`json_object_set_new`](../../docs/core_catalog/bindings/document.lm2#L65975):**

  ```lm2
  document\json\jansson\object_set_new(input_object input_key input_value)
  ```

  **Реализация C:** [value.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-146)

  Источник: [jansson.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:65959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a1600c98a4ec8a45).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:193 (jansson: json_object_set_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:65959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)

- [`document\json\object_set_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65982)

  **Форма вызова [`json_object_set_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65982):**

  ```lm2
  document\json\jansson\object_set_new_nocheck(input_object input_key input_value)
  ```

  **Реализация C:** [value.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-117)

  Источник: [jansson.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:65959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_9fa00a26348d6396).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:195 (jansson: json_object_set_new_nocheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:65959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)

- [`document\json\object_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65989)

  **Форма вызова [`json_object_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65989):**

  ```lm2
  document\json\jansson\object_set_nocheck(input_object input_key input_value)
  ```

  **Реализация в заголовке:** [jansson.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-257) · [Адаптер LMX: document.lm2:65959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)

  Источник: [jansson.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-257) · [Адаптер LMX: document.lm2:65959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_db2cdf4417e59ae4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:257 (jansson: json_object_set_nocheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-257) · [Адаптер LMX: document.lm2:65959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)

- [`document\json\object_setn`](../../docs/core_catalog/bindings/document.lm2#L66039)

  **Форма вызова [`json_object_setn`](../../docs/core_catalog/bindings/document.lm2#L66039):**

  ```lm2
  document\json\jansson\object_setn(input_object input_key input_key_len input_value)
  ```

  **Реализация в заголовке:** [jansson.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:66028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)

  Источник: [jansson.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:66028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_604d5b2e90993f06).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:252 (jansson: json_object_setn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:66028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)

- [`document\json\object_setn_new`](../../docs/core_catalog/bindings/document.lm2#L66047)

  **Форма вызова [`json_object_setn_new`](../../docs/core_catalog/bindings/document.lm2#L66047):**

  ```lm2
  document\json\jansson\object_setn_new(input_object input_key input_key_len input_value)
  ```

  **Реализация C:** [value.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-155)

  Источник: [jansson.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:66028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_0832371603b01bc9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:194 (jansson: json_object_setn_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:66028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)

- [`document\json\object_setn_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L66055)

  **Форма вызова [`json_object_setn_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L66055):**

  ```lm2
  document\json\jansson\object_setn_new_nocheck(input_object input_key input_key_len input_value)
  ```

  **Реализация C:** [value.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-125)

  Источник: [jansson.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:66028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_7a445da625e4a061).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:196 (jansson: json_object_setn_new_nocheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:66028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)

- [`document\json\object_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L66063)

  **Форма вызова [`json_object_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L66063):**

  ```lm2
  document\json\jansson\object_setn_nocheck(input_object input_key input_key_len input_value)
  ```

  **Реализация в заголовке:** [jansson.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:66028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)

  Источник: [jansson.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:66028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_ed03800cc7758b22).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:262 (jansson: json_object_setn_nocheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:66028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)

- [`document\json\object_update`](../../docs/core_catalog/bindings/document.lm2#L66424)

  **Форма вызова [`json_object_update`](../../docs/core_catalog/bindings/document.lm2#L66424):**

  ```lm2
  document\json\jansson\object_update(input_object input_other)
  ```

  **Реализация C:** [value.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-193)

  Источник: [jansson.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_8cf319e82df3b81f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:201 (jansson: json_object_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

- [`document\json\object_update_existing`](../../docs/core_catalog/bindings/document.lm2#L66430)

  **Форма вызова [`json_object_update_existing`](../../docs/core_catalog/bindings/document.lm2#L66430):**

  ```lm2
  document\json\jansson\object_update_existing(input_object input_other)
  ```

  **Реализация C:** [value.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-209)

  Источник: [jansson.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_96450ad155847e8d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:202 (jansson: json_object_update_existing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

- [`document\json\object_update_existing_new`](../../docs/core_catalog/bindings/document.lm2#L66436)

  **Форма вызова [`json_object_update_existing_new`](../../docs/core_catalog/bindings/document.lm2#L66436):**

  ```lm2
  document\json\jansson\object_update_existing_new(input_object input_other)
  ```

  **Реализация в заголовке:** [jansson.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

  Источник: [jansson.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_d53ae2f80899f516).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:277 (jansson: json_object_update_existing_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

- [`document\json\object_update_missing`](../../docs/core_catalog/bindings/document.lm2#L66442)

  **Форма вызова [`json_object_update_missing`](../../docs/core_catalog/bindings/document.lm2#L66442):**

  ```lm2
  document\json\jansson\object_update_missing(input_object input_other)
  ```

  **Реализация C:** [value.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-225)

  Источник: [jansson.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_12b42e93aae5309c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:203 (jansson: json_object_update_missing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

- [`document\json\object_update_missing_new`](../../docs/core_catalog/bindings/document.lm2#L66448)

  **Форма вызова [`json_object_update_missing_new`](../../docs/core_catalog/bindings/document.lm2#L66448):**

  ```lm2
  document\json\jansson\object_update_missing_new(input_object input_other)
  ```

  **Реализация в заголовке:** [jansson.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

  Источник: [jansson.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_f9b786af0ae451a1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:283 (jansson: json_object_update_missing_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

- [`document\json\object_update_new`](../../docs/core_catalog/bindings/document.lm2#L66454)

  **Форма вызова [`json_object_update_new`](../../docs/core_catalog/bindings/document.lm2#L66454):**

  ```lm2
  document\json\jansson\object_update_new(input_object input_other)
  ```

  **Реализация в заголовке:** [jansson.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

  Источник: [jansson.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_246acb6a7ed3e814).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:271 (jansson: json_object_update_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

- [`document\json\object_update_recursive`](../../docs/core_catalog/bindings/document.lm2#L66460)

  **Форма вызова [`json_object_update_recursive`](../../docs/core_catalog/bindings/document.lm2#L66460):**

  ```lm2
  document\json\jansson\object_update_recursive(input_object input_other)
  ```

  **Реализация C:** [value.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-276)

  Источник: [jansson.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_8668468f258e04fe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:204 (jansson: json_object_update_recursive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:66418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

### Поиск и обход полей

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `iter`, `key`, `string`, `key_len` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |

- [`document\json\GetObjectItem`](../../docs/core_catalog/bindings/document.lm2#L64756)

  Получите предмет "string" с object. Нечувствителен к регистру.

  **Форма вызова [`cJSON_GetObjectItem`](../../docs/core_catalog/bindings/document.lm2#L64756):**

  ```lm2
  document\json\cjson\GetObjectItem(input_object input_string)
  ```

  **Реализация C:** [cJSON.c:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1968)

  Источник: [cJSON.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-177) · [Адаптер LMX: document.lm2:64748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64748) · [cJSON.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:64748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64748)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_4fc6f4796a64735d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:178 (cjson: cJSON_GetObjectItem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:64748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64748)

- [`document\json\GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64762)

  **Форма вызова [`cJSON_GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64762):**

  ```lm2
  document\json\cjson\GetObjectItemCaseSensitive(input_object input_string)
  ```

  **Реализация C:** [cJSON.c:1973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1973)

  Источник: [cJSON.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:64748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64748)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_d0b754680b26cd14).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:179 (cjson: cJSON_GetObjectItemCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:64748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64748)

- [`document\json\HasObjectItem`](../../docs/core_catalog/bindings/document.lm2#L65089)

  **Форма вызова [`cJSON_HasObjectItem`](../../docs/core_catalog/bindings/document.lm2#L65089):**

  ```lm2
  document\json\cjson\HasObjectItem(input_object input_string)
  ```

  **Реализация C:** [cJSON.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1978)

  Источник: [cJSON.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:65082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65082)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0c8915191b68c279).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:180 (cjson: cJSON_HasObjectItem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:65082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65082)

- [`document\json\object_get`](../../docs/core_catalog/bindings/document.lm2#L65762)

  **Форма вызова [`json_object_get`](../../docs/core_catalog/bindings/document.lm2#L65762):**

  ```lm2
  document\json\jansson\object_get(input_object input_key)
  ```

  **Реализация C:** [value.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-100)

  Источник: [jansson.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:65755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65755)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_afffdcd3a11c9e43).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:189 (jansson: json_object_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:65755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65755)

- [`document\json\object_getn`](../../docs/core_catalog/bindings/document.lm2#L65789)

  **Форма вызова [`json_object_getn`](../../docs/core_catalog/bindings/document.lm2#L65789):**

  ```lm2
  document\json\jansson\object_getn(input_object input_key input_key_len)
  ```

  **Реализация C:** [value.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-107)

  Источник: [jansson.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:65780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65780)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_1642e37251124437).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:191 (jansson: json_object_getn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:65780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65780)

- [`document\json\object_iter`](../../docs/core_catalog/bindings/document.lm2#L66478)

  **Форма вызова [`json_object_iter`](../../docs/core_catalog/bindings/document.lm2#L66478):**

  ```lm2
  document\json\jansson\object_iter(input_object)
  ```

  **Реализация C:** [value.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-288)

  Источник: [jansson.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:66473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e72b38bd02231c31).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:205 (jansson: json_object_iter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:66473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66473)

- [`document\json\object_iter_at`](../../docs/core_catalog/bindings/document.lm2#L65937)

  **Форма вызова [`json_object_iter_at`](../../docs/core_catalog/bindings/document.lm2#L65937):**

  ```lm2
  document\json\jansson\object_iter_at(input_object input_key)
  ```

  **Реализация C:** [value.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-298)

  Источник: [jansson.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:65930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65930)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a9f9ed56186d5497).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:206 (jansson: json_object_iter_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:65930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65930)

- [`document\json\object_iter_key`](../../docs/core_catalog/bindings/document.lm2#L66242)

  **Форма вызова [`json_object_iter_key`](../../docs/core_catalog/bindings/document.lm2#L66242):**

  ```lm2
  document\json\jansson\object_iter_key(input_iter)
  ```

  **Реализация C:** [value.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-318)

  Источник: [jansson.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:66237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66237)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_16bd40e6dde5530b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:209 (jansson: json_object_iter_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:66237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66237)

- [`document\json\object_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L66260)

  **Форма вызова [`json_object_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L66260):**

  ```lm2
  document\json\jansson\object_iter_key_len(input_iter)
  ```

  **Реализация C:** [value.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-325)

  Источник: [jansson.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:66255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66255)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_194636187f291866).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:210 (jansson: json_object_iter_key_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:66255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66255)

- [`document\json\object_iter_next`](../../docs/core_catalog/bindings/document.lm2#L66099)

  **Форма вызова [`json_object_iter_next`](../../docs/core_catalog/bindings/document.lm2#L66099):**

  ```lm2
  document\json\jansson\object_iter_next(input_object input_iter)
  ```

  **Реализация C:** [value.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-308)

  Источник: [jansson.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:66092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66092)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_b18e5190b4f150a7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:208 (jansson: json_object_iter_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:66092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66092)

- [`document\json\object_iter_set`](../../docs/core_catalog/bindings/document.lm2#L66113)

  **Форма вызова [`json_object_iter_set`](../../docs/core_catalog/bindings/document.lm2#L66113):**

  ```lm2
  document\json\jansson\object_iter_set(input_object input_iter input_value)
  ```

  **Реализация в заголовке:** [jansson.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:66104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66104)

  Источник: [jansson.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:66104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66104)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_bc4ba060d23de549).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:267 (jansson: json_object_iter_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:66104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66104)

- [`document\json\object_iter_set_new`](../../docs/core_catalog/bindings/document.lm2#L66120)

  **Форма вызова [`json_object_iter_set_new`](../../docs/core_catalog/bindings/document.lm2#L66120):**

  ```lm2
  document\json\jansson\object_iter_set_new(input_object input_iter input_value)
  ```

  **Реализация C:** [value.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-339)

  Источник: [jansson.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:66104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66104)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_1ad545e32d6ba13e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:212 (jansson: json_object_iter_set_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:66104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66104)

- [`document\json\object_iter_value`](../../docs/core_catalog/bindings/document.lm2#L66251)

  **Форма вызова [`json_object_iter_value`](../../docs/core_catalog/bindings/document.lm2#L66251):**

  ```lm2
  document\json\jansson\object_iter_value(input_iter)
  ```

  **Реализация C:** [value.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-332)

  Источник: [jansson.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:66246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66246)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a0e6b0b13694788d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:211 (jansson: json_object_iter_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:66246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66246)

- [`document\json\object_key_to_iter`](../../docs/core_catalog/bindings/document.lm2#L65447)

  **Форма вызова [`json_object_key_to_iter`](../../docs/core_catalog/bindings/document.lm2#L65447):**

  ```lm2
  document\json\jansson\object_key_to_iter(input_key)
  ```

  **Реализация C:** [value.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-349)

  Источник: [jansson.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:65442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65442)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_df16e3d0369d958f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:207 (jansson: json_object_key_to_iter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:65442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65442)

- [`document\json\object_size`](../../docs/core_catalog/bindings/document.lm2#L66308)

  **Форма вызова [`json_object_size`](../../docs/core_catalog/bindings/document.lm2#L66308):**

  ```lm2
  document\json\jansson\object_size(input_object)
  ```

  <a id="worked-capi_7a1ab211076e92c9"></a>
  **Пример на LMX · `json_object_size`**

  Сравним результат `object_size` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := document\json\jansson\object_size(object)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [value.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-90)

  Источник: [jansson.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:66303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66303)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_7a1ab211076e92c9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:188 (jansson: json_object_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:66303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66303)

### Изменение, извлечение и удаление

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `newitem`, `target` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `string`, `key`, `key_len` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |

- [`document\json\cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/document.lm2#L64526)

  Учитывая корневой object и целевой object, создайте pointer от одного к другому.

  **Форма вызова [`cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/document.lm2#L64526):**

  ```lm2
  document\json\cjson\cJSONUtils_FindPointerFromObjectTo(input_object input_target)
  ```

  **Реализация C:** [cJSON_Utils.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-198)

  Источник: [cJSON_Utils.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:64519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64519) · [cJSON_Utils.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:64519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64519)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_49935e5612b8f5ae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:78 (cjson: cJSONUtils_FindPointerFromObjectTo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:64519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64519)

- [`document\json\cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64440)

  **Форма вызова [`cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64440):**

  ```lm2
  document\json\cjson\cJSONUtils_SortObjectCaseSensitive(input_object)
  ```

  **Реализация C:** [cJSON_Utils.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1316)

  Источник: [cJSON_Utils.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:64430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64430)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_9981830564d954f0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:82 (cjson: cJSONUtils_SortObjectCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:64430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64430)

- [`document\json\DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64926)

  **Форма вызова [`cJSON_DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64926):**

  ```lm2
  document\json\cjson\DeleteItemFromObjectCaseSensitive(input_object input_string)
  ```

  **Реализация C:** [cJSON.c:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2313)

  Источник: [cJSON.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:64914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64914)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0f9e66223f1bfa29).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:245 (cjson: cJSON_DeleteItemFromObjectCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:64914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64914)

- [`document\json\DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64910)

  **Форма вызова [`cJSON_DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64910):**

  ```lm2
  document\json\cjson\DetachItemFromObjectCaseSensitive(input_object input_string)
  ```

  **Реализация C:** [cJSON.c:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2301)

  Источник: [cJSON.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-243) · [Адаптер LMX: document.lm2:64897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64897)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_a7e695f9f8d08be0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:243 (cjson: cJSON_DetachItemFromObjectCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-243) · [Адаптер LMX: document.lm2:64897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64897)

- [`document\json\ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64989)

  **Форма вызова [`cJSON_ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64989):**

  ```lm2
  document\json\cjson\ReplaceItemInObjectCaseSensitive(input_object input_string input_newitem)
  ```

  **Реализация C:** [cJSON.c:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2440)

  Источник: [cJSON.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:64973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64973)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_91544beecd21763f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:252 (cjson: cJSON_ReplaceItemInObjectCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:64973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64973)

- [`document\json\object_clear`](../../docs/core_catalog/bindings/document.lm2#L66469)

  **Форма вызова [`json_object_clear`](../../docs/core_catalog/bindings/document.lm2#L66469):**

  ```lm2
  document\json\jansson\object_clear(input_object)
  ```

  **Реализация C:** [value.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-181)

  Источник: [jansson.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:66464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66464)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_200ba5602528a847).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:200 (jansson: json_object_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:66464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66464)

- [`document\json\object_del`](../../docs/core_catalog/bindings/document.lm2#L65926)

  **Форма вызова [`json_object_del`](../../docs/core_catalog/bindings/document.lm2#L65926):**

  ```lm2
  document\json\jansson\object_del(input_object input_key)
  ```

  **Реализация C:** [value.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-164)

  Источник: [jansson.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:65919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65919)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_4da1123788a4be94).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:198 (jansson: json_object_del)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:65919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65919)

- [`document\json\object_deln`](../../docs/core_catalog/bindings/document.lm2#L66003)

  **Форма вызова [`json_object_deln`](../../docs/core_catalog/bindings/document.lm2#L66003):**

  ```lm2
  document\json\jansson\object_deln(input_object input_key input_key_len)
  ```

  **Реализация C:** [value.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-171)

  Источник: [jansson.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:65994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65994)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_d9b3ba101d370768).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:199 (jansson: json_object_deln)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:65994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65994)

- [`document\json\object_seed`](../../docs/core_catalog/bindings/document.lm2#L66507)

  геттеры, сеттеры, манипуляция

  **Форма вызова [`json_object_seed`](../../docs/core_catalog/bindings/document.lm2#L66507):**

  ```lm2
  document\json\jansson\object_seed(input_seed)
  ```

  <a id="worked-capi_907532dff4e6022c"></a>
  **Пример на LMX · `json_object_seed`**

  Посчитаем вызовы `object_seed` при обработке очередного элемента.

  ```lm2
  if: hasItem
      document\json\jansson\object_seed(seed)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вернитесь к потокобезопасной версии

  </details>

  **Реализация C — варианты исходников:** [hashtable_seed.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-199) · [hashtable_seed.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-220) · [hashtable_seed.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-247) · [hashtable_seed.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-267)

  Источник: [hashtable_seed.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-266) · [jansson.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:66502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66502)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_907532dff4e6022c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:187 (jansson: json_object_seed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:66502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66502)

<a id="purpose-arrays"></a>
## Массивы и элементы

Массив хранит упорядоченные значения. Индекс выбирает элемент, размер считает элементы; добавление, замена, извлечение и удаление различаются тем, что происходит с владением узлом.

| Аргументы | Назначение и использование |
| --- | --- |
| `array`, `value`, `item`, `parent`, `newitem`, `child`, `replacement` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `index`, `which`, `count`, `ind` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `numbers`, `strings` | Скалярное значение, исходный текст или массив значений для создания JSON. Sort в NCJ обозначает разновидность JSON-узла. |

- [`document\json\cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/document.lm2#L64714)

  Утилита для создания записей array патчей.

  **Форма вызова [`cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/document.lm2#L64714):**

  ```lm2
  document\json\cjson\cJSONUtils_AddPatchToArray(input_array input_operation input_path input_value)
  ```

  **Реализация C:** [cJSON_Utils.c:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1136)

  Источник: [cJSON_Utils.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:64704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64704) · [cJSON_Utils.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:64704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64704)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_a07c7d30624aa936).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:42 (cjson: cJSONUtils_AddPatchToArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:64704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64704)

- [`document\json\AddItemReferenceToArray`](../../docs/core_catalog/bindings/document.lm2#L65186)

  Добавить ссылку на элемент в указанный array/object. Используйте это, если вы хотите добавить существующий cJSON к новому cJSON, но не хотите повредить существующий cJSON.

  **Форма вызова [`cJSON_AddItemReferenceToArray`](../../docs/core_catalog/bindings/document.lm2#L65186):**

  ```lm2
  document\json\cjson\AddItemReferenceToArray(input_array input_item)
  ```

  **Реализация C:** [cJSON.c:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2115)

  Источник: [cJSON.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:65178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65178) · [cJSON.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:65178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65178)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_b4e1b120b313bb47).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:235 (cjson: cJSON_AddItemReferenceToArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:65178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65178)

- [`document\json\AddItemToArray`](../../docs/core_catalog/bindings/document.lm2#L65193)

  Добавить элемент в указанный array/object.

  **Фрагмент исходного примера:**

  ```c

  /* Our matrix: */
  root = cJSON_CreateArray();
  for (i = 0; i < 3; i++)
  {
      cJSON_AddItemToArray(root, cJSON_CreateIntArray(numbers[i], 3));
  }

  /* cJSON_ReplaceItemInArray(root, 1, cJSON_CreateString("Replacement")); */

  if (print_preallocated(root) != 0) {
      cJSON_Delete(root);
      exit(EXIT_FAILURE);
  ```

  Лицензия примера — MIT.

  **Форма вызова [`cJSON_AddItemToArray`](../../docs/core_catalog/bindings/document.lm2#L65193):**

  ```lm2
  document\json\cjson\AddItemToArray(input_array input_item)
  ```

  **Реализация C:** [cJSON.c:2046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2046)

  Источник: [cJSON.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:65178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65178) · [cJSON.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-228) · [Адаптер LMX: document.lm2:65178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65178)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_ef79228db58cf768).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:228 (cjson: cJSON_AddItemToArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-228) · [Адаптер LMX: document.lm2:65178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65178)

- [`document\json\CreateArray`](../../docs/core_catalog/bindings/document.lm2#L65143)

  **Фрагмент исходного примера:**

  ```c
      exit(EXIT_FAILURE);
  }
  cJSON_Delete(root);

  /* Our matrix: */
  root = cJSON_CreateArray();
  for (i = 0; i < 3; i++)
  {
      cJSON_AddItemToArray(root, cJSON_CreateIntArray(numbers[i], 3));
  }

  /* cJSON_ReplaceItemInArray(root, 1, cJSON_CreateString("Replacement")); */

  ```

  Лицензия примера — MIT.

  **Форма вызова [`cJSON_CreateArray`](../../docs/core_catalog/bindings/document.lm2#L65143):**

  ```lm2
  document\json\cjson\CreateArray()
  ```

  **Реализация C:** [cJSON.c:2583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2583)

  Источник: [cJSON.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:65138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65138) · [test.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-194)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_ddc3525e2fb4c934).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:209 (cjson: cJSON_CreateArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:65138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65138)

- [`document\json\CreateArrayReference`](../../docs/core_catalog/bindings/document.lm2#L65244)

  **Форма вызова [`cJSON_CreateArrayReference`](../../docs/core_catalog/bindings/document.lm2#L65244):**

  ```lm2
  document\json\cjson\CreateArrayReference(input_child)
  ```

  **Реализация C:** [cJSON.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2556)

  Источник: [cJSON.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:65239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65239)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_12d7a6c318ff6b47).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:218 (cjson: cJSON_CreateArrayReference)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:65239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65239)

- [`document\json\CreateDoubleArray`](../../docs/core_catalog/bindings/document.lm2#L64834)

  **Форма вызова [`cJSON_CreateDoubleArray`](../../docs/core_catalog/bindings/document.lm2#L64834):**

  ```lm2
  document\json\cjson\CreateDoubleArray(input_numbers input_count)
  ```

  **Реализация C:** [cJSON.c:2686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2686)

  Источник: [cJSON.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:64827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64827)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_6de62591e40aaef6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:224 (cjson: cJSON_CreateDoubleArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:64827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64827)

- [`document\json\CreateFloatArray`](../../docs/core_catalog/bindings/document.lm2#L64846)

  **Форма вызова [`cJSON_CreateFloatArray`](../../docs/core_catalog/bindings/document.lm2#L64846):**

  ```lm2
  document\json\cjson\CreateFloatArray(input_numbers input_count)
  ```

  **Реализация C:** [cJSON.c:2646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2646)

  Источник: [cJSON.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:64839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64839)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_73a73a8a11767810).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:223 (cjson: cJSON_CreateFloatArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:64839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64839)

- [`document\json\CreateIntArray`](../../docs/core_catalog/bindings/document.lm2#L64860)

  Эти утилиты создают array элементов количества. Число parameter не может быть больше количества элементов в числовом array, иначе доступ к array будет за пределами границ.

  **Фрагмент исходного примера:**

  ```c

  /* Our matrix: */
  root = cJSON_CreateArray();
  for (i = 0; i < 3; i++)
  {
      cJSON_AddItemToArray(root, cJSON_CreateIntArray(numbers[i], 3));
  }

  /* cJSON_ReplaceItemInArray(root, 1, cJSON_CreateString("Replacement")); */

  if (print_preallocated(root) != 0) {
      cJSON_Delete(root);
      exit(EXIT_FAILURE);
  ```

  Лицензия примера — MIT.

  **Форма вызова [`cJSON_CreateIntArray`](../../docs/core_catalog/bindings/document.lm2#L64860):**

  ```lm2
  document\json\cjson\CreateIntArray(input_numbers input_count)
  ```

  **Реализация C:** [cJSON.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2606)

  Источник: [cJSON.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-220) · [Адаптер LMX: document.lm2:64851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64851) · [cJSON.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-222) · [Адаптер LMX: document.lm2:64851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64851)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_d868d9881e6c8bea).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:222 (cjson: cJSON_CreateIntArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-222) · [Адаптер LMX: document.lm2:64851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64851)

- [`document\json\CreateStringArray`](../../docs/core_catalog/bindings/document.lm2#L64792)

  **Фрагмент исходного примера:**

  ```c
      exit(EXIT_FAILURE);
  }
  cJSON_Delete(root);

  /* Our "days of the week" array: */
  root = cJSON_CreateStringArray(strings, 7);

  if (print_preallocated(root) != 0) {
      cJSON_Delete(root);
      exit(EXIT_FAILURE);
  }
  cJSON_Delete(root);

  ```

  Лицензия примера — MIT.

  **Форма вызова [`cJSON_CreateStringArray`](../../docs/core_catalog/bindings/document.lm2#L64792):**

  ```lm2
  document\json\cjson\CreateStringArray(input_strings input_count)
  ```

  **Реализация C:** [cJSON.c:2726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2726)

  Источник: [cJSON.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-225) · [Адаптер LMX: document.lm2:64785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64785) · [test.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-185)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_6a4825ad69241e2d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:225 (cjson: cJSON_CreateStringArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-225) · [Адаптер LMX: document.lm2:64785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64785)

- [`document\json\DeleteItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L65024)

  **Форма вызова [`cJSON_DeleteItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L65024):**

  ```lm2
  document\json\cjson\DeleteItemFromArray(input_array input_which)
  ```

  **Реализация C:** [cJSON.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2289)

  Источник: [cJSON.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:65018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65018)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_5516e9f341108c34).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:241 (cjson: cJSON_DeleteItemFromArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:65018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65018)

- [`document\json\DetachItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L65014)

  **Форма вызова [`cJSON_DetachItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L65014):**

  ```lm2
  document\json\cjson\DetachItemFromArray(input_array input_which)
  ```

  **Реализация C:** [cJSON.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2279)

  Источник: [cJSON.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-240) · [Адаптер LMX: document.lm2:65007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65007)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_96fd59068a047c58).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:240 (cjson: cJSON_DetachItemFromArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-240) · [Адаптер LMX: document.lm2:65007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65007)

- [`document\json\DetachItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L64873)

  Удалить/отсоединить элементы из array/object.

  **Форма вызова [`cJSON_DetachItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L64873):**

  ```lm2
  document\json\cjson\DetachItemViaPointer(input_parent input_item)
  ```

  **Реализация C:** [cJSON.c:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2243)

  Источник: [cJSON.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-238) · [Адаптер LMX: document.lm2:64865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64865) · [cJSON.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-239) · [Адаптер LMX: document.lm2:64865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64865)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c0efa9342246610d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:239 (cjson: cJSON_DetachItemViaPointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-239) · [Адаптер LMX: document.lm2:64865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64865)

- [`document\json\GetArrayItem`](../../docs/core_catalog/bindings/document.lm2#L65102)

  Получите номер элемента "index" из array "array". Возвращает NULL в случае неудачи.

  **Форма вызова [`cJSON_GetArrayItem`](../../docs/core_catalog/bindings/document.lm2#L65102):**

  ```lm2
  document\json\cjson\GetArrayItem(input_array input_index)
  ```

  **Реализация C:** [cJSON.c:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1926)

  Источник: [cJSON.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:65094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65094) · [cJSON.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:65094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65094)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_7ab11c51415909db).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:176 (cjson: cJSON_GetArrayItem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:65094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65094)

  <a id="scenario-data_json_array_total"></a>
  **Прочитать числовой массив JSON**

  Из документа получим массив цен и обойдём его элементы. Размер берём у самого массива, поэтому тот же цикл подходит для другого числа товаров.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  JsonArrayTotal:
      return: int
      run:
          []char:
              pricesJson := "{\"prices\":[12,18,7]}\0"
              pricesKey := "prices\0"
          @document\json\cjson\cJSON: root := document\json\Parse(@pricesJson[0])
          Standard\assert(root != 0)
          @document\json\cjson\cJSON: prices := document\json\GetObjectItemCaseSensitive(root, @pricesKey[0])
          Standard\assert(document\json\IsArray(prices))
          int: count := document\json\GetArraySize(prices)
          double: total := 0
          int: i := 0
          while: i < count
              total := total + document\json\GetNumberValue(document\json\GetArrayItem(prices, i))
              i := i + 1
          Standard\assert(count = 3 && total = 37)
          document\json\Delete(root)
          Standard\assert(count = 3 && total = 37)
          Standard\puts("prices: 3, total: 37")
          return: 0
  ```

  Сумма 12, 18 и 7 равна 37. Удаление корня освобождает также массив и его элементы; программа печатает prices: 3, total: 37.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_array_total.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_array_total.lm3&lang=ru&ref=main#line-1)

- [`document\json\GetArraySize`](../../docs/core_catalog/bindings/document.lm2#L65235)

  Возвращает количество элементов в array (или object).

  **Форма вызова [`cJSON_GetArraySize`](../../docs/core_catalog/bindings/document.lm2#L65235):**

  ```lm2
  document\json\cjson\GetArraySize(input_array)
  ```

  **Реализация C:** [cJSON.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1884)

  Источник: [cJSON.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:65229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65229) · [cJSON.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:65229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65229)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_7996a557560719f4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:174 (cjson: cJSON_GetArraySize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:65229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65229)

- [`document\json\InsertItemInArray`](../../docs/core_catalog/bindings/document.lm2#L65039)

  Обновить элементы array.

  **Форма вызова [`cJSON_InsertItemInArray`](../../docs/core_catalog/bindings/document.lm2#L65039):**

  ```lm2
  document\json\cjson\InsertItemInArray(input_array input_which input_newitem)
  ```

  **Реализация C:** [cJSON.c:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2319)

  Источник: [cJSON.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:65029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65029) · [cJSON.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:65029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65029)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0f91941d3da3dfc9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:248 (cjson: cJSON_InsertItemInArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:65029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65029)

- [`document\json\IsArray`](../../docs/core_catalog/bindings/document.lm2#L64450)

  **Форма вызова [`cJSON_IsArray`](../../docs/core_catalog/bindings/document.lm2#L64450):**

  ```lm2
  document\json\cjson\IsArray(input_item)
  ```

  **Реализация C:** [cJSON.c:3027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3027)

  Источник: [cJSON.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_40f72071b318024b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:196 (cjson: cJSON_IsArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

- [`document\json\ReplaceItemInArray`](../../docs/core_catalog/bindings/document.lm2#L65046)

  **Форма вызова [`cJSON_ReplaceItemInArray`](../../docs/core_catalog/bindings/document.lm2#L65046):**

  ```lm2
  document\json\cjson\ReplaceItemInArray(input_array input_which input_newitem)
  ```

  **Реализация C:** [cJSON.c:2402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2402)

  Источник: [cJSON.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:65029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65029)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_e8fcbd1498ab55f2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:250 (cjson: cJSON_ReplaceItemInArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:65029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65029)

- [`document\json\ReplaceItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L64585)

  **Форма вызова [`cJSON_ReplaceItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L64585):**

  ```lm2
  document\json\cjson\ReplaceItemViaPointer(input_parent input_item input_replacement)
  ```

  **Реализация C:** [cJSON.c:2353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2353)

  Источник: [cJSON.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:64577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64577)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_e6ef052750e8a8e5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:249 (cjson: cJSON_ReplaceItemViaPointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:64577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64577)

- [`document\json\array`](../../docs/core_catalog/bindings/document.lm2#L66210)

  array **

  **Форма вызова [`json_array`](../../docs/core_catalog/bindings/document.lm2#L66210):**

  ```lm2
  document\json\jansson\array()
  ```

  **Реализация C:** [value.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-433)

  Источник: [value.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-431) · [jansson.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:66204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_93fa6a62ecd0e15c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:96 (jansson: json_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:66204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)

- [`document\json\array_append`](../../docs/core_catalog/bindings/document.lm2#L66385)

  **Форма вызова [`json_array_append`](../../docs/core_catalog/bindings/document.lm2#L66385):**

  ```lm2
  document\json\jansson\array_append(input_array input_value)
  ```

  **Реализация в заголовке:** [jansson.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-303) · [Адаптер LMX: document.lm2:66379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66379)

  Источник: [jansson.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-303) · [Адаптер LMX: document.lm2:66379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66379)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_869cd83e6124370b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:303 (jansson: json_array_append)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-303) · [Адаптер LMX: document.lm2:66379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66379)

- [`document\json\array_append_new`](../../docs/core_catalog/bindings/document.lm2#L66391)

  **Форма вызова [`json_array_append_new`](../../docs/core_catalog/bindings/document.lm2#L66391):**

  ```lm2
  document\json\jansson\array_append_new(input_array input_value)
  ```

  **Реализация C:** [value.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-533)

  Источник: [jansson.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-293) · [Адаптер LMX: document.lm2:66379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66379)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_dcde2798940ca59e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:293 (jansson: json_array_append_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-293) · [Адаптер LMX: document.lm2:66379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66379)

- [`document\json\array_clear`](../../docs/core_catalog/bindings/document.lm2#L66375)

  **Форма вызова [`json_array_clear`](../../docs/core_catalog/bindings/document.lm2#L66375):**

  ```lm2
  document\json\jansson\array_clear(input_array)
  ```

  **Реализация C:** [value.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-607)

  Источник: [jansson.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:66370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66370)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_aaee72289201d4b0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:296 (jansson: json_array_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:66370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66370)

- [`document\json\array_extend`](../../docs/core_catalog/bindings/document.lm2#L66366)

  **Форма вызова [`json_array_extend`](../../docs/core_catalog/bindings/document.lm2#L66366):**

  ```lm2
  document\json\jansson\array_extend(input_array input_other)
  ```

  **Реализация C:** [value.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-622)

  Источник: [jansson.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-297) · [Адаптер LMX: document.lm2:66360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66360)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_3929a38ea37369b5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:297 (jansson: json_array_extend)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-297) · [Адаптер LMX: document.lm2:66360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66360)

- [`document\json\array_get`](../../docs/core_catalog/bindings/document.lm2#L65861)

  **Форма вызова [`json_array_get`](../../docs/core_catalog/bindings/document.lm2#L65861):**

  ```lm2
  document\json\jansson\array_get(input_array input_index)
  ```

  **Реализация C:** [value.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-468)

  Источник: [jansson.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-290) · [Адаптер LMX: document.lm2:65854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65854)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_0fdd7fd9f7c002e2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:290 (jansson: json_array_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-290) · [Адаптер LMX: document.lm2:65854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65854)

- [`document\json\array_insert`](../../docs/core_catalog/bindings/document.lm2#L66164)

  **Форма вызова [`json_array_insert`](../../docs/core_catalog/bindings/document.lm2#L66164):**

  ```lm2
  document\json\jansson\array_insert(input_array input_ind input_value)
  ```

  **Реализация в заголовке:** [jansson.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-307) · [Адаптер LMX: document.lm2:66155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66155)

  Источник: [jansson.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-307) · [Адаптер LMX: document.lm2:66155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66155)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e746b9dd76031947).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:307 (jansson: json_array_insert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-307) · [Адаптер LMX: document.lm2:66155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66155)

- [`document\json\array_insert_new`](../../docs/core_catalog/bindings/document.lm2#L66184)

  **Форма вызова [`json_array_insert_new`](../../docs/core_catalog/bindings/document.lm2#L66184):**

  ```lm2
  document\json\jansson\array_insert_new(input_array input_index input_value)
  ```

  **Реализация C:** [value.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-556)

  Источник: [jansson.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:66175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66175)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_91fadc09aa8bb619).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:294 (jansson: json_array_insert_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:66175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66175)

- [`document\json\array_remove`](../../docs/core_catalog/bindings/document.lm2#L66150)

  **Форма вызова [`json_array_remove`](../../docs/core_catalog/bindings/document.lm2#L66150):**

  ```lm2
  document\json\jansson\array_remove(input_array input_index)
  ```

  **Реализация C:** [value.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-586)

  Источник: [jansson.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-295) · [Адаптер LMX: document.lm2:66143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66143)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_d40ab37dd578ba11).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:295 (jansson: json_array_remove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-295) · [Адаптер LMX: document.lm2:66143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66143)

- [`document\json\array_set`](../../docs/core_catalog/bindings/document.lm2#L66171)

  **Форма вызова [`json_array_set`](../../docs/core_catalog/bindings/document.lm2#L66171):**

  ```lm2
  document\json\jansson\array_set(input_array input_ind input_value)
  ```

  **Реализация в заголовке:** [jansson.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:66155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66155)

  Источник: [jansson.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:66155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66155)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_eb6cf46792a72f6e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:299 (jansson: json_array_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:66155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66155)

- [`document\json\array_set_new`](../../docs/core_catalog/bindings/document.lm2#L66191)

  **Форма вызова [`json_array_set_new`](../../docs/core_catalog/bindings/document.lm2#L66191):**

  ```lm2
  document\json\jansson\array_set_new(input_array input_index input_value)
  ```

  **Реализация C:** [value.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-480)

  Источник: [jansson.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:66175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66175)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_013046d98d4bfcf6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:292 (jansson: json_array_set_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:66175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66175)

- [`document\json\array_size`](../../docs/core_catalog/bindings/document.lm2#L66280)

  **Форма вызова [`json_array_size`](../../docs/core_catalog/bindings/document.lm2#L66280):**

  ```lm2
  document\json\jansson\array_size(input_array)
  ```

  <a id="worked-capi_304891d655ed20f0"></a>
  **Пример на LMX · `json_array_size`**

  Сравним результат `array_size` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := document\json\jansson\array_size(array)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [value.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-461)

  Источник: [jansson.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-289) · [Адаптер LMX: document.lm2:66275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66275)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_304891d655ed20f0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:289 (jansson: json_array_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-289) · [Адаптер LMX: document.lm2:66275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66275)

<a id="example-capi_7996a557560719f4"></a>
### Пример на LMX · `cJSON_GetArraySize`

Разберём JSON `[1,2,3]` и убедимся, что получен массив. Найдём индекс последнего элемента, считая с нуля.

```lm2
LastItemIndex:
    const: @document\json\cjson\cJSON: items
    return: int
    run:
        int: length := document\json\cjson\GetArraySize(items)
        return: length - 1
```

В массиве три элемента, поэтому последний индекс равен 2. Для пустого массива метод возвращает −1.

[`cJSON_GetArraySize`](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_7996a557560719f4) · [Исходные данные](../../docs/core_catalog/bindings/systems_cjson.help.lm2#L58) · [Проверка вызова](../../docs/core_catalog/bindings/systems_cjson.help.lm2#L72)

**Практические примеры**

- [Прочитать числовой массив JSON](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#scenario-data_json_array_total)
- [Собрать JSON и прочитать его обратно](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#scenario-data_json_build_roundtrip)
- [Применить изменения JSON Patch](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#scenario-data_json_patch)

<a id="purpose-values"></a>
## Значения и типы

JSON различает числа, строки, логические значения и null. Для чтения сначала проверяют тип; строковая длина относится к данным строки, а не к её записи с кавычками.

| Аргументы | Назначение и использование |
| --- | --- |
| `value`, `item`, `object`, `json` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `string`, `key` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `len`, `sort`, `integer`, `real`, `number`, `boolean`, `valuestring` | Скалярное значение, исходный текст или массив значений для создания JSON. Sort в NCJ обозначает разновидность JSON-узла. |

- [`document\json\NCJaddstring`](../../docs/core_catalog/bindings/document.lm2#L66880)

  Добавьте atomic значение к object array или dict.

  **Форма вызова [`NCJaddstring`](../../docs/core_catalog/bindings/document.lm2#L66880):**

  ```lm2
  document\json\netcdf\NCJaddstring(input_json input_sort input_s)
  ```

  **Реализация C:** [ncjson.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-957)

  Источник: [ncjson.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:66870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66870) · [ncjson.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:66870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66870)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e35390824b54e6ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJappendstring`](../../docs/core_catalog/bindings/document.lm2#L66894)

  Добавьте строковое значение в object array или dict.

  **Форма вызова [`NCJappendstring`](../../docs/core_catalog/bindings/document.lm2#L66894):**

  ```lm2
  document\json\netcdf\NCJappendstring(input_object input_sort input_s)
  ```

  **Реализация C:** [ncjson.c:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1071)

  Источник: [ncjson.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1069) · [ncjson.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:66884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66884)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7068552461a41a37).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJinsertstring`](../../docs/core_catalog/bindings/document.lm2#L66821)

  Вставьте пару ключ-значение в object dict. ключ и значение будут скопированы

  **Форма вызова [`NCJinsertstring`](../../docs/core_catalog/bindings/document.lm2#L66821):**

  ```lm2
  document\json\netcdf\NCJinsertstring(input_object input_key input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вставьте пару ключ-значение в object dict. ключ будет передан по стрдупу

  </details>

  **Реализация C:** [ncjson.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1016)

  Источник: [ncjson.c:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1014) · [ncjson.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:66812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66812)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9e6b722a66fac293).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJnewstring`](../../docs/core_catalog/bindings/document.lm2#L66777)

  Создать новый object json с заданным строковым содержимым.

  **Форма вызова [`NCJnewstring`](../../docs/core_catalog/bindings/document.lm2#L66777):**

  ```lm2
  document\json\netcdf\NCJnewstring(input_sort input_value input_jsonp)
  ```

  **Реализация C:** [ncjson.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-599)

  Источник: [ncjson.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:66767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66767) · [ncjson.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:66767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66767)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4839f8bbb92435c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJnewstringn`](../../docs/core_catalog/bindings/document.lm2#L66807)

  Создайте новый object json с заданным содержимым подсчитанной string.

  **Форма вызова [`NCJnewstringn`](../../docs/core_catalog/bindings/document.lm2#L66807):**

  ```lm2
  document\json\netcdf\NCJnewstringn(input_sort input_len input_value input_jsonp)
  ```

  **Реализация C:** [ncjson.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-605)

  Источник: [ncjson.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:66795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66795) · [ncjson.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:66795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66795)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7f3f63a2957bff6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\CreateBool`](../../docs/core_catalog/bindings/document.lm2#L64395)

  **Форма вызова [`cJSON_CreateBool`](../../docs/core_catalog/bindings/document.lm2#L64395):**

  ```lm2
  document\json\cjson\CreateBool(input_boolean)
  ```

  **Реализация C:** [cJSON.c:2479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2479)

  Источник: [cJSON.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:64390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64390)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0ec1f23e77ce61c8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:204 (cjson: cJSON_CreateBool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:64390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64390)

- [`document\json\CreateFalse`](../../docs/core_catalog/bindings/document.lm2#L65148)

  **Форма вызова [`cJSON_CreateFalse`](../../docs/core_catalog/bindings/document.lm2#L65148):**

  ```lm2
  document\json\cjson\CreateFalse()
  ```

  **Реализация C:** [cJSON.c:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2468)

  Источник: [cJSON.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:65138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65138)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_8d882cbd2e36b344).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:203 (cjson: cJSON_CreateFalse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:65138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65138)

- [`document\json\CreateNull`](../../docs/core_catalog/bindings/document.lm2#L65154)

  Эти вызовы создают элемент cJSON соответствующего type.

  **Форма вызова [`cJSON_CreateNull`](../../docs/core_catalog/bindings/document.lm2#L65154):**

  ```lm2
  document\json\cjson\CreateNull()
  ```

  **Реализация C:** [cJSON.c:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2446)

  Источник: [cJSON.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:65138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65138) · [cJSON.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:65138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65138)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_55eb6cb3082f6b16).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:201 (cjson: cJSON_CreateNull)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:65138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65138)

- [`document\json\CreateNumber`](../../docs/core_catalog/bindings/document.lm2#L64572)

  **Форма вызова [`cJSON_CreateNumber`](../../docs/core_catalog/bindings/document.lm2#L64572):**

  ```lm2
  document\json\cjson\CreateNumber(input_num)
  ```

  **Реализация C:** [cJSON.c:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2490)

  Источник: [cJSON.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:64567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64567)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_72fec9bea70cfa89).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:205 (cjson: cJSON_CreateNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:64567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64567)

- [`document\json\CreateString`](../../docs/core_catalog/bindings/document.lm2#L64546)

  **Фрагмент исходного примера:**

  ```c

  /* Here we construct some JSON standards, from the JSON site. */

  /* Our "Video" datatype: */
  root = cJSON_CreateObject();
  cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
  cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
  cJSON_AddStringToObject(fmt, "type", "rect");
  cJSON_AddNumberToObject(fmt, "width", 1920);
  cJSON_AddNumberToObject(fmt, "height", 1080);
  cJSON_AddFalseToObject (fmt, "interlace");
  cJSON_AddNumberToObject(fmt, "frame rate", 24);

  ```

  Лицензия примера — MIT.

  **Форма вызова [`cJSON_CreateString`](../../docs/core_catalog/bindings/document.lm2#L64546):**

  ```lm2
  document\json\cjson\CreateString(input_string)
  ```

  **Реализация C:** [cJSON.c:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2516)

  Источник: [cJSON.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:64541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64541) · [test.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0896bc4d15671f96).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:206 (cjson: cJSON_CreateString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:64541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64541)

- [`document\json\CreateStringReference`](../../docs/core_catalog/bindings/document.lm2#L64552)

  Создайте string, в которой string значений ссылается на string, чтобы она не была освобождена cJSON_Delete.

  **Форма вызова [`cJSON_CreateStringReference`](../../docs/core_catalog/bindings/document.lm2#L64552):**

  ```lm2
  document\json\cjson\CreateStringReference(input_string)
  ```

  **Реализация C:** [cJSON.c:2533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2533)

  Источник: [cJSON.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:64541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64541) · [cJSON.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:64541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64541)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_572f2d4478e81705).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:214 (cjson: cJSON_CreateStringReference)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:64541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64541)

- [`document\json\CreateTrue`](../../docs/core_catalog/bindings/document.lm2#L65164)

  **Форма вызова [`cJSON_CreateTrue`](../../docs/core_catalog/bindings/document.lm2#L65164):**

  ```lm2
  document\json\cjson\CreateTrue()
  ```

  **Реализация C:** [cJSON.c:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2457)

  Источник: [cJSON.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:65138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65138)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c22f956b8c477581).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:202 (cjson: cJSON_CreateTrue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:65138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65138)

- [`document\json\GetNumberValue`](../../docs/core_catalog/bindings/document.lm2#L64505)

  **Форма вызова [`cJSON_GetNumberValue`](../../docs/core_catalog/bindings/document.lm2#L64505):**

  ```lm2
  document\json\cjson\GetNumberValue(input_item)
  ```

  <a id="worked-capi_298964f847a81abd"></a>
  **Пример на LMX · `cJSON_GetNumberValue`**

  В числовом узле item хранится цена 12,5. Найдём стоимость трёх штук.

  ```lm2
  double: unitPrice := document\json\cjson\GetNumberValue(item), total := 3.0 * unitPrice
  ```

  Получим 37,5. Тип узла проверяют до расчёта, поскольку для другого типа функция возвращает NaN.

  **Реализация C:** [cJSON.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-109)

  Источник: [cJSON.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:64500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64500)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_298964f847a81abd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:186 (cjson: cJSON_GetNumberValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:64500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64500)

- [`document\json\GetStringValue`](../../docs/core_catalog/bindings/document.lm2#L64515)

  Проверьте type элемента и верните его значение

  **Форма вызова [`cJSON_GetStringValue`](../../docs/core_catalog/bindings/document.lm2#L64515):**

  ```lm2
  document\json\cjson\GetStringValue(input_item)
  ```

  **Реализация C:** [cJSON.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-99)

  Источник: [cJSON.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-184) · [Адаптер LMX: document.lm2:64509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64509) · [cJSON.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:64509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64509)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_262fa54ff6113e0d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:185 (cjson: cJSON_GetStringValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:64509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64509)

- [`document\json\IsBool`](../../docs/core_catalog/bindings/document.lm2#L64455)

  **Форма вызова [`cJSON_IsBool`](../../docs/core_catalog/bindings/document.lm2#L64455):**

  ```lm2
  document\json\cjson\IsBool(input_item)
  ```

  **Реализация C:** [cJSON.c:2988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2988)

  Источник: [cJSON.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_6a0ddea37a20d74e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:192 (cjson: cJSON_IsBool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

- [`document\json\IsFalse`](../../docs/core_catalog/bindings/document.lm2#L64460)

  **Форма вызова [`cJSON_IsFalse`](../../docs/core_catalog/bindings/document.lm2#L64460):**

  ```lm2
  document\json\cjson\IsFalse(input_item)
  ```

  **Реализация C:** [cJSON.c:2967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2967)

  Источник: [cJSON.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-190) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c571cb2e33aa3ded).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:190 (cjson: cJSON_IsFalse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-190) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

- [`document\json\IsInvalid`](../../docs/core_catalog/bindings/document.lm2#L64466)

  Эти function проверяют type элемента.

  **Форма вызова [`cJSON_IsInvalid`](../../docs/core_catalog/bindings/document.lm2#L64466):**

  ```lm2
  document\json\cjson\IsInvalid(input_item)
  ```

  **Реализация C:** [cJSON.c:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2957)

  Источник: [cJSON.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445) · [cJSON.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_f6edb7b8f71c3b58).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:189 (cjson: cJSON_IsInvalid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

- [`document\json\IsNull`](../../docs/core_catalog/bindings/document.lm2#L64471)

  **Форма вызова [`cJSON_IsNull`](../../docs/core_catalog/bindings/document.lm2#L64471):**

  ```lm2
  document\json\cjson\IsNull(input_item)
  ```

  **Реализация C:** [cJSON.c:2997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2997)

  Источник: [cJSON.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_947bbfc53ed53b1c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:193 (cjson: cJSON_IsNull)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

- [`document\json\IsNumber`](../../docs/core_catalog/bindings/document.lm2#L64476)

  **Форма вызова [`cJSON_IsNumber`](../../docs/core_catalog/bindings/document.lm2#L64476):**

  ```lm2
  document\json\cjson\IsNumber(input_item)
  ```

  **Реализация C:** [cJSON.c:3007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3007)

  Источник: [cJSON.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_b9de74b4c3d2ce70).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:194 (cjson: cJSON_IsNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

- [`document\json\IsRaw`](../../docs/core_catalog/bindings/document.lm2#L64486)

  **Форма вызова [`cJSON_IsRaw`](../../docs/core_catalog/bindings/document.lm2#L64486):**

  ```lm2
  document\json\cjson\IsRaw(input_item)
  ```

  **Реализация C:** [cJSON.c:3047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3047)

  Источник: [cJSON.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_3c12740fda6d7661).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:198 (cjson: cJSON_IsRaw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

- [`document\json\IsString`](../../docs/core_catalog/bindings/document.lm2#L64491)

  **Форма вызова [`cJSON_IsString`](../../docs/core_catalog/bindings/document.lm2#L64491):**

  ```lm2
  document\json\cjson\IsString(input_item)
  ```

  **Реализация C:** [cJSON.c:3017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3017)

  Источник: [cJSON.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_cfea6d78c22a84c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:195 (cjson: cJSON_IsString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

- [`document\json\IsTrue`](../../docs/core_catalog/bindings/document.lm2#L64496)

  **Форма вызова [`cJSON_IsTrue`](../../docs/core_catalog/bindings/document.lm2#L64496):**

  ```lm2
  document\json\cjson\IsTrue(input_item)
  ```

  **Реализация C:** [cJSON.c:2977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2977)

  Источник: [cJSON.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_451fad2f91a06a8f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:191 (cjson: cJSON_IsTrue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:64445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64445)

- [`document\json\SetNumberHelper`](../../docs/core_catalog/bindings/document.lm2#L65002)

  помощник для макроса cJSON_SetNumberValue

  **Форма вызова [`cJSON_SetNumberHelper`](../../docs/core_catalog/bindings/document.lm2#L65002):**

  ```lm2
  document\json\cjson\SetNumberHelper(input_object input_number)
  ```

  **Реализация C:** [cJSON.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-411)

  Источник: [cJSON.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-282) · [Адаптер LMX: document.lm2:64994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64994) · [cJSON.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:64994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64994)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_64fd9ff7160b37f2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:283 (cjson: cJSON_SetNumberHelper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:64994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64994)

- [`document\json\SetValuestring`](../../docs/core_catalog/bindings/document.lm2#L64938)

  Измените строку значений object cJSON_String, вступает в силу только в том случае, если type object — cJSON_String.

  **Форма вызова [`cJSON_SetValuestring`](../../docs/core_catalog/bindings/document.lm2#L64938):**

  ```lm2
  document\json\cjson\SetValuestring(input_object input_valuestring)
  ```

  **Реализация C:** [cJSON.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-430)

  Источник: [cJSON.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:64930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64930) · [cJSON.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-286) · [Адаптер LMX: document.lm2:64930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64930)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_e0fcbbfe16a474bd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:286 (cjson: cJSON_SetValuestring)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-286) · [Адаптер LMX: document.lm2:64930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64930)

- [`document\json\false`](../../docs/core_catalog/bindings/document.lm2#L66215)

  **Форма вызова [`json_false`](../../docs/core_catalog/bindings/document.lm2#L66215):**

  ```lm2
  document\json\jansson\false()
  ```

  **Реализация C:** [value.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-981)

  Источник: [jansson.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:66204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e8a81c1c0eb2c33b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:104 (jansson: json_false)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:66204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)

- [`document\json\integer`](../../docs/core_catalog/bindings/document.lm2#L65555)

  integer **

  **Форма вызова [`json_integer`](../../docs/core_catalog/bindings/document.lm2#L65555):**

  ```lm2
  document\json\jansson\integer(input_value)
  ```

  **Реализация C:** [value.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-884)

  Источник: [value.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-882) · [jansson.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:65549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65549)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a7cffc64e44397ab).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:101 (jansson: json_integer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:65549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65549)

- [`document\json\integer_set`](../../docs/core_catalog/bindings/document.lm2#L66087)

  **Форма вызова [`json_integer_set`](../../docs/core_catalog/bindings/document.lm2#L66087):**

  ```lm2
  document\json\jansson\integer_set(input_integer input_value)
  ```

  **Реализация C:** [value.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-901)

  Источник: [jansson.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-321) · [Адаптер LMX: document.lm2:66080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66080)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_3f0516e89a24bbe6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:321 (jansson: json_integer_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-321) · [Адаптер LMX: document.lm2:66080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66080)

- [`document\json\integer_value`](../../docs/core_catalog/bindings/document.lm2#L66289)

  **Форма вызова [`json_integer_value`](../../docs/core_catalog/bindings/document.lm2#L66289):**

  ```lm2
  document\json\jansson\integer_value(input_integer)
  ```

  **Реализация C:** [value.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-894)

  Источник: [jansson.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:66284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66284)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a25c15bc972eb10a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:313 (jansson: json_integer_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:66284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66284)

- [`document\json\null`](../../docs/core_catalog/bindings/document.lm2#L66220)

  **Форма вызова [`json_null`](../../docs/core_catalog/bindings/document.lm2#L66220):**

  ```lm2
  document\json\jansson\null()
  ```

  **Реализация C:** [value.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-986)

  Источник: [jansson.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:66204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_d45d771b27ee3a11).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:106 (jansson: json_null)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:66204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)

- [`document\json\number_value`](../../docs/core_catalog/bindings/document.lm2#L66299)

  номер **

  **Форма вызова [`json_number_value`](../../docs/core_catalog/bindings/document.lm2#L66299):**

  ```lm2
  document\json\jansson\number_value(input_json)
  ```

  **Реализация C:** [value.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-965)

  Источник: [value.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-963) · [jansson.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:66293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66293)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_d3554a9c0c990f82).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:315 (jansson: json_number_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:66293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66293)

- [`document\json\real`](../../docs/core_catalog/bindings/document.lm2#L65472)

  настоящий **

  **Форма вызова [`json_real`](../../docs/core_catalog/bindings/document.lm2#L65472):**

  ```lm2
  document\json\jansson\real(input_value)
  ```

  **Реализация C:** [value.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-922)

  Источник: [value.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-920) · [jansson.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:65466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65466)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e4e86c2173006d3f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:102 (jansson: json_real)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:65466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65466)

- [`document\json\real_set`](../../docs/core_catalog/bindings/document.lm2#L66075)

  **Форма вызова [`json_real_set`](../../docs/core_catalog/bindings/document.lm2#L66075):**

  ```lm2
  document\json\jansson\real_set(input_real input_value)
  ```

  **Реализация C:** [value.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-944)

  Источник: [jansson.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:66068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66068)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_9c55e11a69a4709e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:322 (jansson: json_real_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:66068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66068)

- [`document\json\real_value`](../../docs/core_catalog/bindings/document.lm2#L66317)

  **Форма вызова [`json_real_value`](../../docs/core_catalog/bindings/document.lm2#L66317):**

  ```lm2
  document\json\jansson\real_value(input_real)
  ```

  **Реализация C:** [value.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-937)

  Источник: [jansson.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:66312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66312)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_ddeb70d6e46238df).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:314 (jansson: json_real_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:66312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66312)

- [`document\json\string`](../../docs/core_catalog/bindings/document.lm2#L65456)

  **Форма вызова [`json_string`](../../docs/core_catalog/bindings/document.lm2#L65456):**

  ```lm2
  document\json\jansson\string(input_value)
  ```

  **Реализация C:** [value.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-751)

  Источник: [jansson.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:65451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65451)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a7e78d2668b00673).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:97 (jansson: json_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:65451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65451)

- [`document\json\string_length`](../../docs/core_catalog/bindings/document.lm2#L66335)

  **Форма вызова [`json_string_length`](../../docs/core_catalog/bindings/document.lm2#L66335):**

  ```lm2
  document\json\jansson\string_length(input_string)
  ```

  **Реализация C:** [value.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-772)

  Источник: [jansson.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:66330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66330)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_096d9072c0f40e04).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:312 (jansson: json_string_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:66330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66330)

- [`document\json\string_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65461)

  **Форма вызова [`json_string_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65461):**

  ```lm2
  document\json\jansson\string_nocheck(input_value)
  ```

  **Реализация C:** [value.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-735)

  Источник: [jansson.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:65451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65451)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_8731e3f85109456f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:99 (jansson: json_string_nocheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:65451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65451)

- [`document\json\string_set`](../../docs/core_catalog/bindings/document.lm2#L65948)

  **Форма вызова [`json_string_set`](../../docs/core_catalog/bindings/document.lm2#L65948):**

  ```lm2
  document\json\jansson\string_set(input_string input_value)
  ```

  **Реализация C:** [value.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-805)

  Источник: [jansson.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-317) · [Адаптер LMX: document.lm2:65941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65941)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_674aba17385188a5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:317 (jansson: json_string_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-317) · [Адаптер LMX: document.lm2:65941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65941)

- [`document\json\string_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65954)

  **Форма вызова [`json_string_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65954):**

  ```lm2
  document\json\jansson\string_set_nocheck(input_string input_value)
  ```

  **Реализация C:** [value.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-779)

  Источник: [jansson.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-319) · [Адаптер LMX: document.lm2:65941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65941)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e93ebcd9c60f22c9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:319 (jansson: json_string_set_nocheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-319) · [Адаптер LMX: document.lm2:65941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65941)

- [`document\json\string_setn`](../../docs/core_catalog/bindings/document.lm2#L66016)

  **Форма вызова [`json_string_setn`](../../docs/core_catalog/bindings/document.lm2#L66016):**

  ```lm2
  document\json\jansson\string_setn(input_string input_value input_len)
  ```

  **Реализация C:** [value.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-812)

  Источник: [jansson.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:66007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66007)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_dfce0d50b6d9b57d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:318 (jansson: json_string_setn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:66007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66007)

- [`document\json\string_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L66023)

  **Форма вызова [`json_string_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L66023):**

  ```lm2
  document\json\jansson\string_setn_nocheck(input_string input_value input_len)
  ```

  **Реализация C:** [value.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-786)

  Источник: [jansson.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-320) · [Адаптер LMX: document.lm2:66007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66007)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_8d5ae43ddf530b53).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:320 (jansson: json_string_setn_nocheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-320) · [Адаптер LMX: document.lm2:66007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66007)

- [`document\json\string_value`](../../docs/core_catalog/bindings/document.lm2#L66326)

  **Форма вызова [`json_string_value`](../../docs/core_catalog/bindings/document.lm2#L66326):**

  ```lm2
  document\json\jansson\string_value(input_string)
  ```

  **Реализация C:** [value.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-765)

  Источник: [jansson.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-311) · [Адаптер LMX: document.lm2:66321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66321)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_109b988686584608).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:311 (jansson: json_string_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-311) · [Адаптер LMX: document.lm2:66321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66321)

- [`document\json\stringn`](../../docs/core_catalog/bindings/document.lm2#L65615)

  **Форма вызова [`json_stringn`](../../docs/core_catalog/bindings/document.lm2#L65615):**

  ```lm2
  document\json\jansson\stringn(input_value input_len)
  ```

  **Реализация C:** [value.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-758)

  Источник: [jansson.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:65608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65608)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a64763c3bd53caa7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:98 (jansson: json_stringn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:65608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65608)

- [`document\json\stringn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65621)

  **Форма вызова [`json_stringn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65621):**

  ```lm2
  document\json\jansson\stringn_nocheck(input_value input_len)
  ```

  **Реализация C:** [value.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-742)

  Источник: [jansson.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:65608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65608)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_0a007480efc1010f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:100 (jansson: json_stringn_nocheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:65608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65608)

- [`document\json\true`](../../docs/core_catalog/bindings/document.lm2#L66232)

  простые значения **

  **Форма вызова [`json_true`](../../docs/core_catalog/bindings/document.lm2#L66232):**

  ```lm2
  document\json\jansson\true()
  ```

  **Реализация C:** [value.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-976)

  Источник: [value.c:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-974) · [jansson.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:66204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_6226aa7f87b4e3c0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:103 (jansson: json_true)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:66204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)

<a id="purpose-serialization"></a>
## Сериализация и запись JSON

Сериализация преобразует дерево в текст JSON. Результат может быть новым буфером, записью в предоставленный буфер или последовательностью вызовов обработчика вывода.

| Аргументы | Назначение и использование |
| --- | --- |
| `json`, `item`, `object`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `key` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `flags`, `fmt`, `buffer`, `output`, `length`, `prebuffer`, `format`, `callback` | Режим разбора/вывода, диагностическая ошибка и текстовый буфер либо callback. Jansson callback получает пользовательское data; output/textp получает выделенный текст там, где это предусмотрено. |

- [`document\json\NCJdump`](../../docs/core_catalog/bindings/document.lm2#L66997)

  дамп object NCjson* в выходной файл

  **Форма вызова [`NCJdump`](../../docs/core_catalog/bindings/document.lm2#L66997):**

  ```lm2
  document\json\netcdf\NCJdump(input_json input_flags input_arg3)
  ```

  **Реализация C:** [ncjson.c:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1301)

  Источник: [ncjson.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:66986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66986) · [ncjson.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:66986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_73f88ac109857adb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJoverwrite`](../../docs/core_catalog/bindings/document.lm2#L66865)

  Перезаписать пару ключ-значение в object dict. Действуйте как NCJinsert, если ключ не найден.

  **Форма вызова [`NCJoverwrite`](../../docs/core_catalog/bindings/document.lm2#L66865):**

  ```lm2
  document\json\netcdf\NCJoverwrite(input_object input_key input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перезаписать пару ключ-значение в object dict.
  Если ключ не существует, действуйте как NCJinsert().

  </details>

  **Реализация C:** [ncjson.c:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1108)

  Источник: [ncjson.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1104) · [ncjson.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:66855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66855)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e847800ca78f9c91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\Print`](../../docs/core_catalog/bindings/document.lm2#L65260)

  Преобразуйте объект cJSON в текст для передачи/хранения.

  **Фрагмент исходного примера:**

  ```c
  char *buf_fail = NULL;
  size_t len = 0;
  size_t len_fail = 0;

  /* formatted print */
  out = cJSON_Print(root);

  /* create buffer to succeed */
  /* the extra 5 bytes are because of inaccuracies when reserving memory */
  len = strlen(out) + 5;
  buf = (char*)malloc(len);
  if (buf == NULL)
  {
  ```

  Лицензия примера — MIT.

  **Форма вызова [`cJSON_Print`](../../docs/core_catalog/bindings/document.lm2#L65260):**

  ```lm2
  document\json\cjson\Print(input_item)
  ```

  <a id="worked-capi_daa1ad85f1c3d335"></a>
  **Пример на LMX · `cJSON_Print`**

  Сохраним адрес, возвращённый `Print`, и проверим его перед обращением к данным.

  ```lm2
  @char: address := document\json\cjson\Print(item)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [cJSON.c:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1302)

  Источник: [cJSON.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:65254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65254) · [cJSON.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-162) · [Адаптер LMX: document.lm2:65254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65254)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_daa1ad85f1c3d335).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:162 (cjson: cJSON_Print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-162) · [Адаптер LMX: document.lm2:65254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65254)

- [`document\json\PrintBuffered`](../../docs/core_catalog/bindings/document.lm2#L65118)

  Преобразуйте объект cJSON в текст, используя стратегию буферизации. prebuffer — это предположение об окончательном размере. хорошее угадывание уменьшает перераспределение. fmt=0 дает неформатированное значение, =1 дает отформатированное

  **Форма вызова [`cJSON_PrintBuffered`](../../docs/core_catalog/bindings/document.lm2#L65118):**

  ```lm2
  document\json\cjson\PrintBuffered(input_item input_prebuffer input_fmt)
  ```

  **Реализация C:** [cJSON.c:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1312)

  Источник: [cJSON.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:65107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65107) · [cJSON.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:65107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65107)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_637eec934817bced).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:166 (cjson: cJSON_PrintBuffered)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:65107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65107)

- [`document\json\PrintPreallocated`](../../docs/core_catalog/bindings/document.lm2#L65064)

  примечание: cJSON не всегда дает 100% точную оценку объема memory, который он будет использовать, поэтому в целях безопасности выделяйте 5 byte больше, чем вам действительно нужно.

  **Фрагмент исходного примера:**

  ```c
      printf("Failed to allocate memory.\n");
      exit(1);
  }

  /* Print to buffer */
  if (!cJSON_PrintPreallocated(root, buf, (int)len, 1)) {
      printf("cJSON_PrintPreallocated failed!\n");
      if (strcmp(out, buf) != 0) {
          printf("cJSON_PrintPreallocated not the same as cJSON_Print!\n");
          printf("cJSON_Print result:\n%s\n", out);
          printf("cJSON_PrintPreallocated result:\n%s\n", buf);
      }
      free(out);
  ```

  Лицензия примера — MIT.

  **Форма вызова [`cJSON_PrintPreallocated`](../../docs/core_catalog/bindings/document.lm2#L65064):**

  ```lm2
  document\json\cjson\PrintPreallocated(input_item input_buffer input_length input_format)
  ```

  **Реализация C:** [cJSON.c:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1343)

  Источник: [cJSON.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:65051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65051) · [cJSON.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-169) · [Адаптер LMX: document.lm2:65051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65051)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_f95daf60173b78e0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:169 (cjson: cJSON_PrintPreallocated)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-169) · [Адаптер LMX: document.lm2:65051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65051)

- [`document\json\PrintUnformatted`](../../docs/core_catalog/bindings/document.lm2#L65266)

  Преобразуйте объект cJSON в текст для передачи/хранения без какого-либо форматирования.

  **Форма вызова [`cJSON_PrintUnformatted`](../../docs/core_catalog/bindings/document.lm2#L65266):**

  ```lm2
  document\json\cjson\PrintUnformatted(input_item)
  ```

  **Реализация C:** [cJSON.c:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1307)

  Источник: [cJSON.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:65254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65254) · [cJSON.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-164) · [Адаптер LMX: document.lm2:65254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65254)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_7a063f6659c8e1d6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:164 (cjson: cJSON_PrintUnformatted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-164) · [Адаптер LMX: document.lm2:65254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65254)

  <a id="scenario-data_json_build_roundtrip"></a>
  **Собрать JSON и прочитать его обратно**

  Создадим объект из отдельных полей и преобразуем его в строку. Кавычки внутри имени библиотека экранирует сама; повторный разбор позволяет сравнить полученное дерево с исходным.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  JsonBuildRoundtrip:
      return: int
      run:
          []char:
              nameKey := "name\0"
              personName := "Ada \"L.\"\0"
              tasksKey := "tasks\0"
          @document\json\cjson\cJSON: root := document\json\CreateObject()
          Standard\assert(root != 0)
          Standard\assert(document\json\AddStringToObject(root, @nameKey[0], @personName[0]) != 0)
          Standard\assert(document\json\AddNumberToObject(root, @tasksKey[0], 3) != 0)
          @char: encoded := document\json\PrintUnformatted(root)
          Standard\assert(encoded != 0)
          Standard\assert(Standard\strcmp(encoded, "{\"name\":\"Ada \\\"L.\\\"\",\"tasks\":3}") = 0)
          @document\json\cjson\cJSON: restored := document\json\Parse(encoded)
          Standard\assert(restored != 0 && document\json\Compare(root, restored, 1))
          Standard\puts(encoded)
          document\json\Delete(restored)
          document\json\free(encoded)
          document\json\Delete(root)
          return: 0
  ```

  Оба дерева совпадают. Строка и деревья имеют отдельное владение, поэтому после вывода освобождаем каждое из них.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_build_roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_build_roundtrip.lm3&lang=ru&ref=main#line-1)

- [`document\json\dump_callback`](../../docs/core_catalog/bindings/document.lm2#L65820)

  **Форма вызова [`json_dump_callback`](../../docs/core_catalog/bindings/document.lm2#L65820):**

  ```lm2
  document\json\jansson\dump_callback(input_json input_callback input_data input_flags)
  ```

  **Реализация C:** [dump.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-483)

  Источник: [jansson.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-399) · [Адаптер LMX: document.lm2:65808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65808)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_af4b923613ae09d9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:399 (jansson: json_dump_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-399) · [Адаптер LMX: document.lm2:65808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65808)

- [`document\json\dump_file`](../../docs/core_catalog/bindings/document.lm2#L65776)

  **Форма вызова [`json_dump_file`](../../docs/core_catalog/bindings/document.lm2#L65776):**

  ```lm2
  document\json\jansson\dump_file(input_json input_path input_flags)
  ```

  **Реализация C:** [dump.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-468)

  Источник: [jansson.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-398) · [Адаптер LMX: document.lm2:65767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65767)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_ef98f85adcfbd30b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:398 (jansson: json_dump_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-398) · [Адаптер LMX: document.lm2:65767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65767)

- [`document\json\dumpb`](../../docs/core_catalog/bindings/document.lm2#L65849)

  **Форма вызова [`json_dumpb`](../../docs/core_catalog/bindings/document.lm2#L65849):**

  ```lm2
  document\json\jansson\dumpb(input_json input_buffer input_size input_flags)
  ```

  **Реализация C:** [dump.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-451)

  Источник: [jansson.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-395) · [Адаптер LMX: document.lm2:65839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65839)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_1a40d491e65c96a6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:395 (jansson: json_dumpb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-395) · [Адаптер LMX: document.lm2:65839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65839)

- [`document\json\dumpf`](../../docs/core_catalog/bindings/document.lm2#L65834)

  **Форма вызова [`json_dumpf`](../../docs/core_catalog/bindings/document.lm2#L65834):**

  ```lm2
  document\json\jansson\dumpf(input_json input_output input_flags)
  ```

  **Реализация C:** [dump.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-460)

  Источник: [jansson.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-396) · [Адаптер LMX: document.lm2:65825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65825)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_1fde950fe44ebfe5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:396 (jansson: json_dumpf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-396) · [Адаптер LMX: document.lm2:65825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65825)

- [`document\json\dumpfd`](../../docs/core_catalog/bindings/document.lm2#L65803)

  **Форма вызова [`json_dumpfd`](../../docs/core_catalog/bindings/document.lm2#L65803):**

  ```lm2
  document\json\jansson\dumpfd(input_json input_output input_flags)
  ```

  **Реализация C:** [dump.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-464)

  Источник: [jansson.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-397) · [Адаптер LMX: document.lm2:65794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65794)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_6edc1ef179b468ac).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:397 (jansson: json_dumpfd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-397) · [Адаптер LMX: document.lm2:65794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65794)

- [`document\json\dumps`](../../docs/core_catalog/bindings/document.lm2#L65872)

  **Форма вызова [`json_dumps`](../../docs/core_catalog/bindings/document.lm2#L65872):**

  ```lm2
  document\json\jansson\dumps(input_json input_flags)
  ```

  **Реализация C:** [dump.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-428)

  Источник: [jansson.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-394) · [Адаптер LMX: document.lm2:65865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65865)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_b9156ccd2ddf1730).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:394 (jansson: json_dumps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-394) · [Адаптер LMX: document.lm2:65865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65865)

- [`document\json\sprintf`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f40f7612785b2f6b)

  спринтф

  **Форма вызова `json_sprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [value.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-871)

  Источник: [jansson.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-340) · [Описание LMX: acoustic_jansson.lmx:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-156) · [jansson.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-342) · [Описание LMX: acoustic_jansson.lmx:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_f40f7612785b2f6b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:342 (jansson: json_sprintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-342) · [Описание LMX: acoustic_jansson.lmx:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-156)

- [`document\json\vsprintf`](../../docs/core_catalog/bindings/document.lm2#L65678)

  **Форма вызова [`json_vsprintf`](../../docs/core_catalog/bindings/document.lm2#L65678):**

  ```lm2
  document\json\jansson\vsprintf(input_fmt input_ap)
  ```

  **Реализация C:** [value.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-839)

  Источник: [jansson.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-344) · [Адаптер LMX: document.lm2:65671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65671)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_7f75ac2d2c3ad6b4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:344 (jansson: json_vsprintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-344) · [Адаптер LMX: document.lm2:65671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65671)

- [`document\json\NCJunparse`](../../docs/core_catalog/bindings/document.lm2#L67014)

  Unparser для преобразования object NCjson в текст в buffer

  **Форма вызова [`NCJunparse`](../../docs/core_catalog/bindings/document.lm2#L67014):**

  ```lm2
  document\json\netcdf\NCJunparse(input_json input_flags input_textp)
  ```

  **Реализация C:** [ncjson.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1143)

  Источник: [ncjson.c:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1140) · [ncjson.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:67002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67002)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_63f397ee83c8f1ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

<a id="purpose-resources"></a>
## Контексты, память и сравнение

Копирование, сравнение и освобождение работают с объектами конкретной библиотеки. Настройки аллокаторов задают происхождение памяти; NCJ, cJSON и Jansson сохраняют собственные правила владения.

### Вспомогательные JSON-значения netCDF

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `json`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `key`, `n` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `object`, `key`, `json`, `value`, `dict`, `clonep`, `valuep`, `outsort` | Значение NCJ, ключ словаря и места для полученного узла/копии/вида. Копирование возвращает независимое представление через clonep. |

- [`document\json\NCJappend`](../../docs/core_catalog/bindings/document.lm2#L67062)

  Добавить значение к object array или dict.

  **Форма вызова [`NCJappend`](../../docs/core_catalog/bindings/document.lm2#L67062):**

  ```lm2
  document\json\netcdf\NCJappend(input_object input_value)
  ```

  **Реализация C:** [ncjson.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1054)

  Источник: [ncjson.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1052) · [ncjson.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:67055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67055)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_661e470e6a3e732d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJappendint`](../../docs/core_catalog/bindings/document.lm2#L66907)

  Добавьте значение int к object array или dict.

  **Форма вызова [`NCJappendint`](../../docs/core_catalog/bindings/document.lm2#L66907):**

  ```lm2
  document\json\netcdf\NCJappendint(input_object input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте значение int в object array/диктанта.

  </details>

  **Реализация C:** [ncjson.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1090)

  Источник: [ncjson.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1088) · [ncjson.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:66899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66899)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_da1d17e1f998d296).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJclone`](../../docs/core_catalog/bindings/document.lm2#L66966)

  Глубокое клонирование object json

  **Форма вызова [`NCJclone`](../../docs/core_catalog/bindings/document.lm2#L66966):**

  ```lm2
  document\json\netcdf\NCJclone(input_json input_clonep)
  ```

  **Реализация C:** [ncjson.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-882)

  Источник: [ncjson.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:66957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66957) · [ncjson.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-126) · [Адаптер LMX: document.lm2:66957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66957)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_cbd23dda9812a0d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJcvt`](../../docs/core_catalog/bindings/document.lm2#L66952)

  Преобразовать одну сортировку json в значение другого type; не используйте объединение, чтобы мы знали, когда вернуть sval

  **Форма вызова [`NCJcvt`](../../docs/core_catalog/bindings/document.lm2#L66952):**

  ```lm2
  document\json\netcdf\NCJcvt(input_value input_outsort input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразование значения JSON в эквивалентное значение указанного типа.

  </details>

  **Реализация C:** [ncjson.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-731)

  Источник: [ncjson.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-729) · [ncjson.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:66940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66940)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9c5f6c395dde1360).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJdictget`](../../docs/core_catalog/bindings/document.lm2#L66935)

  Получить значение ключа dict по имени

  **Форма вызова [`NCJdictget`](../../docs/core_catalog/bindings/document.lm2#L66935):**

  ```lm2
  document\json\netcdf\NCJdictget(input_dict input_key input_valuep)
  ```

  **Реализация C:** [ncjson.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-626)

  Источник: [ncjson.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:66925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66925) · [ncjson.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:66925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66925)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4c6c927347fc31d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJdictlookup`](../../docs/core_catalog/bindings/document.lm2#L66920)

  Функциональная версия NCJdictget

  **Форма вызова [`NCJdictlookup`](../../docs/core_catalog/bindings/document.lm2#L66920):**

  ```lm2
  document\json\netcdf\NCJdictlookup(input_dict input_key)
  ```

  **Реализация C:** [ncjson.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-649)

  Источник: [ncjson.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-647) · [ncjson.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:66912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66912)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fa8736fb2695f30a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJdictsort`](../../docs/core_catalog/bindings/document.lm2#L67041)

  Сортировка словаря по ключу

  **Форма вызова [`NCJdictsort`](../../docs/core_catalog/bindings/document.lm2#L67041):**

  ```lm2
  document\json\netcdf\NCJdictsort(input_jdict)
  ```

  **Реализация C:** [ncjson.c:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1318)

  Источник: [ncjson.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:67036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67036) · [ncjson.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:67036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67036)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_454e151352c9664b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJinsert`](../../docs/core_catalog/bindings/document.lm2#L66851)

  Вставьте пару (string)ключ-(NCjson*)значение в object dict. ключ будет скопирован; jvalue не будет

  **Форма вызова [`NCJinsert`](../../docs/core_catalog/bindings/document.lm2#L66851):**

  ```lm2
  document\json\netcdf\NCJinsert(input_object input_key input_jvalue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вставьте пару ключ-значение в object dict. ключ будет strdup, jvalue будет использоваться без копирования.
  Если ключ уже существует, его значение перезаписывается.

  </details>

  **Реализация C:** [ncjson.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-977)

  Источник: [ncjson.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-973) · [ncjson.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:66841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66841)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c3fae8addd96309b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJinsertint`](../../docs/core_catalog/bindings/document.lm2#L66836)

  Вставьте пару ключ-значение в object dict. ключ и значение будут скопированы

  **Форма вызова [`NCJinsertint`](../../docs/core_catalog/bindings/document.lm2#L66836):**

  ```lm2
  document\json\netcdf\NCJinsertint(input_object input_key input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вставьте пару ключ-значение в object dict. ключ будет передан по стрдупу

  </details>

  **Реализация C:** [ncjson.c:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1033)

  Источник: [ncjson.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1031) · [ncjson.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:66826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66826)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_423059d24ca92e9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJnew`](../../docs/core_catalog/bindings/document.lm2#L66790)

  Создайте новый узел JSON заданного типа.

  **Форма вызова [`NCJnew`](../../docs/core_catalog/bindings/document.lm2#L66790):**

  ```lm2
  document\json\netcdf\NCJnew(input_sort input_objectp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function сборки

  </details>

  **Реализация C:** [ncjson.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-569)

  Источник: [ncjson.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-566) · [ncjson.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:66782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66782)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_226285a09c93e559).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJreclaim`](../../docs/core_catalog/bindings/document.lm2#L67051)

  Восстановить дерево JSON

  **Форма вызова [`NCJreclaim`](../../docs/core_catalog/bindings/document.lm2#L67051):**

  ```lm2
  document\json\netcdf\NCJreclaim(input_json)
  ```

  <a id="worked-capi_09723d711859db97"></a>
  **Пример на LMX · `NCJreclaim`**

  Посчитаем вызовы `NCJreclaim` при обработке очередного элемента.

  ```lm2
  if: hasItem
      document\json\netcdf\NCJreclaim(json)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [ncjson.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-526)

  Источник: [ncjson.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:67045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67045) · [ncjson.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:67045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67045)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_09723d711859db97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJtotext`](../../docs/core_catalog/bindings/document.lm2#L66981)

  преобразовать object NCjson* в выходную string

  **Форма вызова [`NCJtotext`](../../docs/core_catalog/bindings/document.lm2#L66981):**

  ```lm2
  document\json\netcdf\NCJtotext(input_json input_flags)
  ```

  **Реализация C:** [ncjson.c:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1287)

  Источник: [ncjson.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:66971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66971) · [ncjson.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:66971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66971)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_efe9d103c1218070).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

### Сравнение, копирование и JSON Patch

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `value`, `target`, `item` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `from`, `to`, `patches`, `patch`, `a`, `b`, `value1`, `value2` | Исходный/целевой документ, JSON Patch либо два значения для сравнения. Recurse выбирает глубокую копию; case_sensitive задаёт сравнение ключей cJSON. |

- [`document\json\cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/document.lm2#L64597)

  Возвращает 0 в случае успеха.

  **Форма вызова [`cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/document.lm2#L64597):**

  ```lm2
  document\json\cjson\cJSONUtils_ApplyPatches(input_object input_patches)
  ```

  **Реализация C:** [cJSON_Utils.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1038)

  Источник: [cJSON_Utils.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:64590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64590) · [cJSON_Utils.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:64590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64590)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_6f3e6a0190bcb582).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:44 (cjson: cJSONUtils_ApplyPatches)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:64590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64590)

- [`document\json\cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64603)

  **Форма вызова [`cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64603):**

  ```lm2
  document\json\cjson\cJSONUtils_ApplyPatchesCaseSensitive(input_object input_patches)
  ```

  **Реализация C:** [cJSON_Utils.c:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1067)

  Источник: [cJSON_Utils.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:64590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64590)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0d65ca09e311aefb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:45 (cjson: cJSONUtils_ApplyPatchesCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:64590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64590)

  <a id="scenario-data_json_patch"></a>
  **Применить изменения JSON Patch**

  JSON Patch описывает изменения отдельным массивом операций. Заменим приоритет задачи и добавим ещё одну метку, не собирая всё дерево заново.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  JsonPatch:
      return: int
      run:
          []char:
              taskJson := "{\"priority\":1,\"tags\":[\"todo\"]}\0"
              changesJson := "[{\"op\":\"replace\",\"path\":\"/priority\",\"value\":3},{\"op\":\"add\",\"path\":\"/tags/-\",\"value\":\"review\"}]\0"
              priorityKey := "priority\0"
              tagsKey := "tags\0"
          @document\json\cjson\cJSON:
              root := document\json\Parse(@taskJson[0])
              patch := document\json\Parse(@changesJson[0])
          Standard\assert(root != 0 && patch != 0)
          Standard\assert(document\json\cJSONUtils_ApplyPatchesCaseSensitive(root, patch) = 0)
          Standard\assert(document\json\GetNumberValue(document\json\GetObjectItemCaseSensitive(root, @priorityKey[0])) = 3)
          Standard\assert(document\json\GetArraySize(document\json\GetObjectItemCaseSensitive(root, @tagsKey[0])) = 2)
          @char: encoded := document\json\PrintUnformatted(root)
          Standard\assert(encoded != 0)
          Standard\puts(encoded)
          document\json\free(encoded)
          document\json\Delete(patch)
          document\json\Delete(root)
          return: 0
  ```

  Приоритет становится 3, а массив меток содержит два элемента. Печатаем обновлённый документ и освобождаем как его, так и список изменений.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_patch.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_patch.lm3&lang=ru&ref=main#line-1)

- [`document\json\cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/document.lm2#L64407)

  примечание: это изменяет object в 'from' и 'to', сортируя элементы по их ключу.

  **Форма вызова [`cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/document.lm2#L64407):**

  ```lm2
  document\json\cjson\cJSONUtils_GenerateMergePatch(input_from input_to)
  ```

  **Реализация C:** [cJSON_Utils.c:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1473)

  Источник: [cJSON_Utils.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:64400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64400) · [cJSON_Utils.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:64400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64400)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_fb19933555533426).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:74 (cjson: cJSONUtils_GenerateMergePatch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:64400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64400)

- [`document\json\cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64413)

  **Форма вызова [`cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64413):**

  ```lm2
  document\json\cjson\cJSONUtils_GenerateMergePatchCaseSensitive(input_from input_to)
  ```

  **Реализация C:** [cJSON_Utils.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1478)

  Источник: [cJSON_Utils.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:64400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64400)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_fdea25977f4a30bd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:75 (cjson: cJSONUtils_GenerateMergePatchCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:64400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64400)

- [`document\json\cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/document.lm2#L64420)

  примечание: это изменяет object в 'from' и 'to', сортируя элементы по их ключу.

  **Форма вызова [`cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/document.lm2#L64420):**

  ```lm2
  document\json\cjson\cJSONUtils_GeneratePatches(input_from input_to)
  ```

  <a id="worked-capi_da0dc2df211ea13d"></a>
  **Пример на LMX · `cJSONUtils_GeneratePatches`**

  Сохраним адрес, возвращённый `cJSONUtils_GeneratePatches`, и проверим его перед обращением к данным.

  ```lm2
  @document\json\cjson\cJSON: address := document\json\cjson\cJSONUtils_GeneratePatches(from to)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [cJSON_Utils.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1281)

  Источник: [cJSON_Utils.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:64400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64400) · [cJSON_Utils.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:64400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64400)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_da0dc2df211ea13d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:39 (cjson: cJSONUtils_GeneratePatches)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:64400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64400)

- [`document\json\cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64426)

  **Форма вызова [`cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64426):**

  ```lm2
  document\json\cjson\cJSONUtils_GeneratePatchesCaseSensitive(input_from input_to)
  ```

  **Реализация C:** [cJSON_Utils.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1296)

  Источник: [cJSON_Utils.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:64400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64400)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c1342475a3494547).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:40 (cjson: cJSONUtils_GeneratePatchesCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:64400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64400)

- [`document\json\cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/document.lm2#L64886)

  цель будет изменена патчем. return value — новый PTR для цели.

  **Форма вызова [`cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/document.lm2#L64886):**

  ```lm2
  document\json\cjson\cJSONUtils_MergePatch(input_target input_patch)
  ```

  **Реализация C:** [cJSON_Utils.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1381)

  Источник: [cJSON_Utils.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:64878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64878) · [cJSON_Utils.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:64878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64878)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_3027d21dc7dec654).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:70 (cjson: cJSONUtils_MergePatch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:64878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64878)

- [`document\json\cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64892)

  **Форма вызова [`cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64892):**

  ```lm2
  document\json\cjson\cJSONUtils_MergePatchCaseSensitive(input_target input_patch)
  ```

  **Реализация C:** [cJSON_Utils.c:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1386)

  Источник: [cJSON_Utils.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:64878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64878)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_5e58eb7d4eeafcb5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:71 (cjson: cJSONUtils_MergePatchCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:64878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64878)

- [`document\json\Compare`](../../docs/core_catalog/bindings/document.lm2#L64743)

  Рекурсивно сравнить два элемента cJSON на предмет равенства. Если a или b имеют значение NULL или недействительны, они будут считаться неравными. case_sensitive определяет, обрабатываются ли ключи object с учетом регистра (1) или без учета регистра (0).

  **Форма вызова [`cJSON_Compare`](../../docs/core_catalog/bindings/document.lm2#L64743):**

  ```lm2
  document\json\cjson\Compare(input_a input_b input_case_sensitive)
  ```

  **Реализация C:** [cJSON.c:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3057)

  Источник: [cJSON.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-259) · [Адаптер LMX: document.lm2:64733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64733) · [cJSON.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-261) · [Адаптер LMX: document.lm2:64733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64733)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_8f265bd96daedb57).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:261 (cjson: cJSON_Compare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-261) · [Адаптер LMX: document.lm2:64733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64733)

- [`document\json\Duplicate`](../../docs/core_catalog/bindings/document.lm2#L65077)

  Дублирование элемента cJSON

  **Форма вызова [`cJSON_Duplicate`](../../docs/core_catalog/bindings/document.lm2#L65077):**

  ```lm2
  document\json\cjson\Duplicate(input_item input_recurse)
  ```

  **Реализация C:** [cJSON.c:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2769)

  Источник: [cJSON.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:65069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65069) · [cJSON.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-255) · [Адаптер LMX: document.lm2:65069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65069)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_bc19b8166d03b36f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:255 (cjson: cJSON_Duplicate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-255) · [Адаптер LMX: document.lm2:65069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65069)

- [`document\json\copy`](../../docs/core_catalog/bindings/document.lm2#L66488)

  копирование

  **Форма вызова [`json_copy`](../../docs/core_catalog/bindings/document.lm2#L66488):**

  ```lm2
  document\json\jansson\copy(input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копирование **

  </details>

  **Реализация C:** [value.c:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1058)

  Источник: [value.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1056) · [jansson.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-351) · [Адаптер LMX: document.lm2:66482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66482)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_7f90e103d223f411).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:353 (jansson: json_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-353) · [Адаптер LMX: document.lm2:66482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66482)

- [`document\json\deep_copy`](../../docs/core_catalog/bindings/document.lm2#L66355)

  **Форма вызова [`json_deep_copy`](../../docs/core_catalog/bindings/document.lm2#L66355):**

  ```lm2
  document\json\jansson\deep_copy(input_value)
  ```

  **Реализация C:** [value.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1082)

  Источник: [jansson.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-354) · [Адаптер LMX: document.lm2:66350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66350)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_8bffdc5ee66d3cd2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:354 (jansson: json_deep_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-354) · [Адаптер LMX: document.lm2:66350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66350)

  <a id="scenario-data_jansson_deep_copy"></a>
  **Изменить независимую копию JSON**

  Сделаем глубокую копию документа с вложенными настройками. Изменение вложенного объекта в копии должно оставить исходный документ прежним; этим глубокая копия отличается от повторного использования того же дерева.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  JanssonDeepCopy:
      return: int
      run:
          []char:
              settingsJson := "{\"settings\":{\"retries\":3}}\0"
              settingsKey := "settings\0"
              retriesKey := "retries\0"
          @document\json\jansson\json_t: original := document\json\loads(@settingsJson[0], 0, 0)
          Standard\assert(original != 0)
          @document\json\jansson\json_t: copy := document\json\deep_copy(original)
          Standard\assert(copy != 0)
          @document\json\jansson\json_t: settings := document\json\object_get(copy, @settingsKey[0])
          Standard\assert(settings != 0)
          @document\json\jansson\json_t: replacement := document\json\integer(7)
          Standard\assert(replacement != 0)
          Standard\assert(document\json\object_set_new(settings, @retriesKey[0], replacement) = 0)
          Standard\assert(document\json\integer_value(document\json\object_get(document\json\object_get(original, @settingsKey[0]), @retriesKey[0])) = 3)
          Standard\assert(document\json\integer_value(document\json\object_get(settings, @retriesKey[0])) = 7)
          document\json\decref(copy)
          document\json\decref(original)
          Standard\puts("retries: original 3, copy 7")
          return: 0
  ```

  В исходном документе число попыток остаётся 3, в копии становится 7. Обе версии освобождаются отдельно; integer передаётся объекту через set_new вместе с владением.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_deep_copy.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_deep_copy.lm3&lang=ru&ref=main#line-1)

- [`document\json\equal`](../../docs/core_catalog/bindings/document.lm2#L66346)

  равенство

  **Форма вызова [`json_equal`](../../docs/core_catalog/bindings/document.lm2#L66346):**

  ```lm2
  document\json\jansson\equal(input_value1 input_value2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  равенство **

  </details>

  **Реализация C:** [value.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1022)

  Источник: [value.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1020) · [jansson.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-347) · [Адаптер LMX: document.lm2:66339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66339)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_c0c2021a34cf995c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:349 (jansson: json_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-349) · [Адаптер LMX: document.lm2:66339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66339)

### Память, владение и сведения о версии

| Аргументы | Назначение и использование |
| --- | --- |
| `json`, `object`, `item` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `fmt`, `malloc_fn`, `free_fn`, `error`, `flags`, `realloc_fn`, `pointer`, `hooks` | Согласованные аллокаторы и выделенная память, format-описание pack/unpack либо тройка версии для сравнения. |

- [`document\json\cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/document.lm2#L64616)

  Реализовать спецификацию RFC6901 (https://tools.ietf.org/html/rfc6901) JSON Pointer.

  **Форма вызова [`cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/document.lm2#L64616):**

  ```lm2
  document\json\cjson\cJSONUtils_GetPointer(input_object input_pointer)
  ```

  **Реализация C:** [cJSON_Utils.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-348)

  Источник: [cJSON_Utils.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:64608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64608) · [cJSON_Utils.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-34) · [Адаптер LMX: document.lm2:64608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64608)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_1489abc5688aab5d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:34 (cjson: cJSONUtils_GetPointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-34) · [Адаптер LMX: document.lm2:64608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64608)

- [`document\json\cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64622)

  **Форма вызова [`cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64622):**

  ```lm2
  document\json\cjson\cJSONUtils_GetPointerCaseSensitive(input_object input_pointer)
  ```

  **Реализация C:** [cJSON_Utils.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-353)

  Источник: [cJSON_Utils.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:64608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64608)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_1081368bfd397ef5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:35 (cjson: cJSONUtils_GetPointerCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:64608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64608)

- [`document\json\CreateRaw`](../../docs/core_catalog/bindings/document.lm2#L64537)

  необработанный JSON

  **Форма вызова [`cJSON_CreateRaw`](../../docs/core_catalog/bindings/document.lm2#L64537):**

  ```lm2
  document\json\cjson\CreateRaw(input_raw)
  ```

  **Реализация C:** [cJSON.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2566)

  Источник: [cJSON.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:64531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64531) · [cJSON.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:64531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64531)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_15c90a02fae96779).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:208 (cjson: cJSON_CreateRaw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:64531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64531)

- [`document\json\Delete`](../../docs/core_catalog/bindings/document.lm2#L65202)

  Удалите объект cJSON и все подобъекты.

  **Фрагмент исходного примера:**

  ```c
  cJSON_AddFalseToObject (fmt, "interlace");
  cJSON_AddNumberToObject(fmt, "frame rate", 24);

  /* Print to text */
  if (print_preallocated(root) != 0) {
      cJSON_Delete(root);
      exit(EXIT_FAILURE);
  }
  cJSON_Delete(root);

  /* Our "days of the week" array: */
  root = cJSON_CreateStringArray(strings, 7);

  ```

  Лицензия примера — MIT.

  **Форма вызова [`cJSON_Delete`](../../docs/core_catalog/bindings/document.lm2#L65202):**

  ```lm2
  document\json\cjson\Delete(input_item)
  ```

  **Реализация C:** [cJSON.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-253)

  Источник: [cJSON.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:65197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65197) · [cJSON.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:65197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65197)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c285911607d0ab37).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:171 (cjson: cJSON_Delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:65197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65197)

- [`document\json\GetErrorPtr`](../../docs/core_catalog/bindings/document.lm2#L65129)

  Для анализа неудачных парсов. Это возвращает pointer на ошибку синтаксического анализа. Вам, вероятно, придется просмотреть несколько символов назад, чтобы понять это. Определяется, когда cJSON_Parse() возвращает 0. 0 , когда cJSON_Parse() завершается успешно.

  **Форма вызова [`cJSON_GetErrorPtr`](../../docs/core_catalog/bindings/document.lm2#L65129):**

  ```lm2
  document\json\cjson\GetErrorPtr()
  ```

  **Реализация C:** [cJSON.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-94)

  Источник: [cJSON.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:65122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65122) · [cJSON.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:65122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65122)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_34d6625128c4b72a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:182 (cjson: cJSON_GetErrorPtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:65122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65122)

- [`document\json\InitHooks`](../../docs/core_catalog/bindings/document.lm2#L65212)

  Предоставьте function malloc, realloc и free для cJSON.

  **Форма вызова [`cJSON_InitHooks`](../../docs/core_catalog/bindings/document.lm2#L65212):**

  ```lm2
  document\json\cjson\InitHooks(input_hooks)
  ```

  **Реализация C:** [cJSON.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-209)

  Источник: [cJSON.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:65207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65207) · [cJSON.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:65207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65207)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_df737a5add77b3f8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:150 (cjson: cJSON_InitHooks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:65207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65207)

- [`document\json\Minify`](../../docs/core_catalog/bindings/document.lm2#L65224)

  Уменьшите string, удалите из string пустые символы (например, ' ', '\t', '\r', '\n') ). pointer ввода json не может указывать на область адреса, доступную read-only, например строковую константу, но должен указывать на область адреса, доступную для чтения и записи.

  **Форма вызова [`cJSON_Minify`](../../docs/core_catalog/bindings/document.lm2#L65224):**

  ```lm2
  document\json\cjson\Minify(input_json)
  ```

  **Реализация C:** [cJSON.c:2909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2909)

  Источник: [cJSON.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-263) · [Адаптер LMX: document.lm2:65217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65217) · [cJSON.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-266) · [Адаптер LMX: document.lm2:65217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65217)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_b9b4174e0abfe58c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:266 (cjson: cJSON_Minify)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-266) · [Адаптер LMX: document.lm2:65217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65217)

- [`document\json\Version`](../../docs/core_catalog/bindings/document.lm2#L65135)

  возвращает версию cJSON в виде string

  **Фрагмент исходного примера:**

  ```c
  }

  int CJSON_CDECL main(void)
  {
      /* print the version */
      printf("Version: %s\n", cJSON_Version());

      /* Now some samplecode for building objects concisely: */
      create_objects();

      return 0;
  }
  ```

  Лицензия примера — MIT.

  **Форма вызова [`cJSON_Version`](../../docs/core_catalog/bindings/document.lm2#L65135):**

  ```lm2
  document\json\cjson\Version()
  ```

  <a id="worked-capi_f06f233d0a8ebb48"></a>
  **Пример на LMX · `cJSON_Version`**

  Сохраним адрес, возвращённый `Version`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := document\json\cjson\Version()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [cJSON.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-124)

  Источник: [cJSON.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:65122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65122) · [cJSON.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:65122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65122)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_f06f233d0a8ebb48).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:147 (cjson: cJSON_Version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:65122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65122)

- [`document\json\free`](../../docs/core_catalog/bindings/document.lm2#L65173)

  **Форма вызова [`cJSON_free`](../../docs/core_catalog/bindings/document.lm2#L65173):**

  ```lm2
  document\json\cjson\free(input_object)
  ```

  **Реализация C:** [cJSON.c:3187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3187)

  Источник: [cJSON.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:65169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65169)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_82f823ad5301e890).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:300 (cjson: cJSON_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:65169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65169)

- [`document\json\malloc`](../../docs/core_catalog/bindings/document.lm2#L65277)

  object malloc/free, использующие function malloc/free, установленные с помощью cJSON_InitHooks.

  **Форма вызова [`cJSON_malloc`](../../docs/core_catalog/bindings/document.lm2#L65277):**

  ```lm2
  document\json\cjson\malloc(input_size)
  ```

  **Реализация C:** [cJSON.c:3182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3182)

  Источник: [cJSON.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:65271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65271) · [cJSON.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:65271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65271)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_a969b97d074e0f05).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:299 (cjson: cJSON_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:65271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65271)

- [`document\json\jansson_version_cmp`](../../docs/core_catalog/bindings/document.lm2#L65496)

  **Пример LMX:**

  ```lm2
  document\json\jansson\jansson_version_cmp(2 15 1)
  ```

  Ожидаемый результат — `0`.

  **Форма вызова [`jansson_version_cmp`](../../docs/core_catalog/bindings/document.lm2#L65496):**

  ```lm2
  document\json\jansson\jansson_version_cmp(input_major input_minor input_micro)
  ```

  **Реализация C:** [version.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fversion.c&lang=ru#line-16)

  Источник: [jansson.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-419) · [Адаптер LMX: document.lm2:65489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65489)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_49f65f3906c14e7d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:419 (jansson: jansson_version_cmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-419) · [Адаптер LMX: document.lm2:65489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65489)

- [`document\json\jansson_version_str`](../../docs/core_catalog/bindings/document.lm2#L66201)

  проверка версии во время выполнения

  **Форма вызова [`jansson_version_str`](../../docs/core_catalog/bindings/document.lm2#L66201):**

  ```lm2
  document\json\jansson\jansson_version_str()
  ```

  **Реализация C:** [version.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fversion.c&lang=ru#line-14)

  Источник: [jansson.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-416) · [Адаптер LMX: document.lm2:66195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66195) · [jansson.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:66195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66195)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_6219d15ac036be8f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:418 (jansson: jansson_version_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:66195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66195)

- [`document\json\jsmn_init`](../../docs/core_catalog/bindings/document.lm2#L66730)

  Создайте parser JSON для array token.

  **Форма вызова [`jsmn_init`](../../docs/core_catalog/bindings/document.lm2#L66730):**

  ```lm2
  document\json\jsmn\jsmn_init(input_parser)
  ```

  **Реализация в заголовке:** [jsmn.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-456) · [Адаптер LMX: document.lm2:66725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66725)

  Источник: [jsmn.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:66725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66725) · [jsmn.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:66725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66725)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_jsmn.ru.md#method-capi_9ce7ca0b18ad1db1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jsmn.h:92 (jsmn: jsmn_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:66725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66725)

- [`document\json\decref`](../../docs/core_catalog/bindings/document.lm2#L66408)

  **Форма вызова [`json_decref`](../../docs/core_catalog/bindings/document.lm2#L66408):**

  ```lm2
  document\json\jansson\decref(input_json)
  ```

  **Реализация в заголовке:** [jansson.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:66404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66404)

  Источник: [jansson.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:66404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66404)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_708542bb97f5a051).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:131 (jansson: json_decref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:66404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66404)

- [`document\json\decrefp`](../../docs/core_catalog/bindings/document.lm2#L66497)

  **Форма вызова [`json_decrefp`](../../docs/core_catalog/bindings/document.lm2#L66497):**

  ```lm2
  document\json\jansson\decrefp(input_json)
  ```

  **Реализация в заголовке:** [jansson.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:66493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66493)

  Источник: [jansson.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:66493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66493)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_3d295399b7bf484e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:137 (jansson: json_decrefp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:66493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66493)

- [`document\json\delete`](../../docs/core_catalog/bindings/document.lm2#L66414)

  не звоните json_delete напрямую

  **Форма вызова [`json_delete`](../../docs/core_catalog/bindings/document.lm2#L66414):**

  ```lm2
  document\json\jansson\delete(input_json)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удаление **

  </details>

  **Реализация C:** [value.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-993)

  Источник: [value.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-991) · [jansson.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-128) · [Адаптер LMX: document.lm2:66404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66404)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_67f111ced3c6be18).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:129 (jansson: json_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:66404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66404)

- [`document\json\error_code`](../../docs/core_catalog/bindings/document.lm2#L66270)

  **Форма вызова [`json_error_code`](../../docs/core_catalog/bindings/document.lm2#L66270):**

  ```lm2
  document\json\jansson\error_code(input_e)
  ```

  **Реализация в заголовке:** [jansson.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:66265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66265)

  Источник: [jansson.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:66265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66265)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_3e7862ae784863ec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:181 (jansson: json_error_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:66265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66265)

- [`document\json\get_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L65901)

  **Форма вызова [`json_get_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L65901):**

  ```lm2
  document\json\jansson\get_alloc_funcs(input_malloc_fn input_free_fn)
  ```

  **Реализация C:** [memory.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=ru#line-89)

  Источник: [jansson.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-409) · [Адаптер LMX: document.lm2:65895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65895)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_50943e125e697b05).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:409 (jansson: json_get_alloc_funcs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-409) · [Адаптер LMX: document.lm2:65895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65895)

- [`document\json\get_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L65914)

  **Форма вызова [`json_get_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L65914):**

  ```lm2
  document\json\jansson\get_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
  ```

  **Реализация C:** [memory.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=ru#line-95)

  Источник: [jansson.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:65906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65906)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_26df8d67bd5428e0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:413 (jansson: json_get_alloc_funcs2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:65906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65906)

- [`document\json\incref`](../../docs/core_catalog/bindings/document.lm2#L66400)

  **Форма вызова [`json_incref`](../../docs/core_catalog/bindings/document.lm2#L66400):**

  ```lm2
  document\json\jansson\incref(input_json)
  ```

  **Реализация в заголовке:** [jansson.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:66395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66395)

  Источник: [jansson.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:66395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66395)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_f7915f7939ceff4e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:122 (jansson: json_incref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:66395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66395)

- [`document\json\pack`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e79c0d07a7e298e0)

  упаковать, распаковать

  **Форма вызова `json_pack`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pack_unpack.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-885)

  Источник: [jansson.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-324) · [Описание LMX: acoustic_jansson.lmx:148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-148) · [jansson.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-326) · [Описание LMX: acoustic_jansson.lmx:148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-148)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e79c0d07a7e298e0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:326 (jansson: json_pack)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-326) · [Описание LMX: acoustic_jansson.lmx:148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-148)

- [`document\json\pack_ex`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_71617a4fd8e6cc18)

  **Форма вызова `json_pack_ex`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pack_unpack.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-874)

  Источник: [jansson.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-327) · [Описание LMX: acoustic_jansson.lmx:149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-149)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_71617a4fd8e6cc18).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:327 (jansson: json_pack_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-327) · [Описание LMX: acoustic_jansson.lmx:149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-149)

- [`document\json\set_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L65722)

  **Форма вызова [`json_set_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L65722):**

  ```lm2
  document\json\jansson\set_alloc_funcs(input_malloc_fn input_free_fn)
  ```

  **Реализация C:** [memory.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=ru#line-76)

  Источник: [jansson.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-408) · [Адаптер LMX: document.lm2:65716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65716)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e4c39e7be7f1d60f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:408 (jansson: json_set_alloc_funcs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-408) · [Адаптер LMX: document.lm2:65716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65716)

- [`document\json\set_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L65735)

  **Форма вызова [`json_set_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L65735):**

  ```lm2
  document\json\jansson\set_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
  ```

  **Реализация C:** [memory.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=ru#line-82)

  Источник: [jansson.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:65727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65727)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_b8d9340d0ff3b406).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:411 (jansson: json_set_alloc_funcs2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:65727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65727)

- [`document\json\unpack`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_17c5e2a3a6a0f997)

  **Форма вызова `json_unpack`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pack_unpack.c:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-947)

  Источник: [jansson.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-335) · [Описание LMX: acoustic_jansson.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_17c5e2a3a6a0f997).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:335 (jansson: json_unpack)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-335) · [Описание LMX: acoustic_jansson.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-169)

- [`document\json\unpack_ex`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_9a3840dc1fb199cd)

  **Форма вызова `json_unpack_ex`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pack_unpack.c:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-935)

  Источник: [jansson.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-336) · [Описание LMX: acoustic_jansson.lmx:170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-170)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_9a3840dc1fb199cd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:336 (jansson: json_unpack_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-336) · [Описание LMX: acoustic_jansson.lmx:170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-170)

- [`document\json\vpack_ex`](../../docs/core_catalog/bindings/document.lm2#L65890)

  **Форма вызова [`json_vpack_ex`](../../docs/core_catalog/bindings/document.lm2#L65890):**

  ```lm2
  document\json\jansson\vpack_ex(input_error input_flags input_fmt input_ap)
  ```

  **Реализация C:** [pack_unpack.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-839)

  Источник: [jansson.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-329) · [Адаптер LMX: document.lm2:65877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65877)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_f55b97655a34bc95).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:329 (jansson: json_vpack_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-329) · [Адаптер LMX: document.lm2:65877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65877)

- [`document\json\vunpack_ex`](../../docs/core_catalog/bindings/document.lm2#L66138)

  **Форма вызова [`json_vunpack_ex`](../../docs/core_catalog/bindings/document.lm2#L66138):**

  ```lm2
  document\json\jansson\vunpack_ex(input_root input_error input_flags input_fmt input_ap)
  ```

  **Реализация C:** [pack_unpack.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-896)

  Источник: [jansson.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-337) · [Адаптер LMX: document.lm2:66125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_2f16ad575d7351f6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:337 (jansson: json_vunpack_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-337) · [Адаптер LMX: document.lm2:66125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66125)

<a id="example-capi_49f65f3906c14e7d"></a>
#### Пример на LMX · `jansson_version_cmp`

Приложению нужна Jansson версии 2.15.1 или новее. Сравним номер загруженной библиотеки с этим порогом.

```lm2
HasRequiredJansson:
    return: int
    run:
        int:
            major := 2
            minor := 15
            patch := 1
            order := document\json\jansson\jansson_version_cmp(major minor patch)
        return: order >= 0
```

При совпадении функция возвращает 0, у более новой версии результат положителен. В обоих случаях метод разрешает продолжить работу.

[`jansson_version_cmp`](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_49f65f3906c14e7d) · [Исходные данные](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2#L53) · [Проверка вызова](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2#L66)

**Практические примеры**

- [Изменить независимую копию JSON](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#scenario-data_jansson_deep_copy)
- [Отвергнуть повторный ключ и декодировать Unicode](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#scenario-data_jansson_strict_decode)
