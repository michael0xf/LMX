# Данные JSON

Данные JSON — библиотеки cJSON, Jansson, jsmn и netCDF.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.json`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Jansson | [Справка](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L64156) | Разбор, построение и сериализация JSON со счётчиком ссылок. |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L65426) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| cJSON | [Справка](../../docs/core_catalog/bindings/systems_cjson.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L63084) | Разбор и построение JSON через дерево узлов cJSON с явным владением. |
| jsmn | [Справка](../../docs/core_catalog/bindings/systems_jsmn.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_jsmn.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L65371) | Компактная токенизация JSON без выделения памяти. |

<a id="adapter-examples"></a>
<a id="примеры-адаптеров-на-lmx"></a>

## Примеры adapters на LMX

- [Получение функций выделения и освобождения памяти через `json_get_alloc_funcs`](../../docs/core_catalog/signatures/examples/callback_cells.lm2#L8)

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

- [`document.json\NCJparse`](../../docs/core_catalog/bindings/document.lm2#L65450)

  Разобрать string в NCjson

  **Форма вызова [`NCJparse`](../../docs/core_catalog/bindings/document.lm2#L65450):**

  ```lm2
  document.json\netcdf\NCJparse(input_text input_flags input_jsonp)
  ```

  **Реализация C:** [ncjson.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-143)

  Источник: [ncjson.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-71) · [LMX adapter: document.lm2:65440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65440) · [ncjson.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-72) · [LMX adapter: document.lm2:65440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65440)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c9bf49a1a6b15e60).

  <a id="reading-method-capi_c9bf49a1a6b15e60"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJparsen`](../../docs/core_catalog/bindings/document.lm2#L65719)

  Разобрать посчитанную string в NCjson

  **Форма вызова [`NCJparsen`](../../docs/core_catalog/bindings/document.lm2#L65719):**

  ```lm2
  document.json\netcdf\NCJparsen(input_len input_text input_flags input_jsonp)
  ```

  **Реализация C:** [ncjson.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-150)

  Источник: [ncjson.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-74) · [LMX adapter: document.lm2:65707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65707) · [ncjson.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-75) · [LMX adapter: document.lm2:65707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65707)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_528ac750b599817b).

  <a id="reading-method-capi_528ac750b599817b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\Parse`](../../docs/core_catalog/bindings/document.lm2#L63290)

  Укажите блок JSON, и он вернет object cJSON, который вы можете запросить.

  **Форма вызова [`cJSON_Parse`](../../docs/core_catalog/bindings/document.lm2#L63290):**

  ```lm2
  document.json\cjson\Parse(input_value)
  ```

  **Реализация C:** [cJSON.c:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1222)

  Источник: [cJSON.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-153) · [LMX adapter: document.lm2:63284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63284) · [cJSON.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-154) · [LMX adapter: document.lm2:63284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63284)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c222152e596a3f84).

  <a id="reading-method-capi_c222152e596a3f84"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`document.json\ParseWithLength`](../../docs/core_catalog/bindings/document.lm2#L63532)

  **Форма вызова [`cJSON_ParseWithLength`](../../docs/core_catalog/bindings/document.lm2#L63532):**

  ```lm2
  document.json\cjson\ParseWithLength(input_value input_buffer_length)
  ```

  <a id="worked-capi_38d234b288ea6b0c"></a>
  **Пример на LMX · `cJSON_ParseWithLength`**

  Сохраним адрес, возвращённый `ParseWithLength`, и проверим его перед обращением к данным.

  ```lm2
  address :@document.json\cjson\cJSON document.json\cjson\ParseWithLength(givenValue buffer_length)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [cJSON.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1227)

  Источник: [cJSON.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-155) · [LMX adapter: document.lm2:63525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63525)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_38d234b288ea6b0c).

  <a id="reading-method-capi_38d234b288ea6b0c"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`document.json\ParseWithLengthOpts`](../../docs/core_catalog/bindings/document.lm2#L63550)

  **Форма вызова [`cJSON_ParseWithLengthOpts`](../../docs/core_catalog/bindings/document.lm2#L63550):**

  ```lm2
  document.json\cjson\ParseWithLengthOpts(input_value input_buffer_length input_return_parse_end input_require_null_terminated)
  ```

  **Реализация C:** [cJSON.c:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1142)

  Источник: [cJSON.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-159) · [LMX adapter: document.lm2:63537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63537)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_2f39b2e2b0a8865a).

  <a id="reading-method-capi_2f39b2e2b0a8865a"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`document.json\ParseWithOpts`](../../docs/core_catalog/bindings/document.lm2#L63508)

  Если передать pointer в return_parse_end и разбор завершится ошибкой, в return_parse_end будет записан pointer на место ошибки, совпадающий с результатом cJSON_GetErrorPtr().

  **Форма вызова [`cJSON_ParseWithOpts`](../../docs/core_catalog/bindings/document.lm2#L63508):**

  ```lm2
  document.json\cjson\ParseWithOpts(input_value input_return_parse_end input_require_null_terminated)
  ```

  **Реализация C:** [cJSON.c:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1126)

  Источник: [cJSON.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-157) · [LMX adapter: document.lm2:63495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63495) · [cJSON.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-158) · [LMX adapter: document.lm2:63495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63495)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_dd90774df991f74c).

  <a id="reading-method-capi_dd90774df991f74c"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`document.json\jsmn_parse`](../../docs/core_catalog/bindings/document.lm2#L65389)

  Запустите parser JSON. Он анализирует string данных JSON и формирует array token, каждый из которых описывает один object JSON.

  **Форма вызова [`jsmn_parse`](../../docs/core_catalog/bindings/document.lm2#L65389):**

  ```lm2
  document.json\jsmn\jsmn_parse(input_parser input_js input_len input_tokens input_num_tokens)
  ```

  **Реализация в заголовке:** [jsmn.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-265) · [LMX adapter: document.lm2:65375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65375)

  Источник: [jsmn.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-94) · [LMX adapter: document.lm2:65375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65375) · [jsmn.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-99) · [LMX adapter: document.lm2:65375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65375)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_jsmn.ru.md#method-capi_b68087f984a35ebb).

  <a id="reading-method-capi_b68087f984a35ebb"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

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
          inputBytes :[]char "{\"ok\":true,\"n\":7}\0"
          const: input :@char @inputBytes[0]
          parser :document.json\jsmn\jsmn_parser
          tokens :@document.json\jsmn\jsmntok_t standard.malloc(8 * sizeof(document.json\jsmn\jsmntok_t))
          standard.assert(tokens != 0)
          document.json\jsmn_init(@parser)
          standard.assert(document.json\jsmn_parse(@parser, input, 10, tokens, 8) = jsmn.JSMN_ERROR_PART())
          count :int document.json\jsmn_parse(@parser, input, standard.strlen(input), tokens, 8)
          standard.assert(count = 5)
          standard.free(tokens)
          standard.assert(count = 5)
          standard.puts("incomplete -> complete: 5 tokens")
          return: 0
  ```

  Первый вызов возвращает JSMN_ERROR_PART, второй — пять токенов полного объекта. Токены описывают участки исходной строки, поэтому и строка, и их буфер живут до конца разбора.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jsmn_incremental.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jsmn_incremental.lm3&lang=ru&ref=main#line-1)

- [`document.json\load_callback`](../../docs/core_catalog/bindings/document.lm2#L64321)

  **Форма вызова [`json_load_callback`](../../docs/core_catalog/bindings/document.lm2#L64321):**

  ```lm2
  document.json\jansson\load_callback(input_callback input_data input_flags input_error)
  ```

  **Реализация C:** [load.c:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-1081)

  Источник: [jansson.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-376) · [LMX adapter: document.lm2:64308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64308)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_acbecc7c12490e3c).

  <a id="reading-method-capi_acbecc7c12490e3c"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`document.json\load_file`](../../docs/core_catalog/bindings/document.lm2#L64260)

  **Форма вызова [`json_load_file`](../../docs/core_catalog/bindings/document.lm2#L64260):**

  ```lm2
  document.json\jansson\load_file(input_path input_flags input_error)
  ```

  **Реализация C:** [load.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-1031)

  Источник: [jansson.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-374) · [LMX adapter: document.lm2:64250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64250)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_36896f715ddbdb93).

  <a id="reading-method-capi_36896f715ddbdb93"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`document.json\loadb`](../../docs/core_catalog/bindings/document.lm2#L64276)

  **Форма вызова [`json_loadb`](../../docs/core_catalog/bindings/document.lm2#L64276):**

  ```lm2
  document.json\jansson\loadb(input_buffer input_buflen input_flags input_error)
  ```

  **Реализация C:** [load.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-943)

  Источник: [jansson.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-368) · [LMX adapter: document.lm2:64265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64265)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_5bf3eaac1de535e5).

  <a id="reading-method-capi_5bf3eaac1de535e5"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`document.json\loadf`](../../docs/core_catalog/bindings/document.lm2#L64360)

  **Форма вызова [`json_loadf`](../../docs/core_catalog/bindings/document.lm2#L64360):**

  ```lm2
  document.json\jansson\loadf(input_input input_flags input_error)
  ```

  **Реализация C:** [load.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-968)

  Источник: [jansson.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-370) · [LMX adapter: document.lm2:64350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64350)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e3b35f6ca70aec5d).

  <a id="reading-method-capi_e3b35f6ca70aec5d"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`document.json\loadfd`](../../docs/core_catalog/bindings/document.lm2#L64303)

  **Форма вызова [`json_loadfd`](../../docs/core_catalog/bindings/document.lm2#L64303):**

  ```lm2
  document.json\jansson\loadfd(input_input input_flags input_error)
  ```

  **Реализация C:** [load.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-1003)

  Источник: [jansson.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-372) · [LMX adapter: document.lm2:64293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64293)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_28c0cf96ce9ee470).

  <a id="reading-method-capi_28c0cf96ce9ee470"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`document.json\loads`](../../docs/core_catalog/bindings/document.lm2#L64246)

  **Форма вызова [`json_loads`](../../docs/core_catalog/bindings/document.lm2#L64246):**

  ```lm2
  document.json\jansson\loads(input_input input_flags input_error)
  ```

  **Реализация C:** [load.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-902)

  Источник: [jansson.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-366) · [LMX adapter: document.lm2:64236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64236)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_3e2b03b8970c9712).

  <a id="reading-method-capi_3e2b03b8970c9712"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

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
          invalid :@document.json\jansson\json_t document.json\loads(@duplicateKeysJson[0], jansson.JSON_REJECT_DUPLICATES(), 0)
          standard.assert(invalid = 0)
          root :@document.json\jansson\json_t document.json\loads(@validJson[0], jansson.JSON_REJECT_DUPLICATES(), 0)
          standard.assert(root != 0)
          const: name :@char document.json\string_value(document.json\object_get(root, @nameKey[0]))
          standard.assert(name != 0 && standard.strcmp(name, "α") = 0)
          standard.assert(document.json\integer_value(document.json\object_get(root, @countKey[0])) = 42)
          standard.assert(standard.strcmp(name "α") = 0)
          standard.puts("decoded name: α")
          document.json\decref(root)
          return: 0
  ```

  Документ с повторным ключом отвергается. В корректном документе name становится строкой α, count равен 42; строка принадлежит дереву и читается до его освобождения.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_strict_decode.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_strict_decode.lm3&lang=ru&ref=main#line-1)

<a id="example-capi_b68087f984a35ebb"></a>
### Пример на LMX · `jsmn_parse`

Подготовим разборщик через `jsmn_init`. Объект `{"a":1}` занимает семь байтов. Выделим три записи для описания частей этого объекта.

```lm2
ReadJsonObject:
    parser :@document.json\jsmn\jsmn_parser
    const: json :@char
    tokens :@document.json\jsmn\jsmntok_t
    return: int
    run:
        const: length :size_t 7
        const: capacity :uint 3
        return: document.json\jsmn\jsmn_parse(parser json length tokens capacity)
```

Результат 3 показывает, что места хватило для самого объекта, ключа `a` и числа 1. Границы частей указывают на исходный текст, поэтому сохраним его до конца чтения.

[`jsmn_parse`](../../docs/core_catalog/bindings/help/systems_jsmn.ru.md#method-capi_b68087f984a35ebb) · [Исходные данные](../../docs/core_catalog/bindings/systems_jsmn.help.lm2#L78) · [Проверка вызова](../../docs/core_catalog/bindings/systems_jsmn.help.lm2#L149)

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

- [`document.json\cJSONUtils_SortObject`](../../docs/core_catalog/bindings/document.lm2#L63163)

  Сортирует member object в алфавитном порядке.

  **Форма вызова [`cJSONUtils_SortObject`](../../docs/core_catalog/bindings/document.lm2#L63163):**

  ```lm2
  document.json\cjson\cJSONUtils_SortObject(input_object)
  ```

  **Реализация C:** [cJSON_Utils.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1311)

  Источник: [cJSON_Utils.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-80) · [LMX adapter: document.lm2:63158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63158) · [cJSON_Utils.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-81) · [LMX adapter: document.lm2:63158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63158)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_fefb9b455083d88c).

  <a id="reading-method-capi_fefb9b455083d88c"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\AddArrayToObject`](../../docs/core_catalog/bindings/document.lm2#L63362)

  **Форма вызова [`cJSON_AddArrayToObject`](../../docs/core_catalog/bindings/document.lm2#L63362):**

  ```lm2
  document.json\cjson\AddArrayToObject(input_object input_name)
  ```

  **Реализация C:** [cJSON.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2231)

  Источник: [cJSON.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-278) · [LMX adapter: document.lm2:63355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63355)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c928ad112b484a48).

  <a id="reading-method-capi_c928ad112b484a48"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\AddBoolToObject`](../../docs/core_catalog/bindings/document.lm2#L63402)

  **Форма вызова [`cJSON_AddBoolToObject`](../../docs/core_catalog/bindings/document.lm2#L63402):**

  ```lm2
  document.json\cjson\AddBoolToObject(input_object input_name input_boolean)
  ```

  **Реализация C:** [cJSON.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2171)

  Источник: [cJSON.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-273) · [LMX adapter: document.lm2:63393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63393)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_ae503c3f6aa00f53).

  <a id="reading-method-capi_ae503c3f6aa00f53"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\AddFalseToObject`](../../docs/core_catalog/bindings/document.lm2#L63368)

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

  **Форма вызова [`cJSON_AddFalseToObject`](../../docs/core_catalog/bindings/document.lm2#L63368):**

  ```lm2
  document.json\cjson\AddFalseToObject(input_object input_name)
  ```

  **Реализация C:** [cJSON.c:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2159)

  Источник: [cJSON.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-272) · [LMX adapter: document.lm2:63355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63355) · [test.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-174)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_619bfe8fef63a269).

  <a id="reading-method-capi_619bfe8fef63a269"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\AddItemReferenceToObject`](../../docs/core_catalog/bindings/document.lm2#L63680)

  **Форма вызова [`cJSON_AddItemReferenceToObject`](../../docs/core_catalog/bindings/document.lm2#L63680):**

  ```lm2
  document.json\cjson\AddItemReferenceToObject(input_object input_string input_item)
  ```

  **Реализация C:** [cJSON.c:2125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2125)

  Источник: [cJSON.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-236) · [LMX adapter: document.lm2:63671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63671)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_ccb9c7b509eb5562).

  <a id="reading-method-capi_ccb9c7b509eb5562"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\AddItemToObject`](../../docs/core_catalog/bindings/document.lm2#L63687)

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

  **Форма вызова [`cJSON_AddItemToObject`](../../docs/core_catalog/bindings/document.lm2#L63687):**

  ```lm2
  document.json\cjson\AddItemToObject(input_object input_string input_item)
  ```

  **Реализация C:** [cJSON.c:2104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2104)

  Источник: [cJSON.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-229) · [LMX adapter: document.lm2:63671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63671) · [test.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_a7bba9352476a968).

  <a id="reading-method-capi_a7bba9352476a968"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\AddItemToObjectCS`](../../docs/core_catalog/bindings/document.lm2#L63697)

  Используйте это, когда string определенно является константой (т. е. литералом или почти таким же) и определенно переживет object cJSON. предупреждение: при использовании этой function всегда проверяйте, чтобы (item->type & cJSON_StringIsConst) было равно нулю перед записью в `item->string`.

  **Форма вызова [`cJSON_AddItemToObjectCS`](../../docs/core_catalog/bindings/document.lm2#L63697):**

  ```lm2
  document.json\cjson\AddItemToObjectCS(input_object input_string input_item)
  ```

  **Реализация C:** [cJSON.c:2110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2110)

  Источник: [cJSON.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-230) · [LMX adapter: document.lm2:63671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63671) · [cJSON.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-233) · [LMX adapter: document.lm2:63671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63671)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_8f0b8b8e2e420729).

  <a id="reading-method-capi_8f0b8b8e2e420729"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\AddNullToObject`](../../docs/core_catalog/bindings/document.lm2#L63376)

  Вспомогательные function для одновременного создания и добавления элементов к object. В случае сбоя они возвращают добавленный элемент или NULL.

  **Форма вызова [`cJSON_AddNullToObject`](../../docs/core_catalog/bindings/document.lm2#L63376):**

  ```lm2
  document.json\cjson\AddNullToObject(input_object input_name)
  ```

  **Реализация C:** [cJSON.c:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2135)

  Источник: [cJSON.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-268) · [LMX adapter: document.lm2:63355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63355) · [cJSON.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-270) · [LMX adapter: document.lm2:63355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63355)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0b051d5f7a7d4b73).

  <a id="reading-method-capi_0b051d5f7a7d4b73"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\AddNumberToObject`](../../docs/core_catalog/bindings/document.lm2#L63456)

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

  **Форма вызова [`cJSON_AddNumberToObject`](../../docs/core_catalog/bindings/document.lm2#L63456):**

  ```lm2
  document.json\cjson\AddNumberToObject(input_object input_name input_number)
  ```

  <a id="worked-capi_baa5a20a052977bd"></a>
  **Пример на LMX · `cJSON_AddNumberToObject`**

  Сохраним адрес, возвращённый `AddNumberToObject`, и проверим его перед обращением к данным.

  ```lm2
  address :@document.json\cjson\cJSON document.json\cjson\AddNumberToObject(object name number)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [cJSON.c:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2183)

  Источник: [cJSON.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-274) · [LMX adapter: document.lm2:63447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63447) · [test.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-172)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_baa5a20a052977bd).

  <a id="reading-method-capi_baa5a20a052977bd"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\AddObjectToObject`](../../docs/core_catalog/bindings/document.lm2#L63382)

  **Форма вызова [`cJSON_AddObjectToObject`](../../docs/core_catalog/bindings/document.lm2#L63382):**

  ```lm2
  document.json\cjson\AddObjectToObject(input_object input_name)
  ```

  **Реализация C:** [cJSON.c:2219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2219)

  Источник: [cJSON.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-277) · [LMX adapter: document.lm2:63355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63355)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_ad1fcafe6f903629).

  <a id="reading-method-capi_ad1fcafe6f903629"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\AddRawToObject`](../../docs/core_catalog/bindings/document.lm2#L63415)

  **Форма вызова [`cJSON_AddRawToObject`](../../docs/core_catalog/bindings/document.lm2#L63415):**

  ```lm2
  document.json\cjson\AddRawToObject(input_object input_name input_raw)
  ```

  **Реализация C:** [cJSON.c:2207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2207)

  Источник: [cJSON.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-276) · [LMX adapter: document.lm2:63407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63407)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_2b2aade8d745c3fa).

  <a id="reading-method-capi_2b2aade8d745c3fa"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\AddStringToObject`](../../docs/core_catalog/bindings/document.lm2#L63427)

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

  **Форма вызова [`cJSON_AddStringToObject`](../../docs/core_catalog/bindings/document.lm2#L63427):**

  ```lm2
  document.json\cjson\AddStringToObject(input_object input_name input_string)
  ```

  **Реализация C:** [cJSON.c:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2195)

  Источник: [cJSON.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-275) · [LMX adapter: document.lm2:63419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63419) · [test.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-171)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_123a39cfe586905a).

  <a id="reading-method-capi_123a39cfe586905a"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\AddTrueToObject`](../../docs/core_catalog/bindings/document.lm2#L63388)

  **Форма вызова [`cJSON_AddTrueToObject`](../../docs/core_catalog/bindings/document.lm2#L63388):**

  ```lm2
  document.json\cjson\AddTrueToObject(input_object input_name)
  ```

  **Реализация C:** [cJSON.c:2147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2147)

  Источник: [cJSON.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-271) · [LMX adapter: document.lm2:63355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63355)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_96b4a336b95e6828).

  <a id="reading-method-capi_96b4a336b95e6828"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\CreateObject`](../../docs/core_catalog/bindings/document.lm2#L63887)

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

  **Форма вызова [`cJSON_CreateObject`](../../docs/core_catalog/bindings/document.lm2#L63887):**

  ```lm2
  document.json\cjson\CreateObject()
  ```

  **Реализация C:** [cJSON.c:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2594)

  Источник: [cJSON.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-210) · [LMX adapter: document.lm2:63866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63866) · [test.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_06f026ea9c0a7001).

  <a id="reading-method-capi_06f026ea9c0a7001"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\CreateObjectReference`](../../docs/core_catalog/bindings/document.lm2#L63978)

  Создайте object/array, который ссылается только на его элементы, чтобы они не были освобождены cJSON_Delete.

  **Форма вызова [`cJSON_CreateObjectReference`](../../docs/core_catalog/bindings/document.lm2#L63978):**

  ```lm2
  document.json\cjson\CreateObjectReference(input_child)
  ```

  **Реализация C:** [cJSON.c:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2545)

  Источник: [cJSON.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-215) · [LMX adapter: document.lm2:63967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63967) · [cJSON.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-217) · [LMX adapter: document.lm2:63967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63967)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_4572a5afe012f72c).

  <a id="reading-method-capi_4572a5afe012f72c"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\DeleteItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L63648)

  **Форма вызова [`cJSON_DeleteItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L63648):**

  ```lm2
  document.json\cjson\DeleteItemFromObject(input_object input_string)
  ```

  **Реализация C:** [cJSON.c:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2308)

  Источник: [cJSON.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-244) · [LMX adapter: document.lm2:63642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63642)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_6a81a6b560582431).

  <a id="reading-method-capi_6a81a6b560582431"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\DetachItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L63632)

  **Форма вызова [`cJSON_DetachItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L63632):**

  ```lm2
  document.json\cjson\DetachItemFromObject(input_object input_string)
  ```

  **Реализация C:** [cJSON.c:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2294)

  Источник: [cJSON.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-242) · [LMX adapter: document.lm2:63625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63625)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_b7e2e074353e57a1).

  <a id="reading-method-capi_b7e2e074353e57a1"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\IsObject`](../../docs/core_catalog/bindings/document.lm2#L63209)

  **Форма вызова [`cJSON_IsObject`](../../docs/core_catalog/bindings/document.lm2#L63209):**

  ```lm2
  document.json\cjson\IsObject(input_item)
  ```

  **Реализация C:** [cJSON.c:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3037)

  Источник: [cJSON.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-197) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63173)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_a563c3dcd6c9d40b).

  <a id="reading-method-capi_a563c3dcd6c9d40b"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\ReplaceItemInObject`](../../docs/core_catalog/bindings/document.lm2#L63710)

  **Форма вызова [`cJSON_ReplaceItemInObject`](../../docs/core_catalog/bindings/document.lm2#L63710):**

  ```lm2
  document.json\cjson\ReplaceItemInObject(input_object input_string input_newitem)
  ```

  **Реализация C:** [cJSON.c:2435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2435)

  Источник: [cJSON.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-251) · [LMX adapter: document.lm2:63701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63701)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_b287c1ebacdd63b8).

  <a id="reading-method-capi_b287c1ebacdd63b8"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object`](../../docs/core_catalog/bindings/document.lm2#L64836)

  строительство, разрушение, reference count

  **Форма вызова [`json_object`](../../docs/core_catalog/bindings/document.lm2#L64836):**

  ```lm2
  document.json\jansson\object()
  ```

  **Реализация C:** [value.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-65)

  Источник: [jansson.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-93) · [LMX adapter: document.lm2:64814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64814) · [jansson.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-95) · [LMX adapter: document.lm2:64814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64814)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_df3b87cba35b0d34).

  <a id="reading-method-capi_df3b87cba35b0d34"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_set`](../../docs/core_catalog/bindings/document.lm2#L64578)

  **Форма вызова [`json_object_set`](../../docs/core_catalog/bindings/document.lm2#L64578):**

  ```lm2
  document.json\jansson\object_set(input_object input_key input_value)
  ```

  **Реализация в заголовке:** [jansson.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-248) · [LMX adapter: document.lm2:64569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64569)

  Источник: [jansson.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-248) · [LMX adapter: document.lm2:64569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64569)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_6926838d71aa1297).

  <a id="reading-method-capi_6926838d71aa1297"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_set_new`](../../docs/core_catalog/bindings/document.lm2#L64585)

  **Форма вызова [`json_object_set_new`](../../docs/core_catalog/bindings/document.lm2#L64585):**

  ```lm2
  document.json\jansson\object_set_new(input_object input_key input_value)
  ```

  **Реализация C:** [value.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-146)

  Источник: [jansson.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-193) · [LMX adapter: document.lm2:64569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64569)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a1600c98a4ec8a45).

  <a id="reading-method-capi_a1600c98a4ec8a45"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_set_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64592)

  **Форма вызова [`json_object_set_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64592):**

  ```lm2
  document.json\jansson\object_set_new_nocheck(input_object input_key input_value)
  ```

  **Реализация C:** [value.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-117)

  Источник: [jansson.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-195) · [LMX adapter: document.lm2:64569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64569)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_9fa00a26348d6396).

  <a id="reading-method-capi_9fa00a26348d6396"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64599)

  **Форма вызова [`json_object_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64599):**

  ```lm2
  document.json\jansson\object_set_nocheck(input_object input_key input_value)
  ```

  **Реализация в заголовке:** [jansson.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-257) · [LMX adapter: document.lm2:64569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64569)

  Источник: [jansson.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-257) · [LMX adapter: document.lm2:64569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64569)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_db2cdf4417e59ae4).

  <a id="reading-method-capi_db2cdf4417e59ae4"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_setn`](../../docs/core_catalog/bindings/document.lm2#L64649)

  **Форма вызова [`json_object_setn`](../../docs/core_catalog/bindings/document.lm2#L64649):**

  ```lm2
  document.json\jansson\object_setn(input_object input_key input_key_len input_value)
  ```

  **Реализация в заголовке:** [jansson.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-252) · [LMX adapter: document.lm2:64638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64638)

  Источник: [jansson.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-252) · [LMX adapter: document.lm2:64638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64638)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_604d5b2e90993f06).

  <a id="reading-method-capi_604d5b2e90993f06"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_setn_new`](../../docs/core_catalog/bindings/document.lm2#L64657)

  **Форма вызова [`json_object_setn_new`](../../docs/core_catalog/bindings/document.lm2#L64657):**

  ```lm2
  document.json\jansson\object_setn_new(input_object input_key input_key_len input_value)
  ```

  **Реализация C:** [value.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-155)

  Источник: [jansson.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-194) · [LMX adapter: document.lm2:64638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64638)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_0832371603b01bc9).

  <a id="reading-method-capi_0832371603b01bc9"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_setn_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64665)

  **Форма вызова [`json_object_setn_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64665):**

  ```lm2
  document.json\jansson\object_setn_new_nocheck(input_object input_key input_key_len input_value)
  ```

  **Реализация C:** [value.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-125)

  Источник: [jansson.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-196) · [LMX adapter: document.lm2:64638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64638)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_7a445da625e4a061).

  <a id="reading-method-capi_7a445da625e4a061"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64673)

  **Форма вызова [`json_object_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64673):**

  ```lm2
  document.json\jansson\object_setn_nocheck(input_object input_key input_key_len input_value)
  ```

  **Реализация в заголовке:** [jansson.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-262) · [LMX adapter: document.lm2:64638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64638)

  Источник: [jansson.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-262) · [LMX adapter: document.lm2:64638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64638)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_ed03800cc7758b22).

  <a id="reading-method-capi_ed03800cc7758b22"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_update`](../../docs/core_catalog/bindings/document.lm2#L65034)

  **Форма вызова [`json_object_update`](../../docs/core_catalog/bindings/document.lm2#L65034):**

  ```lm2
  document.json\jansson\object_update(input_object input_other)
  ```

  **Реализация C:** [value.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-193)

  Источник: [jansson.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-201) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65028)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_8cf319e82df3b81f).

  <a id="reading-method-capi_8cf319e82df3b81f"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_update_existing`](../../docs/core_catalog/bindings/document.lm2#L65040)

  **Форма вызова [`json_object_update_existing`](../../docs/core_catalog/bindings/document.lm2#L65040):**

  ```lm2
  document.json\jansson\object_update_existing(input_object input_other)
  ```

  **Реализация C:** [value.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-209)

  Источник: [jansson.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-202) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65028)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_96450ad155847e8d).

  <a id="reading-method-capi_96450ad155847e8d"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_update_existing_new`](../../docs/core_catalog/bindings/document.lm2#L65046)

  **Форма вызова [`json_object_update_existing_new`](../../docs/core_catalog/bindings/document.lm2#L65046):**

  ```lm2
  document.json\jansson\object_update_existing_new(input_object input_other)
  ```

  **Реализация в заголовке:** [jansson.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-277) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65028)

  Источник: [jansson.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-277) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65028)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_d53ae2f80899f516).

  <a id="reading-method-capi_d53ae2f80899f516"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_update_missing`](../../docs/core_catalog/bindings/document.lm2#L65052)

  **Форма вызова [`json_object_update_missing`](../../docs/core_catalog/bindings/document.lm2#L65052):**

  ```lm2
  document.json\jansson\object_update_missing(input_object input_other)
  ```

  **Реализация C:** [value.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-225)

  Источник: [jansson.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-203) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65028)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_12b42e93aae5309c).

  <a id="reading-method-capi_12b42e93aae5309c"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_update_missing_new`](../../docs/core_catalog/bindings/document.lm2#L65058)

  **Форма вызова [`json_object_update_missing_new`](../../docs/core_catalog/bindings/document.lm2#L65058):**

  ```lm2
  document.json\jansson\object_update_missing_new(input_object input_other)
  ```

  **Реализация в заголовке:** [jansson.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-283) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65028)

  Источник: [jansson.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-283) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65028)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_f9b786af0ae451a1).

  <a id="reading-method-capi_f9b786af0ae451a1"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_update_new`](../../docs/core_catalog/bindings/document.lm2#L65064)

  **Форма вызова [`json_object_update_new`](../../docs/core_catalog/bindings/document.lm2#L65064):**

  ```lm2
  document.json\jansson\object_update_new(input_object input_other)
  ```

  **Реализация в заголовке:** [jansson.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-271) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65028)

  Источник: [jansson.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-271) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65028)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_246acb6a7ed3e814).

  <a id="reading-method-capi_246acb6a7ed3e814"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_update_recursive`](../../docs/core_catalog/bindings/document.lm2#L65070)

  **Форма вызова [`json_object_update_recursive`](../../docs/core_catalog/bindings/document.lm2#L65070):**

  ```lm2
  document.json\jansson\object_update_recursive(input_object input_other)
  ```

  **Реализация C:** [value.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-276)

  Источник: [jansson.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-204) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65028)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_8668468f258e04fe).

  <a id="reading-method-capi_8668468f258e04fe"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

### Поиск и обход полей

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `iter`, `key`, `string`, `key_len` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |

- [`document.json\GetObjectItem`](../../docs/core_catalog/bindings/document.lm2#L63484)

  Получите предмет "string" с object. Нечувствителен к регистру.

  **Форма вызова [`cJSON_GetObjectItem`](../../docs/core_catalog/bindings/document.lm2#L63484):**

  ```lm2
  document.json\cjson\GetObjectItem(input_object input_string)
  ```

  **Реализация C:** [cJSON.c:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1968)

  Источник: [cJSON.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-177) · [LMX adapter: document.lm2:63476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63476) · [cJSON.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-178) · [LMX adapter: document.lm2:63476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63476)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_4fc6f4796a64735d).

  <a id="reading-method-capi_4fc6f4796a64735d"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63490)

  **Форма вызова [`cJSON_GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63490):**

  ```lm2
  document.json\cjson\GetObjectItemCaseSensitive(input_object input_string)
  ```

  **Реализация C:** [cJSON.c:1973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1973)

  Источник: [cJSON.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-179) · [LMX adapter: document.lm2:63476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63476)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_d0b754680b26cd14).

  <a id="reading-method-capi_d0b754680b26cd14"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\HasObjectItem`](../../docs/core_catalog/bindings/document.lm2#L63817)

  **Форма вызова [`cJSON_HasObjectItem`](../../docs/core_catalog/bindings/document.lm2#L63817):**

  ```lm2
  document.json\cjson\HasObjectItem(input_object input_string)
  ```

  **Реализация C:** [cJSON.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1978)

  Источник: [cJSON.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-180) · [LMX adapter: document.lm2:63810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63810)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0c8915191b68c279).

  <a id="reading-method-capi_0c8915191b68c279"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_get`](../../docs/core_catalog/bindings/document.lm2#L64372)

  **Форма вызова [`json_object_get`](../../docs/core_catalog/bindings/document.lm2#L64372):**

  ```lm2
  document.json\jansson\object_get(input_object input_key)
  ```

  **Реализация C:** [value.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-100)

  Источник: [jansson.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-189) · [LMX adapter: document.lm2:64365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64365)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_afffdcd3a11c9e43).

  <a id="reading-method-capi_afffdcd3a11c9e43"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_getn`](../../docs/core_catalog/bindings/document.lm2#L64399)

  **Форма вызова [`json_object_getn`](../../docs/core_catalog/bindings/document.lm2#L64399):**

  ```lm2
  document.json\jansson\object_getn(input_object input_key input_key_len)
  ```

  **Реализация C:** [value.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-107)

  Источник: [jansson.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-191) · [LMX adapter: document.lm2:64390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64390)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_1642e37251124437).

  <a id="reading-method-capi_1642e37251124437"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_iter`](../../docs/core_catalog/bindings/document.lm2#L65088)

  **Форма вызова [`json_object_iter`](../../docs/core_catalog/bindings/document.lm2#L65088):**

  ```lm2
  document.json\jansson\object_iter(input_object)
  ```

  **Реализация C:** [value.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-288)

  Источник: [jansson.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-205) · [LMX adapter: document.lm2:65083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65083)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e72b38bd02231c31).

  <a id="reading-method-capi_e72b38bd02231c31"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_iter_at`](../../docs/core_catalog/bindings/document.lm2#L64547)

  **Форма вызова [`json_object_iter_at`](../../docs/core_catalog/bindings/document.lm2#L64547):**

  ```lm2
  document.json\jansson\object_iter_at(input_object input_key)
  ```

  **Реализация C:** [value.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-298)

  Источник: [jansson.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-206) · [LMX adapter: document.lm2:64540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64540)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a9f9ed56186d5497).

  <a id="reading-method-capi_a9f9ed56186d5497"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_iter_key`](../../docs/core_catalog/bindings/document.lm2#L64852)

  **Форма вызова [`json_object_iter_key`](../../docs/core_catalog/bindings/document.lm2#L64852):**

  ```lm2
  document.json\jansson\object_iter_key(input_iter)
  ```

  **Реализация C:** [value.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-318)

  Источник: [jansson.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-209) · [LMX adapter: document.lm2:64847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64847)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_16bd40e6dde5530b).

  <a id="reading-method-capi_16bd40e6dde5530b"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L64870)

  **Форма вызова [`json_object_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L64870):**

  ```lm2
  document.json\jansson\object_iter_key_len(input_iter)
  ```

  **Реализация C:** [value.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-325)

  Источник: [jansson.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-210) · [LMX adapter: document.lm2:64865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64865)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_194636187f291866).

  <a id="reading-method-capi_194636187f291866"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_iter_next`](../../docs/core_catalog/bindings/document.lm2#L64709)

  **Форма вызова [`json_object_iter_next`](../../docs/core_catalog/bindings/document.lm2#L64709):**

  ```lm2
  document.json\jansson\object_iter_next(input_object input_iter)
  ```

  **Реализация C:** [value.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-308)

  Источник: [jansson.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-208) · [LMX adapter: document.lm2:64702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64702)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_b18e5190b4f150a7).

  <a id="reading-method-capi_b18e5190b4f150a7"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_iter_set`](../../docs/core_catalog/bindings/document.lm2#L64723)

  **Форма вызова [`json_object_iter_set`](../../docs/core_catalog/bindings/document.lm2#L64723):**

  ```lm2
  document.json\jansson\object_iter_set(input_object input_iter input_value)
  ```

  **Реализация в заголовке:** [jansson.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-267) · [LMX adapter: document.lm2:64714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64714)

  Источник: [jansson.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-267) · [LMX adapter: document.lm2:64714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64714)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_bc4ba060d23de549).

  <a id="reading-method-capi_bc4ba060d23de549"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_iter_set_new`](../../docs/core_catalog/bindings/document.lm2#L64730)

  **Форма вызова [`json_object_iter_set_new`](../../docs/core_catalog/bindings/document.lm2#L64730):**

  ```lm2
  document.json\jansson\object_iter_set_new(input_object input_iter input_value)
  ```

  **Реализация C:** [value.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-339)

  Источник: [jansson.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-212) · [LMX adapter: document.lm2:64714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64714)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_1ad545e32d6ba13e).

  <a id="reading-method-capi_1ad545e32d6ba13e"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_iter_value`](../../docs/core_catalog/bindings/document.lm2#L64861)

  **Форма вызова [`json_object_iter_value`](../../docs/core_catalog/bindings/document.lm2#L64861):**

  ```lm2
  document.json\jansson\object_iter_value(input_iter)
  ```

  **Реализация C:** [value.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-332)

  Источник: [jansson.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-211) · [LMX adapter: document.lm2:64856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64856)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a0e6b0b13694788d).

  <a id="reading-method-capi_a0e6b0b13694788d"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_key_to_iter`](../../docs/core_catalog/bindings/document.lm2#L64165)

  **Форма вызова [`json_object_key_to_iter`](../../docs/core_catalog/bindings/document.lm2#L64165):**

  ```lm2
  document.json\jansson\object_key_to_iter(input_key)
  ```

  **Реализация C:** [value.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-349)

  Источник: [jansson.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-207) · [LMX adapter: document.lm2:64160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_df16e3d0369d958f).

  <a id="reading-method-capi_df16e3d0369d958f"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_size`](../../docs/core_catalog/bindings/document.lm2#L64918)

  **Форма вызова [`json_object_size`](../../docs/core_catalog/bindings/document.lm2#L64918):**

  ```lm2
  document.json\jansson\object_size(input_object)
  ```

  <a id="worked-capi_7a1ab211076e92c9"></a>
  **Пример на LMX · `json_object_size`**

  Сравним результат `object_size` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t document.json\jansson\object_size(object)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [value.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-90)

  Источник: [jansson.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-188) · [LMX adapter: document.lm2:64913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64913)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_7a1ab211076e92c9).

  <a id="reading-method-capi_7a1ab211076e92c9"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

### Изменение, извлечение и удаление

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `newitem`, `target` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `string`, `key`, `key_len` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |

- [`document.json\cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/document.lm2#L63254)

  Учитывая корневой object и целевой object, создайте pointer от одного к другому.

  **Форма вызова [`cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/document.lm2#L63254):**

  ```lm2
  document.json\cjson\cJSONUtils_FindPointerFromObjectTo(input_object input_target)
  ```

  **Реализация C:** [cJSON_Utils.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-198)

  Источник: [cJSON_Utils.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-77) · [LMX adapter: document.lm2:63247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63247) · [cJSON_Utils.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-78) · [LMX adapter: document.lm2:63247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63247)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_49935e5612b8f5ae).

  <a id="reading-method-capi_49935e5612b8f5ae"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63168)

  **Форма вызова [`cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63168):**

  ```lm2
  document.json\cjson\cJSONUtils_SortObjectCaseSensitive(input_object)
  ```

  **Реализация C:** [cJSON_Utils.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1316)

  Источник: [cJSON_Utils.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-82) · [LMX adapter: document.lm2:63158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63158)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_9981830564d954f0).

  <a id="reading-method-capi_9981830564d954f0"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63654)

  **Форма вызова [`cJSON_DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63654):**

  ```lm2
  document.json\cjson\DeleteItemFromObjectCaseSensitive(input_object input_string)
  ```

  **Реализация C:** [cJSON.c:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2313)

  Источник: [cJSON.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-245) · [LMX adapter: document.lm2:63642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63642)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0f9e66223f1bfa29).

  <a id="reading-method-capi_0f9e66223f1bfa29"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63638)

  **Форма вызова [`cJSON_DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63638):**

  ```lm2
  document.json\cjson\DetachItemFromObjectCaseSensitive(input_object input_string)
  ```

  **Реализация C:** [cJSON.c:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2301)

  Источник: [cJSON.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-243) · [LMX adapter: document.lm2:63625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63625)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_a7e695f9f8d08be0).

  <a id="reading-method-capi_a7e695f9f8d08be0"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63717)

  **Форма вызова [`cJSON_ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63717):**

  ```lm2
  document.json\cjson\ReplaceItemInObjectCaseSensitive(input_object input_string input_newitem)
  ```

  **Реализация C:** [cJSON.c:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2440)

  Источник: [cJSON.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-252) · [LMX adapter: document.lm2:63701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63701)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_91544beecd21763f).

  <a id="reading-method-capi_91544beecd21763f"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_clear`](../../docs/core_catalog/bindings/document.lm2#L65079)

  **Форма вызова [`json_object_clear`](../../docs/core_catalog/bindings/document.lm2#L65079):**

  ```lm2
  document.json\jansson\object_clear(input_object)
  ```

  **Реализация C:** [value.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-181)

  Источник: [jansson.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-200) · [LMX adapter: document.lm2:65074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65074)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_200ba5602528a847).

  <a id="reading-method-capi_200ba5602528a847"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_del`](../../docs/core_catalog/bindings/document.lm2#L64536)

  **Форма вызова [`json_object_del`](../../docs/core_catalog/bindings/document.lm2#L64536):**

  ```lm2
  document.json\jansson\object_del(input_object input_key)
  ```

  **Реализация C:** [value.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-164)

  Источник: [jansson.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-198) · [LMX adapter: document.lm2:64529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_4da1123788a4be94).

  <a id="reading-method-capi_4da1123788a4be94"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_deln`](../../docs/core_catalog/bindings/document.lm2#L64613)

  **Форма вызова [`json_object_deln`](../../docs/core_catalog/bindings/document.lm2#L64613):**

  ```lm2
  document.json\jansson\object_deln(input_object input_key input_key_len)
  ```

  **Реализация C:** [value.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-171)

  Источник: [jansson.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-199) · [LMX adapter: document.lm2:64604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64604)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_d9b3ba101d370768).

  <a id="reading-method-capi_d9b3ba101d370768"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.json\object_seed`](../../docs/core_catalog/bindings/document.lm2#L65117)

  геттеры, сеттеры, манипуляция

  **Форма вызова [`json_object_seed`](../../docs/core_catalog/bindings/document.lm2#L65117):**

  ```lm2
  document.json\jansson\object_seed(input_seed)
  ```

  <a id="worked-capi_907532dff4e6022c"></a>
  **Пример на LMX · `json_object_seed`**

  Посчитаем вызовы `object_seed` при обработке очередного элемента.

  ```lm2
  if: hasItem
      document.json\jansson\object_seed(seed)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вернитесь к потокобезопасной версии

  </details>

  **Реализация C — варианты исходников:** [hashtable_seed.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-199) · [hashtable_seed.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-220) · [hashtable_seed.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-247) · [hashtable_seed.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-267)

  Источник: [hashtable_seed.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-266) · [jansson.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-185) · [LMX adapter: document.lm2:65112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65112)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_907532dff4e6022c).

  <a id="reading-method-capi_907532dff4e6022c"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

<a id="purpose-arrays"></a>
## Массивы и элементы

Массив хранит упорядоченные значения. Индекс выбирает элемент, размер считает элементы; добавление, замена, извлечение и удаление различаются тем, что происходит с владением узлом.

| Аргументы | Назначение и использование |
| --- | --- |
| `array`, `value`, `item`, `parent`, `newitem`, `child`, `replacement` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `index`, `which`, `count`, `ind` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `numbers`, `strings` | Скалярное значение, исходный текст или массив значений для создания JSON. Sort в NCJ обозначает разновидность JSON-узла. |

- [`document.json\cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/document.lm2#L63442)

  Утилита для создания записей array патчей.

  **Форма вызова [`cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/document.lm2#L63442):**

  ```lm2
  document.json\cjson\cJSONUtils_AddPatchToArray(input_array input_operation input_path input_value)
  ```

  **Реализация C:** [cJSON_Utils.c:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1136)

  Источник: [cJSON_Utils.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-41) · [LMX adapter: document.lm2:63432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63432) · [cJSON_Utils.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-42) · [LMX adapter: document.lm2:63432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63432)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_a07c7d30624aa936).

  <a id="reading-method-capi_a07c7d30624aa936"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\AddItemReferenceToArray`](../../docs/core_catalog/bindings/document.lm2#L63914)

  Добавить ссылку на элемент в указанный array/object. Используйте это, если вы хотите добавить существующий cJSON к новому cJSON, но не хотите повредить существующий cJSON.

  **Форма вызова [`cJSON_AddItemReferenceToArray`](../../docs/core_catalog/bindings/document.lm2#L63914):**

  ```lm2
  document.json\cjson\AddItemReferenceToArray(input_array input_item)
  ```

  **Реализация C:** [cJSON.c:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2115)

  Источник: [cJSON.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-234) · [LMX adapter: document.lm2:63906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63906) · [cJSON.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-235) · [LMX adapter: document.lm2:63906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63906)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_b4e1b120b313bb47).

  <a id="reading-method-capi_b4e1b120b313bb47"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\AddItemToArray`](../../docs/core_catalog/bindings/document.lm2#L63921)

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

  **Форма вызова [`cJSON_AddItemToArray`](../../docs/core_catalog/bindings/document.lm2#L63921):**

  ```lm2
  document.json\cjson\AddItemToArray(input_array input_item)
  ```

  **Реализация C:** [cJSON.c:2046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2046)

  Источник: [cJSON.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-227) · [LMX adapter: document.lm2:63906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63906) · [cJSON.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-228) · [LMX adapter: document.lm2:63906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63906)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_ef79228db58cf768).

  <a id="reading-method-capi_ef79228db58cf768"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\CreateArray`](../../docs/core_catalog/bindings/document.lm2#L63871)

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

  **Форма вызова [`cJSON_CreateArray`](../../docs/core_catalog/bindings/document.lm2#L63871):**

  ```lm2
  document.json\cjson\CreateArray()
  ```

  **Реализация C:** [cJSON.c:2583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2583)

  Источник: [cJSON.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-209) · [LMX adapter: document.lm2:63866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63866) · [test.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-194)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_ddc3525e2fb4c934).

  <a id="reading-method-capi_ddc3525e2fb4c934"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\CreateArrayReference`](../../docs/core_catalog/bindings/document.lm2#L63972)

  **Форма вызова [`cJSON_CreateArrayReference`](../../docs/core_catalog/bindings/document.lm2#L63972):**

  ```lm2
  document.json\cjson\CreateArrayReference(input_child)
  ```

  **Реализация C:** [cJSON.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2556)

  Источник: [cJSON.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-218) · [LMX adapter: document.lm2:63967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63967)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_12d7a6c318ff6b47).

  <a id="reading-method-capi_12d7a6c318ff6b47"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\CreateDoubleArray`](../../docs/core_catalog/bindings/document.lm2#L63562)

  **Форма вызова [`cJSON_CreateDoubleArray`](../../docs/core_catalog/bindings/document.lm2#L63562):**

  ```lm2
  document.json\cjson\CreateDoubleArray(input_numbers input_count)
  ```

  **Реализация C:** [cJSON.c:2686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2686)

  Источник: [cJSON.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-224) · [LMX adapter: document.lm2:63555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63555)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_6de62591e40aaef6).

  <a id="reading-method-capi_6de62591e40aaef6"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\CreateFloatArray`](../../docs/core_catalog/bindings/document.lm2#L63574)

  **Форма вызова [`cJSON_CreateFloatArray`](../../docs/core_catalog/bindings/document.lm2#L63574):**

  ```lm2
  document.json\cjson\CreateFloatArray(input_numbers input_count)
  ```

  **Реализация C:** [cJSON.c:2646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2646)

  Источник: [cJSON.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-223) · [LMX adapter: document.lm2:63567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63567)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_73a73a8a11767810).

  <a id="reading-method-capi_73a73a8a11767810"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\CreateIntArray`](../../docs/core_catalog/bindings/document.lm2#L63588)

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

  **Форма вызова [`cJSON_CreateIntArray`](../../docs/core_catalog/bindings/document.lm2#L63588):**

  ```lm2
  document.json\cjson\CreateIntArray(input_numbers input_count)
  ```

  **Реализация C:** [cJSON.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2606)

  Источник: [cJSON.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-220) · [LMX adapter: document.lm2:63579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63579) · [cJSON.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-222) · [LMX adapter: document.lm2:63579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63579)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_d868d9881e6c8bea).

  <a id="reading-method-capi_d868d9881e6c8bea"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\CreateStringArray`](../../docs/core_catalog/bindings/document.lm2#L63520)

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

  **Форма вызова [`cJSON_CreateStringArray`](../../docs/core_catalog/bindings/document.lm2#L63520):**

  ```lm2
  document.json\cjson\CreateStringArray(input_strings input_count)
  ```

  **Реализация C:** [cJSON.c:2726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2726)

  Источник: [cJSON.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-225) · [LMX adapter: document.lm2:63513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63513) · [test.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-185)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_6a4825ad69241e2d).

  <a id="reading-method-capi_6a4825ad69241e2d"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\DeleteItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L63752)

  **Форма вызова [`cJSON_DeleteItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L63752):**

  ```lm2
  document.json\cjson\DeleteItemFromArray(input_array input_which)
  ```

  **Реализация C:** [cJSON.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2289)

  Источник: [cJSON.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-241) · [LMX adapter: document.lm2:63746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63746)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_5516e9f341108c34).

  <a id="reading-method-capi_5516e9f341108c34"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\DetachItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L63742)

  **Форма вызова [`cJSON_DetachItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L63742):**

  ```lm2
  document.json\cjson\DetachItemFromArray(input_array input_which)
  ```

  **Реализация C:** [cJSON.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2279)

  Источник: [cJSON.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-240) · [LMX adapter: document.lm2:63735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63735)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_96fd59068a047c58).

  <a id="reading-method-capi_96fd59068a047c58"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\DetachItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L63601)

  Удалить/отсоединить элементы из array/object.

  **Форма вызова [`cJSON_DetachItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L63601):**

  ```lm2
  document.json\cjson\DetachItemViaPointer(input_parent input_item)
  ```

  **Реализация C:** [cJSON.c:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2243)

  Источник: [cJSON.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-238) · [LMX adapter: document.lm2:63593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63593) · [cJSON.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-239) · [LMX adapter: document.lm2:63593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63593)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c0efa9342246610d).

  <a id="reading-method-capi_c0efa9342246610d"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\GetArrayItem`](../../docs/core_catalog/bindings/document.lm2#L63830)

  Получите номер элемента "index" из array "array". Возвращает NULL в случае неудачи.

  **Форма вызова [`cJSON_GetArrayItem`](../../docs/core_catalog/bindings/document.lm2#L63830):**

  ```lm2
  document.json\cjson\GetArrayItem(input_array input_index)
  ```

  **Реализация C:** [cJSON.c:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1926)

  Источник: [cJSON.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-175) · [LMX adapter: document.lm2:63822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63822) · [cJSON.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-176) · [LMX adapter: document.lm2:63822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63822)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_7ab11c51415909db).

  <a id="reading-method-capi_7ab11c51415909db"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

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
          root :@document.json\cjson\cJSON document.json\Parse(@pricesJson[0])
          standard.assert(root != 0)
          prices :@document.json\cjson\cJSON document.json\GetObjectItemCaseSensitive(root, @pricesKey[0])
          standard.assert(document.json\IsArray(prices))
          count :int document.json\GetArraySize(prices)
          total :double 0
          i :int 0
          while: i < count
              total := total + document.json\GetNumberValue(document.json\GetArrayItem(prices, i))
              i := i + 1
          standard.assert(count = 3 && total = 37)
          document.json\Delete(root)
          standard.assert(count = 3 && total = 37)
          standard.puts("prices: 3, total: 37")
          return: 0
  ```

  Сумма 12, 18 и 7 равна 37. Удаление корня освобождает также массив и его элементы; программа печатает prices: 3, total: 37.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_array_total.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_array_total.lm3&lang=ru&ref=main#line-1)

- [`document.json\GetArraySize`](../../docs/core_catalog/bindings/document.lm2#L63963)

  Возвращает количество элементов в array (или object).

  **Форма вызова [`cJSON_GetArraySize`](../../docs/core_catalog/bindings/document.lm2#L63963):**

  ```lm2
  document.json\cjson\GetArraySize(input_array)
  ```

  **Реализация C:** [cJSON.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1884)

  Источник: [cJSON.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-173) · [LMX adapter: document.lm2:63957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63957) · [cJSON.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-174) · [LMX adapter: document.lm2:63957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63957)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_7996a557560719f4).

  <a id="reading-method-capi_7996a557560719f4"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\InsertItemInArray`](../../docs/core_catalog/bindings/document.lm2#L63767)

  Обновить элементы array.

  **Форма вызова [`cJSON_InsertItemInArray`](../../docs/core_catalog/bindings/document.lm2#L63767):**

  ```lm2
  document.json\cjson\InsertItemInArray(input_array input_which input_newitem)
  ```

  **Реализация C:** [cJSON.c:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2319)

  Источник: [cJSON.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-247) · [LMX adapter: document.lm2:63757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63757) · [cJSON.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-248) · [LMX adapter: document.lm2:63757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63757)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0f91941d3da3dfc9).

  <a id="reading-method-capi_0f91941d3da3dfc9"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\IsArray`](../../docs/core_catalog/bindings/document.lm2#L63178)

  **Форма вызова [`cJSON_IsArray`](../../docs/core_catalog/bindings/document.lm2#L63178):**

  ```lm2
  document.json\cjson\IsArray(input_item)
  ```

  **Реализация C:** [cJSON.c:3027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3027)

  Источник: [cJSON.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-196) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63173)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_40f72071b318024b).

  <a id="reading-method-capi_40f72071b318024b"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\ReplaceItemInArray`](../../docs/core_catalog/bindings/document.lm2#L63774)

  **Форма вызова [`cJSON_ReplaceItemInArray`](../../docs/core_catalog/bindings/document.lm2#L63774):**

  ```lm2
  document.json\cjson\ReplaceItemInArray(input_array input_which input_newitem)
  ```

  **Реализация C:** [cJSON.c:2402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2402)

  Источник: [cJSON.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-250) · [LMX adapter: document.lm2:63757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63757)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_e8fcbd1498ab55f2).

  <a id="reading-method-capi_e8fcbd1498ab55f2"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\ReplaceItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L63313)

  **Форма вызова [`cJSON_ReplaceItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L63313):**

  ```lm2
  document.json\cjson\ReplaceItemViaPointer(input_parent input_item input_replacement)
  ```

  **Реализация C:** [cJSON.c:2353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2353)

  Источник: [cJSON.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-249) · [LMX adapter: document.lm2:63305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63305)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_e6ef052750e8a8e5).

  <a id="reading-method-capi_e6ef052750e8a8e5"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\array`](../../docs/core_catalog/bindings/document.lm2#L64820)

  array **

  **Форма вызова [`json_array`](../../docs/core_catalog/bindings/document.lm2#L64820):**

  ```lm2
  document.json\jansson\array()
  ```

  **Реализация C:** [value.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-433)

  Источник: [value.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-431) · [jansson.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-96) · [LMX adapter: document.lm2:64814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64814)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_93fa6a62ecd0e15c).

  <a id="reading-method-capi_93fa6a62ecd0e15c"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\array_append`](../../docs/core_catalog/bindings/document.lm2#L64995)

  **Форма вызова [`json_array_append`](../../docs/core_catalog/bindings/document.lm2#L64995):**

  ```lm2
  document.json\jansson\array_append(input_array input_value)
  ```

  **Реализация в заголовке:** [jansson.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-303) · [LMX adapter: document.lm2:64989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64989)

  Источник: [jansson.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-303) · [LMX adapter: document.lm2:64989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64989)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_869cd83e6124370b).

  <a id="reading-method-capi_869cd83e6124370b"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\array_append_new`](../../docs/core_catalog/bindings/document.lm2#L65001)

  **Форма вызова [`json_array_append_new`](../../docs/core_catalog/bindings/document.lm2#L65001):**

  ```lm2
  document.json\jansson\array_append_new(input_array input_value)
  ```

  **Реализация C:** [value.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-533)

  Источник: [jansson.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-293) · [LMX adapter: document.lm2:64989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64989)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_dcde2798940ca59e).

  <a id="reading-method-capi_dcde2798940ca59e"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\array_clear`](../../docs/core_catalog/bindings/document.lm2#L64985)

  **Форма вызова [`json_array_clear`](../../docs/core_catalog/bindings/document.lm2#L64985):**

  ```lm2
  document.json\jansson\array_clear(input_array)
  ```

  **Реализация C:** [value.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-607)

  Источник: [jansson.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-296) · [LMX adapter: document.lm2:64980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64980)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_aaee72289201d4b0).

  <a id="reading-method-capi_aaee72289201d4b0"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\array_extend`](../../docs/core_catalog/bindings/document.lm2#L64976)

  **Форма вызова [`json_array_extend`](../../docs/core_catalog/bindings/document.lm2#L64976):**

  ```lm2
  document.json\jansson\array_extend(input_array input_other)
  ```

  **Реализация C:** [value.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-622)

  Источник: [jansson.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-297) · [LMX adapter: document.lm2:64970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64970)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_3929a38ea37369b5).

  <a id="reading-method-capi_3929a38ea37369b5"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\array_get`](../../docs/core_catalog/bindings/document.lm2#L64471)

  **Форма вызова [`json_array_get`](../../docs/core_catalog/bindings/document.lm2#L64471):**

  ```lm2
  document.json\jansson\array_get(input_array input_index)
  ```

  **Реализация C:** [value.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-468)

  Источник: [jansson.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-290) · [LMX adapter: document.lm2:64464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64464)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_0fdd7fd9f7c002e2).

  <a id="reading-method-capi_0fdd7fd9f7c002e2"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\array_insert`](../../docs/core_catalog/bindings/document.lm2#L64774)

  **Форма вызова [`json_array_insert`](../../docs/core_catalog/bindings/document.lm2#L64774):**

  ```lm2
  document.json\jansson\array_insert(input_array input_ind input_value)
  ```

  **Реализация в заголовке:** [jansson.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-307) · [LMX adapter: document.lm2:64765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64765)

  Источник: [jansson.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-307) · [LMX adapter: document.lm2:64765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64765)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e746b9dd76031947).

  <a id="reading-method-capi_e746b9dd76031947"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\array_insert_new`](../../docs/core_catalog/bindings/document.lm2#L64794)

  **Форма вызова [`json_array_insert_new`](../../docs/core_catalog/bindings/document.lm2#L64794):**

  ```lm2
  document.json\jansson\array_insert_new(input_array input_index input_value)
  ```

  **Реализация C:** [value.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-556)

  Источник: [jansson.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-294) · [LMX adapter: document.lm2:64785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64785)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_91fadc09aa8bb619).

  <a id="reading-method-capi_91fadc09aa8bb619"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\array_remove`](../../docs/core_catalog/bindings/document.lm2#L64760)

  **Форма вызова [`json_array_remove`](../../docs/core_catalog/bindings/document.lm2#L64760):**

  ```lm2
  document.json\jansson\array_remove(input_array input_index)
  ```

  **Реализация C:** [value.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-586)

  Источник: [jansson.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-295) · [LMX adapter: document.lm2:64753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64753)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_d40ab37dd578ba11).

  <a id="reading-method-capi_d40ab37dd578ba11"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\array_set`](../../docs/core_catalog/bindings/document.lm2#L64781)

  **Форма вызова [`json_array_set`](../../docs/core_catalog/bindings/document.lm2#L64781):**

  ```lm2
  document.json\jansson\array_set(input_array input_ind input_value)
  ```

  **Реализация в заголовке:** [jansson.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-299) · [LMX adapter: document.lm2:64765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64765)

  Источник: [jansson.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-299) · [LMX adapter: document.lm2:64765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64765)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_eb6cf46792a72f6e).

  <a id="reading-method-capi_eb6cf46792a72f6e"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\array_set_new`](../../docs/core_catalog/bindings/document.lm2#L64801)

  **Форма вызова [`json_array_set_new`](../../docs/core_catalog/bindings/document.lm2#L64801):**

  ```lm2
  document.json\jansson\array_set_new(input_array input_index input_value)
  ```

  **Реализация C:** [value.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-480)

  Источник: [jansson.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-292) · [LMX adapter: document.lm2:64785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64785)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_013046d98d4bfcf6).

  <a id="reading-method-capi_013046d98d4bfcf6"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.json\array_size`](../../docs/core_catalog/bindings/document.lm2#L64890)

  **Форма вызова [`json_array_size`](../../docs/core_catalog/bindings/document.lm2#L64890):**

  ```lm2
  document.json\jansson\array_size(input_array)
  ```

  <a id="worked-capi_304891d655ed20f0"></a>
  **Пример на LMX · `json_array_size`**

  Сравним результат `array_size` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t document.json\jansson\array_size(array)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [value.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-461)

  Источник: [jansson.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-289) · [LMX adapter: document.lm2:64885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64885)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_304891d655ed20f0).

  <a id="reading-method-capi_304891d655ed20f0"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

<a id="example-capi_7996a557560719f4"></a>
### Пример на LMX · `cJSON_GetArraySize`

Разберём JSON `[1,2,3]` и убедимся, что получен массив. Найдём индекс последнего элемента, считая с нуля.

```lm2
LastItemIndex:
    const: items :@document.json\cjson\cJSON
    return: int
    run:
        length :int document.json\cjson\GetArraySize(items)
        return: length - 1
```

В массиве три элемента, поэтому последний индекс равен 2. Для пустого массива метод возвращает −1.

[`cJSON_GetArraySize`](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_7996a557560719f4) · [Исходные данные](../../docs/core_catalog/bindings/systems_cjson.help.lm2#L52) · [Проверка вызова](../../docs/core_catalog/bindings/systems_cjson.help.lm2#L65)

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

- [`document.json\NCJaddstring`](../../docs/core_catalog/bindings/document.lm2#L65568)

  Добавьте atomic значение к object array или dict.

  **Форма вызова [`NCJaddstring`](../../docs/core_catalog/bindings/document.lm2#L65568):**

  ```lm2
  document.json\netcdf\NCJaddstring(input_json input_sort input_s)
  ```

  **Реализация C:** [ncjson.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-957)

  Источник: [ncjson.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-98) · [LMX adapter: document.lm2:65558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65558) · [ncjson.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-99) · [LMX adapter: document.lm2:65558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65558)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e35390824b54e6ef).

  <a id="reading-method-capi_e35390824b54e6ef"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJappendstring`](../../docs/core_catalog/bindings/document.lm2#L65582)

  Добавьте строковое значение в object array или dict.

  **Форма вызова [`NCJappendstring`](../../docs/core_catalog/bindings/document.lm2#L65582):**

  ```lm2
  document.json\netcdf\NCJappendstring(input_object input_sort input_s)
  ```

  **Реализация C:** [ncjson.c:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1071)

  Источник: [ncjson.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1069) · [ncjson.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-104) · [LMX adapter: document.lm2:65572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65572)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7068552461a41a37).

  <a id="reading-method-capi_7068552461a41a37"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJinsertstring`](../../docs/core_catalog/bindings/document.lm2#L65509)

  Вставьте пару ключ-значение в object dict. ключ и значение будут скопированы

  **Форма вызова [`NCJinsertstring`](../../docs/core_catalog/bindings/document.lm2#L65509):**

  ```lm2
  document.json\netcdf\NCJinsertstring(input_object input_key input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вставьте пару ключ-значение в object dict. ключ будет передан по стрдупу

  </details>

  **Реализация C:** [ncjson.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1016)

  Источник: [ncjson.c:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1014) · [ncjson.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-113) · [LMX adapter: document.lm2:65500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65500)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9e6b722a66fac293).

  <a id="reading-method-capi_9e6b722a66fac293"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJnewstring`](../../docs/core_catalog/bindings/document.lm2#L65465)

  Создать новый object json с заданным строковым содержимым.

  **Форма вызова [`NCJnewstring`](../../docs/core_catalog/bindings/document.lm2#L65465):**

  ```lm2
  document.json\netcdf\NCJnewstring(input_sort input_value input_jsonp)
  ```

  **Реализация C:** [ncjson.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-599)

  Источник: [ncjson.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-83) · [LMX adapter: document.lm2:65455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65455) · [ncjson.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-84) · [LMX adapter: document.lm2:65455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65455)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4839f8bbb92435c6).

  <a id="reading-method-capi_4839f8bbb92435c6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJnewstringn`](../../docs/core_catalog/bindings/document.lm2#L65495)

  Создайте новый object json с заданным содержимым подсчитанной string.

  **Форма вызова [`NCJnewstringn`](../../docs/core_catalog/bindings/document.lm2#L65495):**

  ```lm2
  document.json\netcdf\NCJnewstringn(input_sort input_len input_value input_jsonp)
  ```

  **Реализация C:** [ncjson.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-605)

  Источник: [ncjson.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-86) · [LMX adapter: document.lm2:65483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65483) · [ncjson.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-87) · [LMX adapter: document.lm2:65483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65483)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7f3f63a2957bff6d).

  <a id="reading-method-capi_7f3f63a2957bff6d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\CreateBool`](../../docs/core_catalog/bindings/document.lm2#L63123)

  **Форма вызова [`cJSON_CreateBool`](../../docs/core_catalog/bindings/document.lm2#L63123):**

  ```lm2
  document.json\cjson\CreateBool(input_boolean)
  ```

  **Реализация C:** [cJSON.c:2479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2479)

  Источник: [cJSON.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-204) · [LMX adapter: document.lm2:63118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63118)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0ec1f23e77ce61c8).

  <a id="reading-method-capi_0ec1f23e77ce61c8"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\CreateFalse`](../../docs/core_catalog/bindings/document.lm2#L63876)

  **Форма вызова [`cJSON_CreateFalse`](../../docs/core_catalog/bindings/document.lm2#L63876):**

  ```lm2
  document.json\cjson\CreateFalse()
  ```

  **Реализация C:** [cJSON.c:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2468)

  Источник: [cJSON.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-203) · [LMX adapter: document.lm2:63866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63866)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_8d882cbd2e36b344).

  <a id="reading-method-capi_8d882cbd2e36b344"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\CreateNull`](../../docs/core_catalog/bindings/document.lm2#L63882)

  Эти вызовы создают элемент cJSON соответствующего type.

  **Форма вызова [`cJSON_CreateNull`](../../docs/core_catalog/bindings/document.lm2#L63882):**

  ```lm2
  document.json\cjson\CreateNull()
  ```

  **Реализация C:** [cJSON.c:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2446)

  Источник: [cJSON.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-200) · [LMX adapter: document.lm2:63866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63866) · [cJSON.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-201) · [LMX adapter: document.lm2:63866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63866)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_55eb6cb3082f6b16).

  <a id="reading-method-capi_55eb6cb3082f6b16"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\CreateNumber`](../../docs/core_catalog/bindings/document.lm2#L63300)

  **Форма вызова [`cJSON_CreateNumber`](../../docs/core_catalog/bindings/document.lm2#L63300):**

  ```lm2
  document.json\cjson\CreateNumber(input_num)
  ```

  **Реализация C:** [cJSON.c:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2490)

  Источник: [cJSON.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-205) · [LMX adapter: document.lm2:63295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63295)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_72fec9bea70cfa89).

  <a id="reading-method-capi_72fec9bea70cfa89"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\CreateString`](../../docs/core_catalog/bindings/document.lm2#L63274)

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

  **Форма вызова [`cJSON_CreateString`](../../docs/core_catalog/bindings/document.lm2#L63274):**

  ```lm2
  document.json\cjson\CreateString(input_string)
  ```

  **Реализация C:** [cJSON.c:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2516)

  Источник: [cJSON.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-206) · [LMX adapter: document.lm2:63269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63269) · [test.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0896bc4d15671f96).

  <a id="reading-method-capi_0896bc4d15671f96"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\CreateStringReference`](../../docs/core_catalog/bindings/document.lm2#L63280)

  Создайте string, в которой string значений ссылается на string, чтобы она не была освобождена cJSON_Delete.

  **Форма вызова [`cJSON_CreateStringReference`](../../docs/core_catalog/bindings/document.lm2#L63280):**

  ```lm2
  document.json\cjson\CreateStringReference(input_string)
  ```

  **Реализация C:** [cJSON.c:2533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2533)

  Источник: [cJSON.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-212) · [LMX adapter: document.lm2:63269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63269) · [cJSON.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-214) · [LMX adapter: document.lm2:63269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63269)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_572f2d4478e81705).

  <a id="reading-method-capi_572f2d4478e81705"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\CreateTrue`](../../docs/core_catalog/bindings/document.lm2#L63892)

  **Форма вызова [`cJSON_CreateTrue`](../../docs/core_catalog/bindings/document.lm2#L63892):**

  ```lm2
  document.json\cjson\CreateTrue()
  ```

  **Реализация C:** [cJSON.c:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2457)

  Источник: [cJSON.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-202) · [LMX adapter: document.lm2:63866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63866)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c22f956b8c477581).

  <a id="reading-method-capi_c22f956b8c477581"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\GetNumberValue`](../../docs/core_catalog/bindings/document.lm2#L63233)

  **Форма вызова [`cJSON_GetNumberValue`](../../docs/core_catalog/bindings/document.lm2#L63233):**

  ```lm2
  document.json\cjson\GetNumberValue(input_item)
  ```

  <a id="worked-capi_298964f847a81abd"></a>
  **Пример на LMX · `cJSON_GetNumberValue`**

  В числовом узле item хранится цена 12,5. Найдём стоимость трёх штук.

  ```lm2
  double:
      unitPrice := document.json\cjson\GetNumberValue(item), total := 3.0 * unitPrice
  ```

  Получим 37,5. Тип узла проверяют до расчёта, поскольку для другого типа функция возвращает NaN.

  **Реализация C:** [cJSON.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-109)

  Источник: [cJSON.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-186) · [LMX adapter: document.lm2:63228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63228)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_298964f847a81abd).

  <a id="reading-method-capi_298964f847a81abd"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\GetStringValue`](../../docs/core_catalog/bindings/document.lm2#L63243)

  Проверьте type элемента и верните его значение

  **Форма вызова [`cJSON_GetStringValue`](../../docs/core_catalog/bindings/document.lm2#L63243):**

  ```lm2
  document.json\cjson\GetStringValue(input_item)
  ```

  **Реализация C:** [cJSON.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-99)

  Источник: [cJSON.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-184) · [LMX adapter: document.lm2:63237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63237) · [cJSON.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-185) · [LMX adapter: document.lm2:63237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63237)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_262fa54ff6113e0d).

  <a id="reading-method-capi_262fa54ff6113e0d"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\IsBool`](../../docs/core_catalog/bindings/document.lm2#L63183)

  **Форма вызова [`cJSON_IsBool`](../../docs/core_catalog/bindings/document.lm2#L63183):**

  ```lm2
  document.json\cjson\IsBool(input_item)
  ```

  **Реализация C:** [cJSON.c:2988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2988)

  Источник: [cJSON.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-192) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63173)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_6a0ddea37a20d74e).

  <a id="reading-method-capi_6a0ddea37a20d74e"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\IsFalse`](../../docs/core_catalog/bindings/document.lm2#L63188)

  **Форма вызова [`cJSON_IsFalse`](../../docs/core_catalog/bindings/document.lm2#L63188):**

  ```lm2
  document.json\cjson\IsFalse(input_item)
  ```

  **Реализация C:** [cJSON.c:2967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2967)

  Источник: [cJSON.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-190) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63173)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c571cb2e33aa3ded).

  <a id="reading-method-capi_c571cb2e33aa3ded"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\IsInvalid`](../../docs/core_catalog/bindings/document.lm2#L63194)

  Эти function проверяют type элемента.

  **Форма вызова [`cJSON_IsInvalid`](../../docs/core_catalog/bindings/document.lm2#L63194):**

  ```lm2
  document.json\cjson\IsInvalid(input_item)
  ```

  **Реализация C:** [cJSON.c:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2957)

  Источник: [cJSON.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-188) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63173) · [cJSON.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-189) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63173)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_f6edb7b8f71c3b58).

  <a id="reading-method-capi_f6edb7b8f71c3b58"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\IsNull`](../../docs/core_catalog/bindings/document.lm2#L63199)

  **Форма вызова [`cJSON_IsNull`](../../docs/core_catalog/bindings/document.lm2#L63199):**

  ```lm2
  document.json\cjson\IsNull(input_item)
  ```

  **Реализация C:** [cJSON.c:2997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2997)

  Источник: [cJSON.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-193) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63173)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_947bbfc53ed53b1c).

  <a id="reading-method-capi_947bbfc53ed53b1c"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\IsNumber`](../../docs/core_catalog/bindings/document.lm2#L63204)

  **Форма вызова [`cJSON_IsNumber`](../../docs/core_catalog/bindings/document.lm2#L63204):**

  ```lm2
  document.json\cjson\IsNumber(input_item)
  ```

  **Реализация C:** [cJSON.c:3007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3007)

  Источник: [cJSON.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-194) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63173)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_b9de74b4c3d2ce70).

  <a id="reading-method-capi_b9de74b4c3d2ce70"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\IsRaw`](../../docs/core_catalog/bindings/document.lm2#L63214)

  **Форма вызова [`cJSON_IsRaw`](../../docs/core_catalog/bindings/document.lm2#L63214):**

  ```lm2
  document.json\cjson\IsRaw(input_item)
  ```

  **Реализация C:** [cJSON.c:3047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3047)

  Источник: [cJSON.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-198) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63173)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_3c12740fda6d7661).

  <a id="reading-method-capi_3c12740fda6d7661"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\IsString`](../../docs/core_catalog/bindings/document.lm2#L63219)

  **Форма вызова [`cJSON_IsString`](../../docs/core_catalog/bindings/document.lm2#L63219):**

  ```lm2
  document.json\cjson\IsString(input_item)
  ```

  **Реализация C:** [cJSON.c:3017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3017)

  Источник: [cJSON.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-195) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63173)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_cfea6d78c22a84c5).

  <a id="reading-method-capi_cfea6d78c22a84c5"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\IsTrue`](../../docs/core_catalog/bindings/document.lm2#L63224)

  **Форма вызова [`cJSON_IsTrue`](../../docs/core_catalog/bindings/document.lm2#L63224):**

  ```lm2
  document.json\cjson\IsTrue(input_item)
  ```

  **Реализация C:** [cJSON.c:2977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2977)

  Источник: [cJSON.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-191) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63173)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_451fad2f91a06a8f).

  <a id="reading-method-capi_451fad2f91a06a8f"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\SetNumberHelper`](../../docs/core_catalog/bindings/document.lm2#L63730)

  помощник для макроса cJSON_SetNumberValue

  **Форма вызова [`cJSON_SetNumberHelper`](../../docs/core_catalog/bindings/document.lm2#L63730):**

  ```lm2
  document.json\cjson\SetNumberHelper(input_object input_number)
  ```

  **Реализация C:** [cJSON.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-411)

  Источник: [cJSON.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-282) · [LMX adapter: document.lm2:63722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63722) · [cJSON.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-283) · [LMX adapter: document.lm2:63722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63722)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_64fd9ff7160b37f2).

  <a id="reading-method-capi_64fd9ff7160b37f2"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\SetValuestring`](../../docs/core_catalog/bindings/document.lm2#L63666)

  Измените строку значений object cJSON_String, вступает в силу только в том случае, если type object — cJSON_String.

  **Форма вызова [`cJSON_SetValuestring`](../../docs/core_catalog/bindings/document.lm2#L63666):**

  ```lm2
  document.json\cjson\SetValuestring(input_object input_valuestring)
  ```

  **Реализация C:** [cJSON.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-430)

  Источник: [cJSON.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-285) · [LMX adapter: document.lm2:63658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63658) · [cJSON.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-286) · [LMX adapter: document.lm2:63658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63658)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_e0fcbbfe16a474bd).

  <a id="reading-method-capi_e0fcbbfe16a474bd"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\false`](../../docs/core_catalog/bindings/document.lm2#L64825)

  **Форма вызова [`json_false`](../../docs/core_catalog/bindings/document.lm2#L64825):**

  ```lm2
  document.json\jansson\false()
  ```

  **Реализация C:** [value.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-981)

  Источник: [jansson.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-104) · [LMX adapter: document.lm2:64814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64814)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e8a81c1c0eb2c33b).

  <a id="reading-method-capi_e8a81c1c0eb2c33b"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\integer`](../../docs/core_catalog/bindings/document.lm2#L64213)

  integer **

  **Форма вызова [`json_integer`](../../docs/core_catalog/bindings/document.lm2#L64213):**

  ```lm2
  document.json\jansson\integer(input_value)
  ```

  **Реализация C:** [value.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-884)

  Источник: [value.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-882) · [jansson.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-101) · [LMX adapter: document.lm2:64207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64207)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a7cffc64e44397ab).

  <a id="reading-method-capi_a7cffc64e44397ab"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\integer_set`](../../docs/core_catalog/bindings/document.lm2#L64697)

  **Форма вызова [`json_integer_set`](../../docs/core_catalog/bindings/document.lm2#L64697):**

  ```lm2
  document.json\jansson\integer_set(input_integer input_value)
  ```

  **Реализация C:** [value.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-901)

  Источник: [jansson.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-321) · [LMX adapter: document.lm2:64690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64690)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_3f0516e89a24bbe6).

  <a id="reading-method-capi_3f0516e89a24bbe6"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\integer_value`](../../docs/core_catalog/bindings/document.lm2#L64899)

  **Форма вызова [`json_integer_value`](../../docs/core_catalog/bindings/document.lm2#L64899):**

  ```lm2
  document.json\jansson\integer_value(input_integer)
  ```

  **Реализация C:** [value.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-894)

  Источник: [jansson.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-313) · [LMX adapter: document.lm2:64894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64894)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a25c15bc972eb10a).

  <a id="reading-method-capi_a25c15bc972eb10a"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\null`](../../docs/core_catalog/bindings/document.lm2#L64830)

  **Форма вызова [`json_null`](../../docs/core_catalog/bindings/document.lm2#L64830):**

  ```lm2
  document.json\jansson\null()
  ```

  **Реализация C:** [value.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-986)

  Источник: [jansson.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-106) · [LMX adapter: document.lm2:64814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64814)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_d45d771b27ee3a11).

  <a id="reading-method-capi_d45d771b27ee3a11"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\number_value`](../../docs/core_catalog/bindings/document.lm2#L64909)

  номер **

  **Форма вызова [`json_number_value`](../../docs/core_catalog/bindings/document.lm2#L64909):**

  ```lm2
  document.json\jansson\number_value(input_json)
  ```

  **Реализация C:** [value.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-965)

  Источник: [value.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-963) · [jansson.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-315) · [LMX adapter: document.lm2:64903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64903)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_d3554a9c0c990f82).

  <a id="reading-method-capi_d3554a9c0c990f82"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\real`](../../docs/core_catalog/bindings/document.lm2#L64190)

  настоящий **

  **Форма вызова [`json_real`](../../docs/core_catalog/bindings/document.lm2#L64190):**

  ```lm2
  document.json\jansson\real(input_value)
  ```

  **Реализация C:** [value.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-922)

  Источник: [value.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-920) · [jansson.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-102) · [LMX adapter: document.lm2:64184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64184)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e4e86c2173006d3f).

  <a id="reading-method-capi_e4e86c2173006d3f"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\real_set`](../../docs/core_catalog/bindings/document.lm2#L64685)

  **Форма вызова [`json_real_set`](../../docs/core_catalog/bindings/document.lm2#L64685):**

  ```lm2
  document.json\jansson\real_set(input_real input_value)
  ```

  **Реализация C:** [value.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-944)

  Источник: [jansson.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-322) · [LMX adapter: document.lm2:64678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64678)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_9c55e11a69a4709e).

  <a id="reading-method-capi_9c55e11a69a4709e"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\real_value`](../../docs/core_catalog/bindings/document.lm2#L64927)

  **Форма вызова [`json_real_value`](../../docs/core_catalog/bindings/document.lm2#L64927):**

  ```lm2
  document.json\jansson\real_value(input_real)
  ```

  **Реализация C:** [value.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-937)

  Источник: [jansson.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-314) · [LMX adapter: document.lm2:64922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64922)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_ddeb70d6e46238df).

  <a id="reading-method-capi_ddeb70d6e46238df"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\string`](../../docs/core_catalog/bindings/document.lm2#L64174)

  **Форма вызова [`json_string`](../../docs/core_catalog/bindings/document.lm2#L64174):**

  ```lm2
  document.json\jansson\string(input_value)
  ```

  **Реализация C:** [value.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-751)

  Источник: [jansson.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-97) · [LMX adapter: document.lm2:64169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64169)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a7e78d2668b00673).

  <a id="reading-method-capi_a7e78d2668b00673"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\string_length`](../../docs/core_catalog/bindings/document.lm2#L64945)

  **Форма вызова [`json_string_length`](../../docs/core_catalog/bindings/document.lm2#L64945):**

  ```lm2
  document.json\jansson\string_length(input_string)
  ```

  **Реализация C:** [value.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-772)

  Источник: [jansson.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-312) · [LMX adapter: document.lm2:64940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64940)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_096d9072c0f40e04).

  <a id="reading-method-capi_096d9072c0f40e04"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\string_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64179)

  **Форма вызова [`json_string_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64179):**

  ```lm2
  document.json\jansson\string_nocheck(input_value)
  ```

  **Реализация C:** [value.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-735)

  Источник: [jansson.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-99) · [LMX adapter: document.lm2:64169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64169)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_8731e3f85109456f).

  <a id="reading-method-capi_8731e3f85109456f"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\string_set`](../../docs/core_catalog/bindings/document.lm2#L64558)

  **Форма вызова [`json_string_set`](../../docs/core_catalog/bindings/document.lm2#L64558):**

  ```lm2
  document.json\jansson\string_set(input_string input_value)
  ```

  **Реализация C:** [value.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-805)

  Источник: [jansson.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-317) · [LMX adapter: document.lm2:64551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64551)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_674aba17385188a5).

  <a id="reading-method-capi_674aba17385188a5"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\string_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64564)

  **Форма вызова [`json_string_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64564):**

  ```lm2
  document.json\jansson\string_set_nocheck(input_string input_value)
  ```

  **Реализация C:** [value.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-779)

  Источник: [jansson.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-319) · [LMX adapter: document.lm2:64551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64551)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e93ebcd9c60f22c9).

  <a id="reading-method-capi_e93ebcd9c60f22c9"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\string_setn`](../../docs/core_catalog/bindings/document.lm2#L64626)

  **Форма вызова [`json_string_setn`](../../docs/core_catalog/bindings/document.lm2#L64626):**

  ```lm2
  document.json\jansson\string_setn(input_string input_value input_len)
  ```

  **Реализация C:** [value.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-812)

  Источник: [jansson.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-318) · [LMX adapter: document.lm2:64617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_dfce0d50b6d9b57d).

  <a id="reading-method-capi_dfce0d50b6d9b57d"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\string_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64633)

  **Форма вызова [`json_string_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64633):**

  ```lm2
  document.json\jansson\string_setn_nocheck(input_string input_value input_len)
  ```

  **Реализация C:** [value.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-786)

  Источник: [jansson.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-320) · [LMX adapter: document.lm2:64617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_8d5ae43ddf530b53).

  <a id="reading-method-capi_8d5ae43ddf530b53"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\string_value`](../../docs/core_catalog/bindings/document.lm2#L64936)

  **Форма вызова [`json_string_value`](../../docs/core_catalog/bindings/document.lm2#L64936):**

  ```lm2
  document.json\jansson\string_value(input_string)
  ```

  **Реализация C:** [value.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-765)

  Источник: [jansson.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-311) · [LMX adapter: document.lm2:64931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64931)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_109b988686584608).

  <a id="reading-method-capi_109b988686584608"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\stringn`](../../docs/core_catalog/bindings/document.lm2#L64225)

  **Форма вызова [`json_stringn`](../../docs/core_catalog/bindings/document.lm2#L64225):**

  ```lm2
  document.json\jansson\stringn(input_value input_len)
  ```

  **Реализация C:** [value.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-758)

  Источник: [jansson.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-98) · [LMX adapter: document.lm2:64218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64218)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a64763c3bd53caa7).

  <a id="reading-method-capi_a64763c3bd53caa7"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\stringn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64231)

  **Форма вызова [`json_stringn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64231):**

  ```lm2
  document.json\jansson\stringn_nocheck(input_value input_len)
  ```

  **Реализация C:** [value.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-742)

  Источник: [jansson.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-100) · [LMX adapter: document.lm2:64218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64218)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_0a007480efc1010f).

  <a id="reading-method-capi_0a007480efc1010f"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\true`](../../docs/core_catalog/bindings/document.lm2#L64842)

  простые значения **

  **Форма вызова [`json_true`](../../docs/core_catalog/bindings/document.lm2#L64842):**

  ```lm2
  document.json\jansson\true()
  ```

  **Реализация C:** [value.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-976)

  Источник: [value.c:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-974) · [jansson.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-103) · [LMX adapter: document.lm2:64814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64814)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_6226aa7f87b4e3c0).

  <a id="reading-method-capi_6226aa7f87b4e3c0"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

<a id="purpose-serialization"></a>
## Сериализация и запись JSON

Сериализация преобразует дерево в текст JSON. Результат может быть новым буфером, записью в предоставленный буфер или последовательностью вызовов обработчика вывода.

| Аргументы | Назначение и использование |
| --- | --- |
| `json`, `item`, `object`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `key` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `flags`, `fmt`, `buffer`, `output`, `length`, `prebuffer`, `format`, `callback` | Режим разбора/вывода, диагностическая ошибка и текстовый буфер либо callback. Jansson callback получает пользовательское data; output/textp получает выделенный текст там, где это предусмотрено. |

- [`document.json\NCJdump`](../../docs/core_catalog/bindings/document.lm2#L65685)

  дамп object NCjson* в выходной файл

  **Форма вызова [`NCJdump`](../../docs/core_catalog/bindings/document.lm2#L65685):**

  ```lm2
  document.json\netcdf\NCJdump(input_json input_flags input_arg3)
  ```

  **Реализация C:** [ncjson.c:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1301)

  Источник: [ncjson.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-130) · [LMX adapter: document.lm2:65674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65674) · [ncjson.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-131) · [LMX adapter: document.lm2:65674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65674)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_73f88ac109857adb).

  <a id="reading-method-capi_73f88ac109857adb"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJoverwrite`](../../docs/core_catalog/bindings/document.lm2#L65553)

  Перезаписать пару ключ-значение в object dict. Действуйте как NCJinsert, если ключ не найден.

  **Форма вызова [`NCJoverwrite`](../../docs/core_catalog/bindings/document.lm2#L65553):**

  ```lm2
  document.json\netcdf\NCJoverwrite(input_object input_key input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перезаписать пару ключ-значение в object dict.
  Если ключ не существует, действуйте как NCJinsert().

  </details>

  **Реализация C:** [ncjson.c:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1108)

  Источник: [ncjson.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1104) · [ncjson.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-116) · [LMX adapter: document.lm2:65543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65543)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e847800ca78f9c91).

  <a id="reading-method-capi_e847800ca78f9c91"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\Print`](../../docs/core_catalog/bindings/document.lm2#L63988)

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

  **Форма вызова [`cJSON_Print`](../../docs/core_catalog/bindings/document.lm2#L63988):**

  ```lm2
  document.json\cjson\Print(input_item)
  ```

  <a id="worked-capi_daa1ad85f1c3d335"></a>
  **Пример на LMX · `cJSON_Print`**

  Сохраним адрес, возвращённый `Print`, и проверим его перед обращением к данным.

  ```lm2
  address :@char document.json\cjson\Print(item)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [cJSON.c:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1302)

  Источник: [cJSON.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-161) · [LMX adapter: document.lm2:63982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63982) · [cJSON.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-162) · [LMX adapter: document.lm2:63982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63982)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_daa1ad85f1c3d335).

  <a id="reading-method-capi_daa1ad85f1c3d335"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.json\PrintBuffered`](../../docs/core_catalog/bindings/document.lm2#L63846)

  Преобразуйте объект cJSON в текст, используя стратегию буферизации. prebuffer — это предположение об окончательном размере. хорошее угадывание уменьшает перераспределение. fmt=0 дает неформатированное значение, =1 дает отформатированное

  **Форма вызова [`cJSON_PrintBuffered`](../../docs/core_catalog/bindings/document.lm2#L63846):**

  ```lm2
  document.json\cjson\PrintBuffered(input_item input_prebuffer input_fmt)
  ```

  **Реализация C:** [cJSON.c:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1312)

  Источник: [cJSON.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-165) · [LMX adapter: document.lm2:63835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63835) · [cJSON.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-166) · [LMX adapter: document.lm2:63835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63835)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_637eec934817bced).

  <a id="reading-method-capi_637eec934817bced"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.json\PrintPreallocated`](../../docs/core_catalog/bindings/document.lm2#L63792)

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

  **Форма вызова [`cJSON_PrintPreallocated`](../../docs/core_catalog/bindings/document.lm2#L63792):**

  ```lm2
  document.json\cjson\PrintPreallocated(input_item input_buffer input_length input_format)
  ```

  **Реализация C:** [cJSON.c:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1343)

  Источник: [cJSON.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-168) · [LMX adapter: document.lm2:63779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63779) · [cJSON.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-169) · [LMX adapter: document.lm2:63779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63779)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_f95daf60173b78e0).

  <a id="reading-method-capi_f95daf60173b78e0"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.json\PrintUnformatted`](../../docs/core_catalog/bindings/document.lm2#L63994)

  Преобразуйте объект cJSON в текст для передачи/хранения без какого-либо форматирования.

  **Форма вызова [`cJSON_PrintUnformatted`](../../docs/core_catalog/bindings/document.lm2#L63994):**

  ```lm2
  document.json\cjson\PrintUnformatted(input_item)
  ```

  **Реализация C:** [cJSON.c:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1307)

  Источник: [cJSON.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-163) · [LMX adapter: document.lm2:63982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63982) · [cJSON.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-164) · [LMX adapter: document.lm2:63982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63982)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_7a063f6659c8e1d6).

  <a id="reading-method-capi_7a063f6659c8e1d6"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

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
          root :@document.json\cjson\cJSON document.json\CreateObject()
          standard.assert(root != 0)
          standard.assert(document.json\AddStringToObject(root, @nameKey[0], @personName[0]) != 0)
          standard.assert(document.json\AddNumberToObject(root, @tasksKey[0], 3) != 0)
          encoded :@char document.json\PrintUnformatted(root)
          standard.assert(encoded != 0)
          standard.assert(standard.strcmp(encoded, "{\"name\":\"Ada \\\"L.\\\"\",\"tasks\":3}") = 0)
          restored :@document.json\cjson\cJSON document.json\Parse(encoded)
          standard.assert(restored != 0 && document.json\Compare(root, restored, 1))
          standard.puts(encoded)
          document.json\Delete(restored)
          document.json\free(encoded)
          document.json\Delete(root)
          return: 0
  ```

  Оба дерева совпадают. Строка и деревья имеют отдельное владение, поэтому после вывода освобождаем каждое из них.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_build_roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_build_roundtrip.lm3&lang=ru&ref=main#line-1)

- [`document.json\dump_callback`](../../docs/core_catalog/bindings/document.lm2#L64430)

  **Форма вызова [`json_dump_callback`](../../docs/core_catalog/bindings/document.lm2#L64430):**

  ```lm2
  document.json\jansson\dump_callback(input_json input_callback input_data input_flags)
  ```

  **Реализация C:** [dump.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-483)

  Источник: [jansson.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-399) · [LMX adapter: document.lm2:64418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64418)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_af4b923613ae09d9).

  <a id="reading-method-capi_af4b923613ae09d9"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.json\dump_file`](../../docs/core_catalog/bindings/document.lm2#L64386)

  **Форма вызова [`json_dump_file`](../../docs/core_catalog/bindings/document.lm2#L64386):**

  ```lm2
  document.json\jansson\dump_file(input_json input_path input_flags)
  ```

  **Реализация C:** [dump.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-468)

  Источник: [jansson.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-398) · [LMX adapter: document.lm2:64377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64377)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_ef98f85adcfbd30b).

  <a id="reading-method-capi_ef98f85adcfbd30b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.json\dumpb`](../../docs/core_catalog/bindings/document.lm2#L64459)

  **Форма вызова [`json_dumpb`](../../docs/core_catalog/bindings/document.lm2#L64459):**

  ```lm2
  document.json\jansson\dumpb(input_json input_buffer input_size input_flags)
  ```

  **Реализация C:** [dump.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-451)

  Источник: [jansson.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-395) · [LMX adapter: document.lm2:64449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64449)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_1a40d491e65c96a6).

  <a id="reading-method-capi_1a40d491e65c96a6"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.json\dumpf`](../../docs/core_catalog/bindings/document.lm2#L64444)

  **Форма вызова [`json_dumpf`](../../docs/core_catalog/bindings/document.lm2#L64444):**

  ```lm2
  document.json\jansson\dumpf(input_json input_output input_flags)
  ```

  **Реализация C:** [dump.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-460)

  Источник: [jansson.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-396) · [LMX adapter: document.lm2:64435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64435)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_1fde950fe44ebfe5).

  <a id="reading-method-capi_1fde950fe44ebfe5"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.json\dumpfd`](../../docs/core_catalog/bindings/document.lm2#L64413)

  **Форма вызова [`json_dumpfd`](../../docs/core_catalog/bindings/document.lm2#L64413):**

  ```lm2
  document.json\jansson\dumpfd(input_json input_output input_flags)
  ```

  **Реализация C:** [dump.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-464)

  Источник: [jansson.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-397) · [LMX adapter: document.lm2:64404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64404)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_6edc1ef179b468ac).

  <a id="reading-method-capi_6edc1ef179b468ac"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.json\dumps`](../../docs/core_catalog/bindings/document.lm2#L64482)

  **Форма вызова [`json_dumps`](../../docs/core_catalog/bindings/document.lm2#L64482):**

  ```lm2
  document.json\jansson\dumps(input_json input_flags)
  ```

  **Реализация C:** [dump.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-428)

  Источник: [jansson.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-394) · [LMX adapter: document.lm2:64475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64475)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_b9156ccd2ddf1730).

  <a id="reading-method-capi_b9156ccd2ddf1730"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.json\sprintf`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f40f7612785b2f6b)

  спринтф

  **Форма вызова `json_sprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [value.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-871)

  Источник: [jansson.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-340) · [Описание LMX: acoustic_jansson.lmx:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-156) · [jansson.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-342) · [Описание LMX: acoustic_jansson.lmx:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_f40f7612785b2f6b).

  <a id="reading-method-capi_f40f7612785b2f6b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.json\vsprintf`](../../docs/core_catalog/bindings/document.lm2#L64288)

  **Форма вызова [`json_vsprintf`](../../docs/core_catalog/bindings/document.lm2#L64288):**

  ```lm2
  document.json\jansson\vsprintf(input_fmt input_ap)
  ```

  **Реализация C:** [value.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-839)

  Источник: [jansson.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-344) · [LMX adapter: document.lm2:64281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64281)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_7f75ac2d2c3ad6b4).

  <a id="reading-method-capi_7f75ac2d2c3ad6b4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.json\NCJunparse`](../../docs/core_catalog/bindings/document.lm2#L65702)

  Unparser для преобразования object NCjson в текст в buffer

  **Форма вызова [`NCJunparse`](../../docs/core_catalog/bindings/document.lm2#L65702):**

  ```lm2
  document.json\netcdf\NCJunparse(input_json input_flags input_textp)
  ```

  **Реализация C:** [ncjson.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1143)

  Источник: [ncjson.c:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1140) · [ncjson.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-122) · [LMX adapter: document.lm2:65690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65690)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_63f397ee83c8f1ab).

  <a id="reading-method-capi_63f397ee83c8f1ab"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

<a id="purpose-resources"></a>
## Контексты, память и сравнение

Копирование, сравнение и освобождение работают с объектами конкретной библиотеки. Настройки аллокаторов задают происхождение памяти; NCJ, cJSON и Jansson сохраняют собственные правила владения.

### Вспомогательные JSON-значения netCDF

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `json`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `key`, `n` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `object`, `key`, `json`, `value`, `dict`, `clonep`, `valuep`, `outsort` | Значение NCJ, ключ словаря и места для полученного узла/копии/вида. Копирование возвращает независимое представление через clonep. |

- [`document.json\NCJappend`](../../docs/core_catalog/bindings/document.lm2#L65750)

  Добавить значение к object array или dict.

  **Форма вызова [`NCJappend`](../../docs/core_catalog/bindings/document.lm2#L65750):**

  ```lm2
  document.json\netcdf\NCJappend(input_object input_value)
  ```

  **Реализация C:** [ncjson.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1054)

  Источник: [ncjson.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1052) · [ncjson.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-101) · [LMX adapter: document.lm2:65743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65743)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_661e470e6a3e732d).

  <a id="reading-method-capi_661e470e6a3e732d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJappendint`](../../docs/core_catalog/bindings/document.lm2#L65595)

  Добавьте значение int к object array или dict.

  **Форма вызова [`NCJappendint`](../../docs/core_catalog/bindings/document.lm2#L65595):**

  ```lm2
  document.json\netcdf\NCJappendint(input_object input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте значение int в object array/диктанта.

  </details>

  **Реализация C:** [ncjson.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1090)

  Источник: [ncjson.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1088) · [ncjson.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-107) · [LMX adapter: document.lm2:65587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65587)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_da1d17e1f998d296).

  <a id="reading-method-capi_da1d17e1f998d296"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJclone`](../../docs/core_catalog/bindings/document.lm2#L65654)

  Глубокое клонирование object json

  **Форма вызова [`NCJclone`](../../docs/core_catalog/bindings/document.lm2#L65654):**

  ```lm2
  document.json\netcdf\NCJclone(input_json input_clonep)
  ```

  **Реализация C:** [ncjson.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-882)

  Источник: [ncjson.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-125) · [LMX adapter: document.lm2:65645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65645) · [ncjson.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-126) · [LMX adapter: document.lm2:65645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65645)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_cbd23dda9812a0d9).

  <a id="reading-method-capi_cbd23dda9812a0d9"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJcvt`](../../docs/core_catalog/bindings/document.lm2#L65640)

  Преобразовать одну сортировку json в значение другого type; не используйте объединение, чтобы мы знали, когда вернуть sval

  **Форма вызова [`NCJcvt`](../../docs/core_catalog/bindings/document.lm2#L65640):**

  ```lm2
  document.json\netcdf\NCJcvt(input_value input_outsort input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразование значения JSON в эквивалентное значение указанного типа.

  </details>

  **Реализация C:** [ncjson.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-731)

  Источник: [ncjson.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-729) · [ncjson.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-95) · [LMX adapter: document.lm2:65628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65628)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9c5f6c395dde1360).

  <a id="reading-method-capi_9c5f6c395dde1360"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJdictget`](../../docs/core_catalog/bindings/document.lm2#L65623)

  Получить значение ключа dict по имени

  **Форма вызова [`NCJdictget`](../../docs/core_catalog/bindings/document.lm2#L65623):**

  ```lm2
  document.json\netcdf\NCJdictget(input_dict input_key input_valuep)
  ```

  **Реализация C:** [ncjson.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-626)

  Источник: [ncjson.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-89) · [LMX adapter: document.lm2:65613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65613) · [ncjson.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-90) · [LMX adapter: document.lm2:65613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65613)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4c6c927347fc31d1).

  <a id="reading-method-capi_4c6c927347fc31d1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJdictlookup`](../../docs/core_catalog/bindings/document.lm2#L65608)

  Функциональная версия NCJdictget

  **Форма вызова [`NCJdictlookup`](../../docs/core_catalog/bindings/document.lm2#L65608):**

  ```lm2
  document.json\netcdf\NCJdictlookup(input_dict input_key)
  ```

  **Реализация C:** [ncjson.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-649)

  Источник: [ncjson.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-647) · [ncjson.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-92) · [LMX adapter: document.lm2:65600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65600)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fa8736fb2695f30a).

  <a id="reading-method-capi_fa8736fb2695f30a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJdictsort`](../../docs/core_catalog/bindings/document.lm2#L65729)

  Сортировка словаря по ключу

  **Форма вызова [`NCJdictsort`](../../docs/core_catalog/bindings/document.lm2#L65729):**

  ```lm2
  document.json\netcdf\NCJdictsort(input_jdict)
  ```

  **Реализация C:** [ncjson.c:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1318)

  Источник: [ncjson.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-136) · [LMX adapter: document.lm2:65724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65724) · [ncjson.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-137) · [LMX adapter: document.lm2:65724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65724)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_454e151352c9664b).

  <a id="reading-method-capi_454e151352c9664b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJinsert`](../../docs/core_catalog/bindings/document.lm2#L65539)

  Вставьте пару (string)ключ-(NCjson*)значение в object dict. ключ будет скопирован; jvalue не будет

  **Форма вызова [`NCJinsert`](../../docs/core_catalog/bindings/document.lm2#L65539):**

  ```lm2
  document.json\netcdf\NCJinsert(input_object input_key input_jvalue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вставьте пару ключ-значение в object dict. ключ будет strdup, jvalue будет использоваться без копирования.
  Если ключ уже существует, его значение перезаписывается.

  </details>

  **Реализация C:** [ncjson.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-977)

  Источник: [ncjson.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-973) · [ncjson.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-110) · [LMX adapter: document.lm2:65529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65529)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c3fae8addd96309b).

  <a id="reading-method-capi_c3fae8addd96309b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJinsertint`](../../docs/core_catalog/bindings/document.lm2#L65524)

  Вставьте пару ключ-значение в object dict. ключ и значение будут скопированы

  **Форма вызова [`NCJinsertint`](../../docs/core_catalog/bindings/document.lm2#L65524):**

  ```lm2
  document.json\netcdf\NCJinsertint(input_object input_key input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вставьте пару ключ-значение в object dict. ключ будет передан по стрдупу

  </details>

  **Реализация C:** [ncjson.c:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1033)

  Источник: [ncjson.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1031) · [ncjson.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-119) · [LMX adapter: document.lm2:65514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_423059d24ca92e9a).

  <a id="reading-method-capi_423059d24ca92e9a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJnew`](../../docs/core_catalog/bindings/document.lm2#L65478)

  Создайте новый узел JSON заданного типа.

  **Форма вызова [`NCJnew`](../../docs/core_catalog/bindings/document.lm2#L65478):**

  ```lm2
  document.json\netcdf\NCJnew(input_sort input_objectp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function сборки

  </details>

  **Реализация C:** [ncjson.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-569)

  Источник: [ncjson.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-566) · [ncjson.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-80) · [LMX adapter: document.lm2:65470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65470)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_226285a09c93e559).

  <a id="reading-method-capi_226285a09c93e559"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJreclaim`](../../docs/core_catalog/bindings/document.lm2#L65739)

  Восстановить дерево JSON

  **Форма вызова [`NCJreclaim`](../../docs/core_catalog/bindings/document.lm2#L65739):**

  ```lm2
  document.json\netcdf\NCJreclaim(input_json)
  ```

  <a id="worked-capi_09723d711859db97"></a>
  **Пример на LMX · `NCJreclaim`**

  Посчитаем вызовы `NCJreclaim` при обработке очередного элемента.

  ```lm2
  if: hasItem
      document.json\netcdf\NCJreclaim(json)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [ncjson.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-526)

  Источник: [ncjson.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-77) · [LMX adapter: document.lm2:65733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65733) · [ncjson.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-78) · [LMX adapter: document.lm2:65733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65733)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_09723d711859db97).

  <a id="reading-method-capi_09723d711859db97"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.json\NCJtotext`](../../docs/core_catalog/bindings/document.lm2#L65669)

  преобразовать object NCjson* в выходную string

  **Форма вызова [`NCJtotext`](../../docs/core_catalog/bindings/document.lm2#L65669):**

  ```lm2
  document.json\netcdf\NCJtotext(input_json input_flags)
  ```

  **Реализация C:** [ncjson.c:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=ru#line-1287)

  Источник: [ncjson.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-133) · [LMX adapter: document.lm2:65659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65659) · [ncjson.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=ru#line-134) · [LMX adapter: document.lm2:65659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65659)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_efe9d103c1218070).

  <a id="reading-method-capi_efe9d103c1218070"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Сравнение, копирование и JSON Patch

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `value`, `target`, `item` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `from`, `to`, `patches`, `patch`, `a`, `b`, `value1`, `value2` | Исходный/целевой документ, JSON Patch либо два значения для сравнения. Recurse выбирает глубокую копию; case_sensitive задаёт сравнение ключей cJSON. |

- [`document.json\cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/document.lm2#L63325)

  Возвращает 0 в случае успеха.

  **Форма вызова [`cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/document.lm2#L63325):**

  ```lm2
  document.json\cjson\cJSONUtils_ApplyPatches(input_object input_patches)
  ```

  **Реализация C:** [cJSON_Utils.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1038)

  Источник: [cJSON_Utils.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-43) · [LMX adapter: document.lm2:63318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63318) · [cJSON_Utils.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-44) · [LMX adapter: document.lm2:63318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63318)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_6f3e6a0190bcb582).

  <a id="reading-method-capi_6f3e6a0190bcb582"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63331)

  **Форма вызова [`cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63331):**

  ```lm2
  document.json\cjson\cJSONUtils_ApplyPatchesCaseSensitive(input_object input_patches)
  ```

  **Реализация C:** [cJSON_Utils.c:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1067)

  Источник: [cJSON_Utils.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-45) · [LMX adapter: document.lm2:63318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63318)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0d65ca09e311aefb).

  <a id="reading-method-capi_0d65ca09e311aefb"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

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
          @document.json\cjson\cJSON:
              root := document.json\Parse(@taskJson[0])
              patch := document.json\Parse(@changesJson[0])
          standard.assert(root != 0 && patch != 0)
          standard.assert(document.json\cJSONUtils_ApplyPatchesCaseSensitive(root, patch) = 0)
          standard.assert(document.json\GetNumberValue(document.json\GetObjectItemCaseSensitive(root, @priorityKey[0])) = 3)
          standard.assert(document.json\GetArraySize(document.json\GetObjectItemCaseSensitive(root, @tagsKey[0])) = 2)
          encoded :@char document.json\PrintUnformatted(root)
          standard.assert(encoded != 0)
          standard.puts(encoded)
          document.json\free(encoded)
          document.json\Delete(patch)
          document.json\Delete(root)
          return: 0
  ```

  Приоритет становится 3, а массив меток содержит два элемента. Печатаем обновлённый документ и освобождаем как его, так и список изменений.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_patch.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_patch.lm3&lang=ru&ref=main#line-1)

- [`document.json\cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/document.lm2#L63135)

  примечание: это изменяет object в 'from' и 'to', сортируя элементы по их ключу.

  **Форма вызова [`cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/document.lm2#L63135):**

  ```lm2
  document.json\cjson\cJSONUtils_GenerateMergePatch(input_from input_to)
  ```

  **Реализация C:** [cJSON_Utils.c:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1473)

  Источник: [cJSON_Utils.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-73) · [LMX adapter: document.lm2:63128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63128) · [cJSON_Utils.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-74) · [LMX adapter: document.lm2:63128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63128)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_fb19933555533426).

  <a id="reading-method-capi_fb19933555533426"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63141)

  **Форма вызова [`cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63141):**

  ```lm2
  document.json\cjson\cJSONUtils_GenerateMergePatchCaseSensitive(input_from input_to)
  ```

  **Реализация C:** [cJSON_Utils.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1478)

  Источник: [cJSON_Utils.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-75) · [LMX adapter: document.lm2:63128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63128)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_fdea25977f4a30bd).

  <a id="reading-method-capi_fdea25977f4a30bd"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/document.lm2#L63148)

  примечание: это изменяет object в 'from' и 'to', сортируя элементы по их ключу.

  **Форма вызова [`cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/document.lm2#L63148):**

  ```lm2
  document.json\cjson\cJSONUtils_GeneratePatches(input_from input_to)
  ```

  <a id="worked-capi_da0dc2df211ea13d"></a>
  **Пример на LMX · `cJSONUtils_GeneratePatches`**

  Сохраним адрес, возвращённый `cJSONUtils_GeneratePatches`, и проверим его перед обращением к данным.

  ```lm2
  address :@document.json\cjson\cJSON document.json\cjson\cJSONUtils_GeneratePatches(from to)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [cJSON_Utils.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1281)

  Источник: [cJSON_Utils.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-38) · [LMX adapter: document.lm2:63128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63128) · [cJSON_Utils.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-39) · [LMX adapter: document.lm2:63128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63128)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_da0dc2df211ea13d).

  <a id="reading-method-capi_da0dc2df211ea13d"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63154)

  **Форма вызова [`cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63154):**

  ```lm2
  document.json\cjson\cJSONUtils_GeneratePatchesCaseSensitive(input_from input_to)
  ```

  **Реализация C:** [cJSON_Utils.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1296)

  Источник: [cJSON_Utils.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-40) · [LMX adapter: document.lm2:63128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63128)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c1342475a3494547).

  <a id="reading-method-capi_c1342475a3494547"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/document.lm2#L63614)

  цель будет изменена патчем. return value — новый PTR для цели.

  **Форма вызова [`cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/document.lm2#L63614):**

  ```lm2
  document.json\cjson\cJSONUtils_MergePatch(input_target input_patch)
  ```

  **Реализация C:** [cJSON_Utils.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1381)

  Источник: [cJSON_Utils.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-69) · [LMX adapter: document.lm2:63606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63606) · [cJSON_Utils.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-70) · [LMX adapter: document.lm2:63606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63606)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_3027d21dc7dec654).

  <a id="reading-method-capi_3027d21dc7dec654"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63620)

  **Форма вызова [`cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63620):**

  ```lm2
  document.json\cjson\cJSONUtils_MergePatchCaseSensitive(input_target input_patch)
  ```

  **Реализация C:** [cJSON_Utils.c:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1386)

  Источник: [cJSON_Utils.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-71) · [LMX adapter: document.lm2:63606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63606)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_5e58eb7d4eeafcb5).

  <a id="reading-method-capi_5e58eb7d4eeafcb5"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\Compare`](../../docs/core_catalog/bindings/document.lm2#L63471)

  Рекурсивно сравнить два элемента cJSON на предмет равенства. Если a или b имеют значение NULL или недействительны, они будут считаться неравными. case_sensitive определяет, обрабатываются ли ключи object с учетом регистра (1) или без учета регистра (0).

  **Форма вызова [`cJSON_Compare`](../../docs/core_catalog/bindings/document.lm2#L63471):**

  ```lm2
  document.json\cjson\Compare(input_a input_b input_case_sensitive)
  ```

  **Реализация C:** [cJSON.c:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3057)

  Источник: [cJSON.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-259) · [LMX adapter: document.lm2:63461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63461) · [cJSON.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-261) · [LMX adapter: document.lm2:63461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63461)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_8f265bd96daedb57).

  <a id="reading-method-capi_8f265bd96daedb57"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\Duplicate`](../../docs/core_catalog/bindings/document.lm2#L63805)

  Дублирование элемента cJSON

  **Форма вызова [`cJSON_Duplicate`](../../docs/core_catalog/bindings/document.lm2#L63805):**

  ```lm2
  document.json\cjson\Duplicate(input_item input_recurse)
  ```

  **Реализация C:** [cJSON.c:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2769)

  Источник: [cJSON.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-254) · [LMX adapter: document.lm2:63797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63797) · [cJSON.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-255) · [LMX adapter: document.lm2:63797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63797)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_bc19b8166d03b36f).

  <a id="reading-method-capi_bc19b8166d03b36f"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\copy`](../../docs/core_catalog/bindings/document.lm2#L65098)

  копирование

  **Форма вызова [`json_copy`](../../docs/core_catalog/bindings/document.lm2#L65098):**

  ```lm2
  document.json\jansson\copy(input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копирование **

  </details>

  **Реализация C:** [value.c:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1058)

  Источник: [value.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1056) · [jansson.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-351) · [LMX adapter: document.lm2:65092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65092)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_7f90e103d223f411).

  <a id="reading-method-capi_7f90e103d223f411"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\deep_copy`](../../docs/core_catalog/bindings/document.lm2#L64965)

  **Форма вызова [`json_deep_copy`](../../docs/core_catalog/bindings/document.lm2#L64965):**

  ```lm2
  document.json\jansson\deep_copy(input_value)
  ```

  **Реализация C:** [value.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1082)

  Источник: [jansson.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-354) · [LMX adapter: document.lm2:64960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64960)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_8bffdc5ee66d3cd2).

  <a id="reading-method-capi_8bffdc5ee66d3cd2"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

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
          original :@document.json\jansson\json_t document.json\loads(@settingsJson[0], 0, 0)
          standard.assert(original != 0)
          copy :@document.json\jansson\json_t document.json\deep_copy(original)
          standard.assert(copy != 0)
          settings :@document.json\jansson\json_t document.json\object_get(copy, @settingsKey[0])
          standard.assert(settings != 0)
          replacement :@document.json\jansson\json_t document.json\integer(7)
          standard.assert(replacement != 0)
          standard.assert(document.json\object_set_new(settings, @retriesKey[0], replacement) = 0)
          standard.assert(document.json\integer_value(document.json\object_get(document.json\object_get(original, @settingsKey[0]), @retriesKey[0])) = 3)
          standard.assert(document.json\integer_value(document.json\object_get(settings, @retriesKey[0])) = 7)
          document.json\decref(copy)
          document.json\decref(original)
          standard.puts("retries: original 3, copy 7")
          return: 0
  ```

  В исходном документе число попыток остаётся 3, в копии становится 7. Обе версии освобождаются отдельно; integer передаётся объекту через set_new вместе с владением.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_deep_copy.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_deep_copy.lm3&lang=ru&ref=main#line-1)

- [`document.json\equal`](../../docs/core_catalog/bindings/document.lm2#L64956)

  равенство

  **Форма вызова [`json_equal`](../../docs/core_catalog/bindings/document.lm2#L64956):**

  ```lm2
  document.json\jansson\equal(input_value1 input_value2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  равенство **

  </details>

  **Реализация C:** [value.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1022)

  Источник: [value.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1020) · [jansson.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-347) · [LMX adapter: document.lm2:64949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64949)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_c0c2021a34cf995c).

  <a id="reading-method-capi_c0c2021a34cf995c"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

### Память, владение и сведения о версии

| Аргументы | Назначение и использование |
| --- | --- |
| `json`, `object`, `item` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `fmt`, `malloc_fn`, `free_fn`, `error`, `flags`, `realloc_fn`, `pointer`, `hooks` | Согласованные аллокаторы и выделенная память, format-описание pack/unpack либо тройка версии для сравнения. |

- [`document.json\cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/document.lm2#L63344)

  Реализовать спецификацию RFC6901 (https://tools.ietf.org/html/rfc6901) JSON Pointer.

  **Форма вызова [`cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/document.lm2#L63344):**

  ```lm2
  document.json\cjson\cJSONUtils_GetPointer(input_object input_pointer)
  ```

  **Реализация C:** [cJSON_Utils.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-348)

  Источник: [cJSON_Utils.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-33) · [LMX adapter: document.lm2:63336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63336) · [cJSON_Utils.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-34) · [LMX adapter: document.lm2:63336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63336)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_1489abc5688aab5d).

  <a id="reading-method-capi_1489abc5688aab5d"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63350)

  **Форма вызова [`cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63350):**

  ```lm2
  document.json\cjson\cJSONUtils_GetPointerCaseSensitive(input_object input_pointer)
  ```

  **Реализация C:** [cJSON_Utils.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-353)

  Источник: [cJSON_Utils.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-35) · [LMX adapter: document.lm2:63336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63336)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_1081368bfd397ef5).

  <a id="reading-method-capi_1081368bfd397ef5"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\CreateRaw`](../../docs/core_catalog/bindings/document.lm2#L63265)

  необработанный JSON

  **Форма вызова [`cJSON_CreateRaw`](../../docs/core_catalog/bindings/document.lm2#L63265):**

  ```lm2
  document.json\cjson\CreateRaw(input_raw)
  ```

  **Реализация C:** [cJSON.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2566)

  Источник: [cJSON.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-207) · [LMX adapter: document.lm2:63259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63259) · [cJSON.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-208) · [LMX adapter: document.lm2:63259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63259)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_15c90a02fae96779).

  <a id="reading-method-capi_15c90a02fae96779"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\Delete`](../../docs/core_catalog/bindings/document.lm2#L63930)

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

  **Форма вызова [`cJSON_Delete`](../../docs/core_catalog/bindings/document.lm2#L63930):**

  ```lm2
  document.json\cjson\Delete(input_item)
  ```

  **Реализация C:** [cJSON.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-253)

  Источник: [cJSON.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-170) · [LMX adapter: document.lm2:63925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63925) · [cJSON.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-171) · [LMX adapter: document.lm2:63925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63925)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c285911607d0ab37).

  <a id="reading-method-capi_c285911607d0ab37"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\GetErrorPtr`](../../docs/core_catalog/bindings/document.lm2#L63857)

  Для анализа неудачных парсов. Это возвращает pointer на ошибку синтаксического анализа. Вам, вероятно, придется просмотреть несколько символов назад, чтобы понять это. Определяется, когда cJSON_Parse() возвращает 0. 0 , когда cJSON_Parse() завершается успешно.

  **Форма вызова [`cJSON_GetErrorPtr`](../../docs/core_catalog/bindings/document.lm2#L63857):**

  ```lm2
  document.json\cjson\GetErrorPtr()
  ```

  **Реализация C:** [cJSON.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-94)

  Источник: [cJSON.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-181) · [LMX adapter: document.lm2:63850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63850) · [cJSON.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-182) · [LMX adapter: document.lm2:63850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63850)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_34d6625128c4b72a).

  <a id="reading-method-capi_34d6625128c4b72a"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\InitHooks`](../../docs/core_catalog/bindings/document.lm2#L63940)

  Предоставьте function malloc, realloc и free для cJSON.

  **Форма вызова [`cJSON_InitHooks`](../../docs/core_catalog/bindings/document.lm2#L63940):**

  ```lm2
  document.json\cjson\InitHooks(input_hooks)
  ```

  **Реализация C:** [cJSON.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-209)

  Источник: [cJSON.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-149) · [LMX adapter: document.lm2:63935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63935) · [cJSON.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-150) · [LMX adapter: document.lm2:63935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63935)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_df737a5add77b3f8).

  <a id="reading-method-capi_df737a5add77b3f8"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\Minify`](../../docs/core_catalog/bindings/document.lm2#L63952)

  Уменьшите string, удалите из string пустые символы (например, ' ', '\t', '\r', '\n') ). pointer ввода json не может указывать на область адреса, доступную read-only, например строковую константу, но должен указывать на область адреса, доступную для чтения и записи.

  **Форма вызова [`cJSON_Minify`](../../docs/core_catalog/bindings/document.lm2#L63952):**

  ```lm2
  document.json\cjson\Minify(input_json)
  ```

  **Реализация C:** [cJSON.c:2909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2909)

  Источник: [cJSON.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-263) · [LMX adapter: document.lm2:63945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63945) · [cJSON.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-266) · [LMX adapter: document.lm2:63945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63945)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_b9b4174e0abfe58c).

  <a id="reading-method-capi_b9b4174e0abfe58c"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\Version`](../../docs/core_catalog/bindings/document.lm2#L63863)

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

  **Форма вызова [`cJSON_Version`](../../docs/core_catalog/bindings/document.lm2#L63863):**

  ```lm2
  document.json\cjson\Version()
  ```

  <a id="worked-capi_f06f233d0a8ebb48"></a>
  **Пример на LMX · `cJSON_Version`**

  Сохраним адрес, возвращённый `Version`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char document.json\cjson\Version()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [cJSON.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-124)

  Источник: [cJSON.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-146) · [LMX adapter: document.lm2:63850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63850) · [cJSON.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-147) · [LMX adapter: document.lm2:63850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63850)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_f06f233d0a8ebb48).

  <a id="reading-method-capi_f06f233d0a8ebb48"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\free`](../../docs/core_catalog/bindings/document.lm2#L63901)

  **Форма вызова [`cJSON_free`](../../docs/core_catalog/bindings/document.lm2#L63901):**

  ```lm2
  document.json\cjson\free(input_object)
  ```

  **Реализация C:** [cJSON.c:3187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3187)

  Источник: [cJSON.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-300) · [LMX adapter: document.lm2:63897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63897)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_82f823ad5301e890).

  <a id="reading-method-capi_82f823ad5301e890"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\malloc`](../../docs/core_catalog/bindings/document.lm2#L64005)

  object malloc/free, использующие function malloc/free, установленные с помощью cJSON_InitHooks.

  **Форма вызова [`cJSON_malloc`](../../docs/core_catalog/bindings/document.lm2#L64005):**

  ```lm2
  document.json\cjson\malloc(input_size)
  ```

  **Реализация C:** [cJSON.c:3182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3182)

  Источник: [cJSON.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-298) · [LMX adapter: document.lm2:63999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63999) · [cJSON.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-299) · [LMX adapter: document.lm2:63999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63999)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_a969b97d074e0f05).

  <a id="reading-method-capi_a969b97d074e0f05"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\jansson_version_cmp`](../../docs/core_catalog/bindings/document.lm2#L64202)

  **Пример LMX:**

  ```lm2
  document.json\jansson\jansson_version_cmp(2 15 1)
  ```

  Ожидаемый результат — `0`.

  **Форма вызова [`jansson_version_cmp`](../../docs/core_catalog/bindings/document.lm2#L64202):**

  ```lm2
  document.json\jansson\jansson_version_cmp(input_major input_minor input_micro)
  ```

  **Реализация C:** [version.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fversion.c&lang=ru#line-16)

  Источник: [jansson.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-419) · [LMX adapter: document.lm2:64195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64195)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_49f65f3906c14e7d).

  <a id="reading-method-capi_49f65f3906c14e7d"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\jansson_version_str`](../../docs/core_catalog/bindings/document.lm2#L64811)

  проверка версии во время выполнения

  **Форма вызова [`jansson_version_str`](../../docs/core_catalog/bindings/document.lm2#L64811):**

  ```lm2
  document.json\jansson\jansson_version_str()
  ```

  **Реализация C:** [version.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fversion.c&lang=ru#line-14)

  Источник: [jansson.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-416) · [LMX adapter: document.lm2:64805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64805) · [jansson.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-418) · [LMX adapter: document.lm2:64805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64805)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_6219d15ac036be8f).

  <a id="reading-method-capi_6219d15ac036be8f"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\jsmn_init`](../../docs/core_catalog/bindings/document.lm2#L65399)

  Создайте parser JSON для array token.

  **Форма вызова [`jsmn_init`](../../docs/core_catalog/bindings/document.lm2#L65399):**

  ```lm2
  document.json\jsmn\jsmn_init(input_parser)
  ```

  **Реализация в заголовке:** [jsmn.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-456) · [LMX adapter: document.lm2:65394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65394)

  Источник: [jsmn.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-89) · [LMX adapter: document.lm2:65394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65394) · [jsmn.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-92) · [LMX adapter: document.lm2:65394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65394)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_jsmn.ru.md#method-capi_9ce7ca0b18ad1db1).

  <a id="reading-method-capi_9ce7ca0b18ad1db1"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\decref`](../../docs/core_catalog/bindings/document.lm2#L65018)

  **Форма вызова [`json_decref`](../../docs/core_catalog/bindings/document.lm2#L65018):**

  ```lm2
  document.json\jansson\decref(input_json)
  ```

  **Реализация в заголовке:** [jansson.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-131) · [LMX adapter: document.lm2:65014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65014)

  Источник: [jansson.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-131) · [LMX adapter: document.lm2:65014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65014)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_708542bb97f5a051).

  <a id="reading-method-capi_708542bb97f5a051"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\decrefp`](../../docs/core_catalog/bindings/document.lm2#L65107)

  **Форма вызова [`json_decrefp`](../../docs/core_catalog/bindings/document.lm2#L65107):**

  ```lm2
  document.json\jansson\decrefp(input_json)
  ```

  **Реализация в заголовке:** [jansson.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-137) · [LMX adapter: document.lm2:65103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65103)

  Источник: [jansson.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-137) · [LMX adapter: document.lm2:65103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65103)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_3d295399b7bf484e).

  <a id="reading-method-capi_3d295399b7bf484e"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\delete`](../../docs/core_catalog/bindings/document.lm2#L65024)

  не звоните json_delete напрямую

  **Форма вызова [`json_delete`](../../docs/core_catalog/bindings/document.lm2#L65024):**

  ```lm2
  document.json\jansson\delete(input_json)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удаление **

  </details>

  **Реализация C:** [value.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-993)

  Источник: [value.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-991) · [jansson.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-128) · [LMX adapter: document.lm2:65014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65014)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_67f111ced3c6be18).

  <a id="reading-method-capi_67f111ced3c6be18"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\error_code`](../../docs/core_catalog/bindings/document.lm2#L64880)

  **Форма вызова [`json_error_code`](../../docs/core_catalog/bindings/document.lm2#L64880):**

  ```lm2
  document.json\jansson\error_code(input_e)
  ```

  **Реализация в заголовке:** [jansson.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-181) · [LMX adapter: document.lm2:64875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64875)

  Источник: [jansson.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-181) · [LMX adapter: document.lm2:64875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64875)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_3e7862ae784863ec).

  <a id="reading-method-capi_3e7862ae784863ec"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\get_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L64511)

  **Форма вызова [`json_get_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L64511):**

  ```lm2
  document.json\jansson\get_alloc_funcs(input_malloc_fn input_free_fn)
  ```

  **Реализация C:** [memory.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=ru#line-89)

  Источник: [jansson.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-409) · [LMX adapter: document.lm2:64505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64505)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_50943e125e697b05).

  <a id="reading-method-capi_50943e125e697b05"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\get_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L64524)

  **Форма вызова [`json_get_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L64524):**

  ```lm2
  document.json\jansson\get_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
  ```

  **Реализация C:** [memory.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=ru#line-95)

  Источник: [jansson.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-413) · [LMX adapter: document.lm2:64516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64516)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_26df8d67bd5428e0).

  <a id="reading-method-capi_26df8d67bd5428e0"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\incref`](../../docs/core_catalog/bindings/document.lm2#L65010)

  **Форма вызова [`json_incref`](../../docs/core_catalog/bindings/document.lm2#L65010):**

  ```lm2
  document.json\jansson\incref(input_json)
  ```

  **Реализация в заголовке:** [jansson.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-122) · [LMX adapter: document.lm2:65005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65005)

  Источник: [jansson.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-122) · [LMX adapter: document.lm2:65005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65005)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_f7915f7939ceff4e).

  <a id="reading-method-capi_f7915f7939ceff4e"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\pack`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e79c0d07a7e298e0)

  упаковать, распаковать

  **Форма вызова `json_pack`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pack_unpack.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-885)

  Источник: [jansson.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-324) · [Описание LMX: acoustic_jansson.lmx:148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-148) · [jansson.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-326) · [Описание LMX: acoustic_jansson.lmx:148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-148)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e79c0d07a7e298e0).

  <a id="reading-method-capi_e79c0d07a7e298e0"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\pack_ex`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_71617a4fd8e6cc18)

  **Форма вызова `json_pack_ex`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pack_unpack.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-874)

  Источник: [jansson.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-327) · [Описание LMX: acoustic_jansson.lmx:149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-149)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_71617a4fd8e6cc18).

  <a id="reading-method-capi_71617a4fd8e6cc18"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\set_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L64332)

  **Форма вызова [`json_set_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L64332):**

  ```lm2
  document.json\jansson\set_alloc_funcs(input_malloc_fn input_free_fn)
  ```

  **Реализация C:** [memory.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=ru#line-76)

  Источник: [jansson.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-408) · [LMX adapter: document.lm2:64326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64326)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e4c39e7be7f1d60f).

  <a id="reading-method-capi_e4c39e7be7f1d60f"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\set_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L64345)

  **Форма вызова [`json_set_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L64345):**

  ```lm2
  document.json\jansson\set_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
  ```

  **Реализация C:** [memory.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=ru#line-82)

  Источник: [jansson.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-411) · [LMX adapter: document.lm2:64337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64337)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_b8d9340d0ff3b406).

  <a id="reading-method-capi_b8d9340d0ff3b406"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\unpack`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_17c5e2a3a6a0f997)

  **Форма вызова `json_unpack`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pack_unpack.c:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-947)

  Источник: [jansson.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-335) · [Описание LMX: acoustic_jansson.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_17c5e2a3a6a0f997).

  <a id="reading-method-capi_17c5e2a3a6a0f997"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\unpack_ex`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_9a3840dc1fb199cd)

  **Форма вызова `json_unpack_ex`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pack_unpack.c:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-935)

  Источник: [jansson.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-336) · [Описание LMX: acoustic_jansson.lmx:170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-170)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_9a3840dc1fb199cd).

  <a id="reading-method-capi_9a3840dc1fb199cd"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\vpack_ex`](../../docs/core_catalog/bindings/document.lm2#L64500)

  **Форма вызова [`json_vpack_ex`](../../docs/core_catalog/bindings/document.lm2#L64500):**

  ```lm2
  document.json\jansson\vpack_ex(input_error input_flags input_fmt input_ap)
  ```

  **Реализация C:** [pack_unpack.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-839)

  Источник: [jansson.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-329) · [LMX adapter: document.lm2:64487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64487)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_f55b97655a34bc95).

  <a id="reading-method-capi_f55b97655a34bc95"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

- [`document.json\vunpack_ex`](../../docs/core_catalog/bindings/document.lm2#L64748)

  **Форма вызова [`json_vunpack_ex`](../../docs/core_catalog/bindings/document.lm2#L64748):**

  ```lm2
  document.json\jansson\vunpack_ex(input_root input_error input_flags input_fmt input_ap)
  ```

  **Реализация C:** [pack_unpack.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-896)

  Источник: [jansson.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-337) · [LMX adapter: document.lm2:64735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64735)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_2f16ad575d7351f6).

  <a id="reading-method-capi_2f16ad575d7351f6"></a>

  [По теме: Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)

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
            order := document.json\jansson\jansson_version_cmp(major minor patch)
        return: order >= 0
```

При совпадении функция возвращает 0, у более новой версии результат положителен. В обоих случаях метод разрешает продолжить работу.

[`jansson_version_cmp`](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_49f65f3906c14e7d) · [Исходные данные](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2#L49) · [Проверка вызова](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2#L61)

**Практические примеры**

- [Изменить независимую копию JSON](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#scenario-data_jansson_deep_copy)
- [Отвергнуть повторный ключ и декодировать Unicode](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#scenario-data_jansson_strict_decode)
