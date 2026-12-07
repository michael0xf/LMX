# Данные JSON

Данные JSON — библиотеки cJSON, Jansson, jsmn и netCDF.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\json`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Jansson | [Справка](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L59013) | Разбор, построение и сериализация JSON со счётчиком ссылок. |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L60169) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| cJSON | [Справка](../../docs/core_catalog/bindings/systems_cjson.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L57967) | Разбор и построение JSON через дерево узлов cJSON с явным владением. |
| jsmn | [Справка](../../docs/core_catalog/bindings/systems_jsmn.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L60135) | Компактная токенизация JSON без выделения памяти. |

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

- [`document\json\NCJparse`](../../docs/core_catalog/bindings/document.lm2#L60280)

  Разобрать string в NCjson

  **Форма вызова [`NCJparse`](../../docs/core_catalog/bindings/document.lm2#L60280):**

  ```lm2
  document\json\netcdf\NCJparse(input_text input_flags input_jsonp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L71) · [ncjson.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c9bf49a1a6b15e60).

- [`document\json\NCJparsen`](../../docs/core_catalog/bindings/document.lm2#L60443)

  Разобрать посчитанную string в NCjson

  **Форма вызова [`NCJparsen`](../../docs/core_catalog/bindings/document.lm2#L60443):**

  ```lm2
  document\json\netcdf\NCJparsen(input_len input_text input_flags input_jsonp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L74) · [ncjson.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_528ac750b599817b).

- [`document\json\Parse`](../../docs/core_catalog/bindings/document.lm2#L58186)

  Укажите блок JSON, и он вернет object cJSON, который вы можете запросить.

  **Форма вызова [`cJSON_Parse`](../../docs/core_catalog/bindings/document.lm2#L58186):**

  ```lm2
  document\json\cjson\Parse(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:153](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L153) · [cJSON.h:154](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c222152e596a3f84).

- [`document\json\ParseWithLength`](../../docs/core_catalog/bindings/document.lm2#L58474)

  **Форма вызова [`cJSON_ParseWithLength`](../../docs/core_catalog/bindings/document.lm2#L58474):**

  ```lm2
  document\json\cjson\ParseWithLength(input_value input_buffer_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:155](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_38d234b288ea6b0c).

- [`document\json\ParseWithLengthOpts`](../../docs/core_catalog/bindings/document.lm2#L58490)

  **Форма вызова [`cJSON_ParseWithLengthOpts`](../../docs/core_catalog/bindings/document.lm2#L58490):**

  ```lm2
  document\json\cjson\ParseWithLengthOpts(input_value input_buffer_length input_return_parse_end input_require_null_terminated)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:159](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_2f39b2e2b0a8865a).

- [`document\json\ParseWithOpts`](../../docs/core_catalog/bindings/document.lm2#L58462)

  Если передать pointer в return_parse_end и разбор завершится ошибкой, в return_parse_end будет записан pointer на место ошибки, совпадающий с результатом cJSON_GetErrorPtr().

  **Форма вызова [`cJSON_ParseWithOpts`](../../docs/core_catalog/bindings/document.lm2#L58462):**

  ```lm2
  document\json\cjson\ParseWithOpts(input_value input_return_parse_end input_require_null_terminated)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:157](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L157) · [cJSON.h:158](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_dd90774df991f74c).

- [`document\json\jsmn_parse`](../../docs/core_catalog/bindings/document.lm2#L60152)

  Запустите parser JSON. Он анализирует string данных JSON и формирует array token, каждый из которых описывает один object JSON.

  **Форма вызова [`jsmn_parse`](../../docs/core_catalog/bindings/document.lm2#L60152):**

  ```lm2
  document\json\jsmn\jsmn_parse(input_parser input_js input_len input_tokens input_num_tokens)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jsmn.h:94](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L94) · [jsmn.h:99](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_jsmn.ru.md#method-capi_b68087f984a35ebb).

- [`document\json\load_callback`](../../docs/core_catalog/bindings/document.lm2#L59183)

  **Форма вызова [`json_load_callback`](../../docs/core_catalog/bindings/document.lm2#L59183):**

  ```lm2
  document\json\jansson\load_callback(input_callback input_data input_flags input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:376](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_acbecc7c12490e3c).

- [`document\json\load_file`](../../docs/core_catalog/bindings/document.lm2#L59264)

  **Форма вызова [`json_load_file`](../../docs/core_catalog/bindings/document.lm2#L59264):**

  ```lm2
  document\json\jansson\load_file(input_path input_flags input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:374](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L374)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_36896f715ddbdb93).

- [`document\json\loadb`](../../docs/core_catalog/bindings/document.lm2#L59280)

  **Форма вызова [`json_loadb`](../../docs/core_catalog/bindings/document.lm2#L59280):**

  ```lm2
  document\json\jansson\loadb(input_buffer input_buflen input_flags input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:368](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_5bf3eaac1de535e5).

- [`document\json\loadf`](../../docs/core_catalog/bindings/document.lm2#L59430)

  **Форма вызова [`json_loadf`](../../docs/core_catalog/bindings/document.lm2#L59430):**

  ```lm2
  document\json\jansson\loadf(input_input input_flags input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:370](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e3b35f6ca70aec5d).

- [`document\json\loadfd`](../../docs/core_catalog/bindings/document.lm2#L59416)

  **Форма вызова [`json_loadfd`](../../docs/core_catalog/bindings/document.lm2#L59416):**

  ```lm2
  document\json\jansson\loadfd(input_input input_flags input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:372](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_28c0cf96ce9ee470).

- [`document\json\loads`](../../docs/core_catalog/bindings/document.lm2#L59251)

  **Форма вызова [`json_loads`](../../docs/core_catalog/bindings/document.lm2#L59251):**

  ```lm2
  document\json\jansson\loads(input_input input_flags input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:366](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_3e2b03b8970c9712).

<a id="example-capi_b68087f984a35ebb"></a>
### Шаблон вызова: `document\json\jsmn_parse`

Токенизация семибайтового объекта JSON {"a":1}: ожидаются токены объекта, ключа и примитива.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.jsmn_parser: parser
        c.lmx_systems_jsmn_readonly_char_ce5e7b48c5: js
        c.lmx_systems_jsmn_readonly_size_t_eff0fa6a4c: len
        @c.jsmntok_t: tokens
        c.lmx_systems_jsmn_readonly_unsigned_int_9fd80b1acd: num_tokens
        return: int
        run:
            return: document\json\jsmn_parse(parser js len tokens num_tokens)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `parser` | A jsmn_parser freshly initialized by jsmn_init. |
| `js` | A readable buffer containing exactly the seven UTF-8 bytes of {"a":1}. |
| `len` | `7` — Input byte count, excluding any NUL terminator. |
| `tokens` | An admitted writable array of at least three jsmntok_t objects with the selected JSMN_PARENT_LINKS layout. |
| `num_tokens` | `3` — Token capacity. |

Условия этого примера:

- The parser does not allocate or copy text. Keep the original bytes and token array live while consumers interpret token start/end offsets.

Проверка ожидает нативный результат: `3`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Read tokens[0].type from the actual parsed token array. The outer token spans the complete object. | `1` |
| Read tokens[0].start from the actual parsed token array. The outer token spans the complete object. | `0` |
| Read tokens[0].end from the actual parsed token array. The outer token spans the complete object. | `7` |
| Read tokens[1].type from the actual parsed token array. The key token points to a without the quote bytes. | `3` |
| Read tokens[1].start from the actual parsed token array. The key token points to a without the quote bytes. | `2` |
| Read tokens[1].end from the actual parsed token array. The key token points to a without the quote bytes. | `3` |
| Read tokens[2].type from the actual parsed token array. The value token points to the digit 1. | `4` |
| Read tokens[2].start from the actual parsed token array. The value token points to the digit 1. | `5` |
| Read tokens[2].end from the actual parsed token array. The value token points to the digit 1. | `6` |

[Пример LMX](../../docs/core_catalog/bindings/systems_jsmn.help.lm2#L77) · [Проверка LMX](../../docs/core_catalog/bindings/systems_jsmn.help.lm2#L148)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-objects"></a>
## Объекты и поля

Объект связывает строковые ключи со значениями. В cJSON AddItem передаёт контейнеру владение узлом, а AddItemReference добавляет ссылку. В Jansson варианты с _new принимают владение ссылкой, а lookup обычно возвращает заимствованную ссылку.

### Создание и заполнение объекта

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `value`, `item`, `child`, `newitem` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `name`, `key`, `string`, `key_len` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `number`, `boolean`, `raw` | Скалярное значение, исходный текст или массив значений для создания JSON. Sort в NCJ обозначает разновидность JSON-узла. |

- [`document\json\cJSONUtils_SortObject`](../../docs/core_catalog/bindings/document.lm2#L58016)

  Сортирует member object в алфавитном порядке.

  **Форма вызова [`cJSONUtils_SortObject`](../../docs/core_catalog/bindings/document.lm2#L58016):**

  ```lm2
  document\json\cjson\cJSONUtils_SortObject(input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON_Utils.h:80](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L80) · [cJSON_Utils.h:81](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_fefb9b455083d88c).

- [`document\json\AddArrayToObject`](../../docs/core_catalog/bindings/document.lm2#L58257)

  **Форма вызова [`cJSON_AddArrayToObject`](../../docs/core_catalog/bindings/document.lm2#L58257):**

  ```lm2
  document\json\cjson\AddArrayToObject(input_object input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:278](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c928ad112b484a48).

- [`document\json\AddBoolToObject`](../../docs/core_catalog/bindings/document.lm2#L58229)

  **Форма вызова [`cJSON_AddBoolToObject`](../../docs/core_catalog/bindings/document.lm2#L58229):**

  ```lm2
  document\json\cjson\AddBoolToObject(input_object input_name input_boolean)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:273](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_ae503c3f6aa00f53).

- [`document\json\AddFalseToObject`](../../docs/core_catalog/bindings/document.lm2#L58263)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

  **Форма вызова [`cJSON_AddFalseToObject`](../../docs/core_catalog/bindings/document.lm2#L58263):**

  ```lm2
  document\json\cjson\AddFalseToObject(input_object input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:272](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L272) · [test.c:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_619bfe8fef63a269).

- [`document\json\AddItemReferenceToObject`](../../docs/core_catalog/bindings/document.lm2#L58632)

  **Форма вызова [`cJSON_AddItemReferenceToObject`](../../docs/core_catalog/bindings/document.lm2#L58632):**

  ```lm2
  document\json\cjson\AddItemReferenceToObject(input_object input_string input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:236](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_ccb9c7b509eb5562).

- [`document\json\AddItemToObject`](../../docs/core_catalog/bindings/document.lm2#L58639)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

  **Форма вызова [`cJSON_AddItemToObject`](../../docs/core_catalog/bindings/document.lm2#L58639):**

  ```lm2
  document\json\cjson\AddItemToObject(input_object input_string input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:229](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L229) · [test.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_a7bba9352476a968).

- [`document\json\AddItemToObjectCS`](../../docs/core_catalog/bindings/document.lm2#L58649)

  Используйте это, когда string определенно является константой (т. е. литералом или почти таким же) и определенно переживет object cJSON. предупреждение: при использовании этой function всегда проверяйте, чтобы (item->type & cJSON_StringIsConst) было равно нулю перед записью в `item->string`.

  **Форма вызова [`cJSON_AddItemToObjectCS`](../../docs/core_catalog/bindings/document.lm2#L58649):**

  ```lm2
  document\json\cjson\AddItemToObjectCS(input_object input_string input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:230](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L230) · [cJSON.h:233](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_8f0b8b8e2e420729).

- [`document\json\AddNullToObject`](../../docs/core_catalog/bindings/document.lm2#L58271)

  Вспомогательные function для одновременного создания и добавления элементов к object. В случае сбоя они возвращают добавленный элемент или NULL.

  **Форма вызова [`cJSON_AddNullToObject`](../../docs/core_catalog/bindings/document.lm2#L58271):**

  ```lm2
  document\json\cjson\AddNullToObject(input_object input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:268](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L268) · [cJSON.h:270](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0b051d5f7a7d4b73).

- [`document\json\AddNumberToObject`](../../docs/core_catalog/bindings/document.lm2#L58297)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

  **Форма вызова [`cJSON_AddNumberToObject`](../../docs/core_catalog/bindings/document.lm2#L58297):**

  ```lm2
  document\json\cjson\AddNumberToObject(input_object input_name input_number)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:274](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L274) · [test.c:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_baa5a20a052977bd).

- [`document\json\AddObjectToObject`](../../docs/core_catalog/bindings/document.lm2#L58277)

  **Форма вызова [`cJSON_AddObjectToObject`](../../docs/core_catalog/bindings/document.lm2#L58277):**

  ```lm2
  document\json\cjson\AddObjectToObject(input_object input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:277](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_ad1fcafe6f903629).

- [`document\json\AddRawToObject`](../../docs/core_catalog/bindings/document.lm2#L58344)

  **Форма вызова [`cJSON_AddRawToObject`](../../docs/core_catalog/bindings/document.lm2#L58344):**

  ```lm2
  document\json\cjson\AddRawToObject(input_object input_name input_raw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:276](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_2b2aade8d745c3fa).

- [`document\json\AddStringToObject`](../../docs/core_catalog/bindings/document.lm2#L58357)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

  **Форма вызова [`cJSON_AddStringToObject`](../../docs/core_catalog/bindings/document.lm2#L58357):**

  ```lm2
  document\json\cjson\AddStringToObject(input_object input_name input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:275](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L275) · [test.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_123a39cfe586905a).

- [`document\json\AddTrueToObject`](../../docs/core_catalog/bindings/document.lm2#L58283)

  **Форма вызова [`cJSON_AddTrueToObject`](../../docs/core_catalog/bindings/document.lm2#L58283):**

  ```lm2
  document\json\cjson\AddTrueToObject(input_object input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:271](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_96b4a336b95e6828).

- [`document\json\CreateObject`](../../docs/core_catalog/bindings/document.lm2#L58785)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

  **Форма вызова [`cJSON_CreateObject`](../../docs/core_catalog/bindings/document.lm2#L58785):**

  ```lm2
  document\json\cjson\CreateObject()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [cJSON.h:210](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L210) · [test.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_06f026ea9c0a7001).

- [`document\json\CreateObjectReference`](../../docs/core_catalog/bindings/document.lm2#L58047)

  Создайте object/array, который ссылается только на его элементы, чтобы они не были освобождены cJSON_Delete.

  **Форма вызова [`cJSON_CreateObjectReference`](../../docs/core_catalog/bindings/document.lm2#L58047):**

  ```lm2
  document\json\cjson\CreateObjectReference(input_child)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:215](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L215) · [cJSON.h:217](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_4572a5afe012f72c).

- [`document\json\DeleteItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L58600)

  **Форма вызова [`cJSON_DeleteItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L58600):**

  ```lm2
  document\json\cjson\DeleteItemFromObject(input_object input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:244](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_6a81a6b560582431).

- [`document\json\DetachItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L58584)

  **Форма вызова [`cJSON_DetachItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L58584):**

  ```lm2
  document\json\cjson\DetachItemFromObject(input_object input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:242](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_b7e2e074353e57a1).

- [`document\json\IsObject`](../../docs/core_catalog/bindings/document.lm2#L58104)

  **Форма вызова [`cJSON_IsObject`](../../docs/core_catalog/bindings/document.lm2#L58104):**

  ```lm2
  document\json\cjson\IsObject(input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:197](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_a563c3dcd6c9d40b).

- [`document\json\ReplaceItemInObject`](../../docs/core_catalog/bindings/document.lm2#L58662)

  **Форма вызова [`cJSON_ReplaceItemInObject`](../../docs/core_catalog/bindings/document.lm2#L58662):**

  ```lm2
  document\json\cjson\ReplaceItemInObject(input_object input_string input_newitem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:251](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_b287c1ebacdd63b8).

- [`document\json\object`](../../docs/core_catalog/bindings/document.lm2#L59782)

  строительство, разрушение, reference count

  **Форма вызова [`json_object`](../../docs/core_catalog/bindings/document.lm2#L59782):**

  ```lm2
  document\json\jansson\object()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [jansson.h:93](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L93) · [jansson.h:95](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_df3b87cba35b0d34).

- [`document\json\object_set`](../../docs/core_catalog/bindings/document.lm2#L59536)

  **Форма вызова [`json_object_set`](../../docs/core_catalog/bindings/document.lm2#L59536):**

  ```lm2
  document\json\jansson\object_set(input_object input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:248](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_6926838d71aa1297).

- [`document\json\object_set_new`](../../docs/core_catalog/bindings/document.lm2#L59543)

  **Форма вызова [`json_object_set_new`](../../docs/core_catalog/bindings/document.lm2#L59543):**

  ```lm2
  document\json\jansson\object_set_new(input_object input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:193](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a1600c98a4ec8a45).

- [`document\json\object_set_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59550)

  **Форма вызова [`json_object_set_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59550):**

  ```lm2
  document\json\jansson\object_set_new_nocheck(input_object input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:195](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_9fa00a26348d6396).

- [`document\json\object_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59557)

  **Форма вызова [`json_object_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59557):**

  ```lm2
  document\json\jansson\object_set_nocheck(input_object input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:257](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_db2cdf4417e59ae4).

- [`document\json\object_setn`](../../docs/core_catalog/bindings/document.lm2#L59607)

  **Форма вызова [`json_object_setn`](../../docs/core_catalog/bindings/document.lm2#L59607):**

  ```lm2
  document\json\jansson\object_setn(input_object input_key input_key_len input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:252](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_604d5b2e90993f06).

- [`document\json\object_setn_new`](../../docs/core_catalog/bindings/document.lm2#L59615)

  **Форма вызова [`json_object_setn_new`](../../docs/core_catalog/bindings/document.lm2#L59615):**

  ```lm2
  document\json\jansson\object_setn_new(input_object input_key input_key_len input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:194](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_0832371603b01bc9).

- [`document\json\object_setn_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59623)

  **Форма вызова [`json_object_setn_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59623):**

  ```lm2
  document\json\jansson\object_setn_new_nocheck(input_object input_key input_key_len input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:196](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_7a445da625e4a061).

- [`document\json\object_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59631)

  **Форма вызова [`json_object_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59631):**

  ```lm2
  document\json\jansson\object_setn_nocheck(input_object input_key input_key_len input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:262](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_ed03800cc7758b22).

- [`document\json\object_update`](../../docs/core_catalog/bindings/document.lm2#L59888)

  **Форма вызова [`json_object_update`](../../docs/core_catalog/bindings/document.lm2#L59888):**

  ```lm2
  document\json\jansson\object_update(input_object input_other)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:201](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_8cf319e82df3b81f).

- [`document\json\object_update_existing`](../../docs/core_catalog/bindings/document.lm2#L59894)

  **Форма вызова [`json_object_update_existing`](../../docs/core_catalog/bindings/document.lm2#L59894):**

  ```lm2
  document\json\jansson\object_update_existing(input_object input_other)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:202](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_96450ad155847e8d).

- [`document\json\object_update_existing_new`](../../docs/core_catalog/bindings/document.lm2#L59900)

  **Форма вызова [`json_object_update_existing_new`](../../docs/core_catalog/bindings/document.lm2#L59900):**

  ```lm2
  document\json\jansson\object_update_existing_new(input_object input_other)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:277](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_d53ae2f80899f516).

- [`document\json\object_update_missing`](../../docs/core_catalog/bindings/document.lm2#L59906)

  **Форма вызова [`json_object_update_missing`](../../docs/core_catalog/bindings/document.lm2#L59906):**

  ```lm2
  document\json\jansson\object_update_missing(input_object input_other)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:203](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_12b42e93aae5309c).

- [`document\json\object_update_missing_new`](../../docs/core_catalog/bindings/document.lm2#L59912)

  **Форма вызова [`json_object_update_missing_new`](../../docs/core_catalog/bindings/document.lm2#L59912):**

  ```lm2
  document\json\jansson\object_update_missing_new(input_object input_other)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:283](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_f9b786af0ae451a1).

- [`document\json\object_update_new`](../../docs/core_catalog/bindings/document.lm2#L59918)

  **Форма вызова [`json_object_update_new`](../../docs/core_catalog/bindings/document.lm2#L59918):**

  ```lm2
  document\json\jansson\object_update_new(input_object input_other)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:271](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_246acb6a7ed3e814).

- [`document\json\object_update_recursive`](../../docs/core_catalog/bindings/document.lm2#L59924)

  **Форма вызова [`json_object_update_recursive`](../../docs/core_catalog/bindings/document.lm2#L59924):**

  ```lm2
  document\json\jansson\object_update_recursive(input_object input_other)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:204](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_8668468f258e04fe).

### Поиск и обход полей

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `iter`, `key`, `string`, `key_len` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |

- [`document\json\GetObjectItem`](../../docs/core_catalog/bindings/document.lm2#L58440)

  Получите предмет "string" с object. Нечувствителен к регистру.

  **Форма вызова [`cJSON_GetObjectItem`](../../docs/core_catalog/bindings/document.lm2#L58440):**

  ```lm2
  document\json\cjson\GetObjectItem(input_object input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:177](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L177) · [cJSON.h:178](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_4fc6f4796a64735d).

- [`document\json\GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58446)

  **Форма вызова [`cJSON_GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58446):**

  ```lm2
  document\json\cjson\GetObjectItemCaseSensitive(input_object input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:179](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_d0b754680b26cd14).

- [`document\json\HasObjectItem`](../../docs/core_catalog/bindings/document.lm2#L58382)

  **Форма вызова [`cJSON_HasObjectItem`](../../docs/core_catalog/bindings/document.lm2#L58382):**

  ```lm2
  document\json\cjson\HasObjectItem(input_object input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:180](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0c8915191b68c279).

- [`document\json\object_get`](../../docs/core_catalog/bindings/document.lm2#L59308)

  **Форма вызова [`json_object_get`](../../docs/core_catalog/bindings/document.lm2#L59308):**

  ```lm2
  document\json\jansson\object_get(input_object input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:189](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_afffdcd3a11c9e43).

- [`document\json\object_getn`](../../docs/core_catalog/bindings/document.lm2#L59335)

  **Форма вызова [`json_object_getn`](../../docs/core_catalog/bindings/document.lm2#L59335):**

  ```lm2
  document\json\jansson\object_getn(input_object input_key input_key_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:191](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_1642e37251124437).

- [`document\json\object_iter`](../../docs/core_catalog/bindings/document.lm2#L59942)

  **Форма вызова [`json_object_iter`](../../docs/core_catalog/bindings/document.lm2#L59942):**

  ```lm2
  document\json\jansson\object_iter(input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:205](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e72b38bd02231c31).

- [`document\json\object_iter_at`](../../docs/core_catalog/bindings/document.lm2#L59505)

  **Форма вызова [`json_object_iter_at`](../../docs/core_catalog/bindings/document.lm2#L59505):**

  ```lm2
  document\json\jansson\object_iter_at(input_object input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:206](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a9f9ed56186d5497).

- [`document\json\object_iter_key`](../../docs/core_catalog/bindings/document.lm2#L59798)

  **Форма вызова [`json_object_iter_key`](../../docs/core_catalog/bindings/document.lm2#L59798):**

  ```lm2
  document\json\jansson\object_iter_key(input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:209](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_16bd40e6dde5530b).

- [`document\json\object_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L59816)

  **Форма вызова [`json_object_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L59816):**

  ```lm2
  document\json\jansson\object_iter_key_len(input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:210](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_194636187f291866).

- [`document\json\object_iter_next`](../../docs/core_catalog/bindings/document.lm2#L59655)

  **Форма вызова [`json_object_iter_next`](../../docs/core_catalog/bindings/document.lm2#L59655):**

  ```lm2
  document\json\jansson\object_iter_next(input_object input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:208](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_b18e5190b4f150a7).

- [`document\json\object_iter_set`](../../docs/core_catalog/bindings/document.lm2#L59669)

  **Форма вызова [`json_object_iter_set`](../../docs/core_catalog/bindings/document.lm2#L59669):**

  ```lm2
  document\json\jansson\object_iter_set(input_object input_iter input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:267](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_bc4ba060d23de549).

- [`document\json\object_iter_set_new`](../../docs/core_catalog/bindings/document.lm2#L59676)

  **Форма вызова [`json_object_iter_set_new`](../../docs/core_catalog/bindings/document.lm2#L59676):**

  ```lm2
  document\json\jansson\object_iter_set_new(input_object input_iter input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:212](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_1ad545e32d6ba13e).

- [`document\json\object_iter_value`](../../docs/core_catalog/bindings/document.lm2#L59807)

  **Форма вызова [`json_object_iter_value`](../../docs/core_catalog/bindings/document.lm2#L59807):**

  ```lm2
  document\json\jansson\object_iter_value(input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:211](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a0e6b0b13694788d).

- [`document\json\object_key_to_iter`](../../docs/core_catalog/bindings/document.lm2#L59032)

  **Форма вызова [`json_object_key_to_iter`](../../docs/core_catalog/bindings/document.lm2#L59032):**

  ```lm2
  document\json\jansson\object_key_to_iter(input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:207](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_df16e3d0369d958f).

- [`document\json\object_size`](../../docs/core_catalog/bindings/document.lm2#L59094)

  **Форма вызова [`json_object_size`](../../docs/core_catalog/bindings/document.lm2#L59094):**

  ```lm2
  document\json\jansson\object_size(input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:188](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_7a1ab211076e92c9).

### Изменение, извлечение и удаление

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `newitem`, `target` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `string`, `key`, `key_len` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |

- [`document\json\cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/document.lm2#L58150)

  Учитывая корневой object и целевой object, создайте pointer от одного к другому.

  **Форма вызова [`cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/document.lm2#L58150):**

  ```lm2
  document\json\cjson\cJSONUtils_FindPointerFromObjectTo(input_object input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON_Utils.h:77](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L77) · [cJSON_Utils.h:78](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_49935e5612b8f5ae).

- [`document\json\cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58021)

  **Форма вызова [`cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58021):**

  ```lm2
  document\json\cjson\cJSONUtils_SortObjectCaseSensitive(input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON_Utils.h:82](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_9981830564d954f0).

- [`document\json\DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58606)

  **Форма вызова [`cJSON_DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58606):**

  ```lm2
  document\json\cjson\DeleteItemFromObjectCaseSensitive(input_object input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:245](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0f9e66223f1bfa29).

- [`document\json\DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58590)

  **Форма вызова [`cJSON_DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58590):**

  ```lm2
  document\json\cjson\DetachItemFromObjectCaseSensitive(input_object input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:243](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_a7e695f9f8d08be0).

- [`document\json\ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58669)

  **Форма вызова [`cJSON_ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58669):**

  ```lm2
  document\json\cjson\ReplaceItemInObjectCaseSensitive(input_object input_string input_newitem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:252](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_91544beecd21763f).

- [`document\json\object_clear`](../../docs/core_catalog/bindings/document.lm2#L59933)

  **Форма вызова [`json_object_clear`](../../docs/core_catalog/bindings/document.lm2#L59933):**

  ```lm2
  document\json\jansson\object_clear(input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:200](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_200ba5602528a847).

- [`document\json\object_del`](../../docs/core_catalog/bindings/document.lm2#L59494)

  **Форма вызова [`json_object_del`](../../docs/core_catalog/bindings/document.lm2#L59494):**

  ```lm2
  document\json\jansson\object_del(input_object input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:198](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_4da1123788a4be94).

- [`document\json\object_deln`](../../docs/core_catalog/bindings/document.lm2#L59571)

  **Форма вызова [`json_object_deln`](../../docs/core_catalog/bindings/document.lm2#L59571):**

  ```lm2
  document\json\jansson\object_deln(input_object input_key input_key_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:199](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_d9b3ba101d370768).

- [`document\json\object_seed`](../../docs/core_catalog/bindings/document.lm2#L59971)

  геттеры, сеттеры, манипуляция

  **Форма вызова [`json_object_seed`](../../docs/core_catalog/bindings/document.lm2#L59971):**

  ```lm2
  document\json\jansson\object_seed(input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hashtable_seed.c:266](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/hashtable_seed.c#L266) · [jansson.h:185](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_907532dff4e6022c).

<a id="purpose-arrays"></a>
## Массивы и элементы

Массив хранит упорядоченные значения. Индекс выбирает элемент, размер считает элементы; добавление, замена, извлечение и удаление различаются тем, что происходит с владением узлом.

| Аргументы | Назначение и использование |
| --- | --- |
| `array`, `value`, `item`, `parent`, `newitem`, `child`, `replacement` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `index`, `which`, `count`, `ind` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `numbers`, `strings` | Скалярное значение, исходный текст или массив значений для создания JSON. Sort в NCJ обозначает разновидность JSON-узла. |

- [`document\json\cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/document.lm2#L58245)

  Утилита для создания записей array патчей.

  **Форма вызова [`cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/document.lm2#L58245):**

  ```lm2
  document\json\cjson\cJSONUtils_AddPatchToArray(input_array input_operation input_path input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON_Utils.h:41](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L41) · [cJSON_Utils.h:42](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_a07c7d30624aa936).

- [`document\json\AddItemReferenceToArray`](../../docs/core_catalog/bindings/document.lm2#L58813)

  Добавить ссылку на элемент в указанный array/object. Используйте это, если вы хотите добавить существующий cJSON к новому cJSON, но не хотите повредить существующий cJSON.

  **Форма вызова [`cJSON_AddItemReferenceToArray`](../../docs/core_catalog/bindings/document.lm2#L58813):**

  ```lm2
  document\json\cjson\AddItemReferenceToArray(input_array input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:234](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L234) · [cJSON.h:235](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_b4e1b120b313bb47).

- [`document\json\AddItemToArray`](../../docs/core_catalog/bindings/document.lm2#L58820)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

  **Форма вызова [`cJSON_AddItemToArray`](../../docs/core_catalog/bindings/document.lm2#L58820):**

  ```lm2
  document\json\cjson\AddItemToArray(input_array input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:227](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L227) · [cJSON.h:228](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_ef79228db58cf768).

- [`document\json\CreateArray`](../../docs/core_catalog/bindings/document.lm2#L58769)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

  **Форма вызова [`cJSON_CreateArray`](../../docs/core_catalog/bindings/document.lm2#L58769):**

  ```lm2
  document\json\cjson\CreateArray()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [cJSON.h:209](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L209) · [test.c:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_ddc3525e2fb4c934).

- [`document\json\CreateArrayReference`](../../docs/core_catalog/bindings/document.lm2#L58041)

  **Форма вызова [`cJSON_CreateArrayReference`](../../docs/core_catalog/bindings/document.lm2#L58041):**

  ```lm2
  document\json\cjson\CreateArrayReference(input_child)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:218](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_12d7a6c318ff6b47).

- [`document\json\CreateDoubleArray`](../../docs/core_catalog/bindings/document.lm2#L58514)

  **Форма вызова [`cJSON_CreateDoubleArray`](../../docs/core_catalog/bindings/document.lm2#L58514):**

  ```lm2
  document\json\cjson\CreateDoubleArray(input_numbers input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:224](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_6de62591e40aaef6).

- [`document\json\CreateFloatArray`](../../docs/core_catalog/bindings/document.lm2#L58526)

  **Форма вызова [`cJSON_CreateFloatArray`](../../docs/core_catalog/bindings/document.lm2#L58526):**

  ```lm2
  document\json\cjson\CreateFloatArray(input_numbers input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:223](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_73a73a8a11767810).

- [`document\json\CreateIntArray`](../../docs/core_catalog/bindings/document.lm2#L58540)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

  **Форма вызова [`cJSON_CreateIntArray`](../../docs/core_catalog/bindings/document.lm2#L58540):**

  ```lm2
  document\json\cjson\CreateIntArray(input_numbers input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:220](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L220) · [cJSON.h:222](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_d868d9881e6c8bea).

- [`document\json\CreateStringArray`](../../docs/core_catalog/bindings/document.lm2#L58502)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

  **Форма вызова [`cJSON_CreateStringArray`](../../docs/core_catalog/bindings/document.lm2#L58502):**

  ```lm2
  document\json\cjson\CreateStringArray(input_strings input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:225](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L225) · [test.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_6a4825ad69241e2d).

- [`document\json\DeleteItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L58704)

  **Форма вызова [`cJSON_DeleteItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L58704):**

  ```lm2
  document\json\cjson\DeleteItemFromArray(input_array input_which)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:241](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_5516e9f341108c34).

- [`document\json\DetachItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L58694)

  **Форма вызова [`cJSON_DetachItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L58694):**

  ```lm2
  document\json\cjson\DetachItemFromArray(input_array input_which)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:240](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_96fd59068a047c58).

- [`document\json\DetachItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L58553)

  Удалить/отсоединить элементы из array/object.

  **Форма вызова [`cJSON_DetachItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L58553):**

  ```lm2
  document\json\cjson\DetachItemViaPointer(input_parent input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:238](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L238) · [cJSON.h:239](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c0efa9342246610d).

- [`document\json\GetArrayItem`](../../docs/core_catalog/bindings/document.lm2#L58395)

  Получите номер элемента "index" из array "array". Возвращает NULL в случае неудачи.

  **Форма вызова [`cJSON_GetArrayItem`](../../docs/core_catalog/bindings/document.lm2#L58395):**

  ```lm2
  document\json\cjson\GetArrayItem(input_array input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:175](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L175) · [cJSON.h:176](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_7ab11c51415909db).

- [`document\json\GetArraySize`](../../docs/core_catalog/bindings/document.lm2#L58032)

  Возвращает количество элементов в array (или object).

  **Форма вызова [`cJSON_GetArraySize`](../../docs/core_catalog/bindings/document.lm2#L58032):**

  ```lm2
  document\json\cjson\GetArraySize(input_array)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:173](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L173) · [cJSON.h:174](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_7996a557560719f4).

- [`document\json\InsertItemInArray`](../../docs/core_catalog/bindings/document.lm2#L58719)

  Обновить элементы array.

  **Форма вызова [`cJSON_InsertItemInArray`](../../docs/core_catalog/bindings/document.lm2#L58719):**

  ```lm2
  document\json\cjson\InsertItemInArray(input_array input_which input_newitem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:247](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L247) · [cJSON.h:248](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0f91941d3da3dfc9).

- [`document\json\IsArray`](../../docs/core_catalog/bindings/document.lm2#L58073)

  **Форма вызова [`cJSON_IsArray`](../../docs/core_catalog/bindings/document.lm2#L58073):**

  ```lm2
  document\json\cjson\IsArray(input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:196](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_40f72071b318024b).

- [`document\json\ReplaceItemInArray`](../../docs/core_catalog/bindings/document.lm2#L58726)

  **Форма вызова [`cJSON_ReplaceItemInArray`](../../docs/core_catalog/bindings/document.lm2#L58726):**

  ```lm2
  document\json\cjson\ReplaceItemInArray(input_array input_which input_newitem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:250](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_e8fcbd1498ab55f2).

- [`document\json\ReplaceItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L58330)

  **Форма вызова [`cJSON_ReplaceItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L58330):**

  ```lm2
  document\json\cjson\ReplaceItemViaPointer(input_parent input_item input_replacement)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:249](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_e6ef052750e8a8e5).

- [`document\json\array`](../../docs/core_catalog/bindings/document.lm2#L59766)

  array **

  **Форма вызова [`json_array`](../../docs/core_catalog/bindings/document.lm2#L59766):**

  ```lm2
  document\json\jansson\array()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [value.c:431](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L431) · [jansson.h:96](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_93fa6a62ecd0e15c).

- [`document\json\array_append`](../../docs/core_catalog/bindings/document.lm2#L59848)

  **Форма вызова [`json_array_append`](../../docs/core_catalog/bindings/document.lm2#L59848):**

  ```lm2
  document\json\jansson\array_append(input_array input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:303](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_869cd83e6124370b).

- [`document\json\array_append_new`](../../docs/core_catalog/bindings/document.lm2#L59854)

  **Форма вызова [`json_array_append_new`](../../docs/core_catalog/bindings/document.lm2#L59854):**

  ```lm2
  document\json\jansson\array_append_new(input_array input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:293](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_dcde2798940ca59e).

- [`document\json\array_clear`](../../docs/core_catalog/bindings/document.lm2#L59837)

  **Форма вызова [`json_array_clear`](../../docs/core_catalog/bindings/document.lm2#L59837):**

  ```lm2
  document\json\jansson\array_clear(input_array)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:296](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_aaee72289201d4b0).

- [`document\json\array_extend`](../../docs/core_catalog/bindings/document.lm2#L59828)

  **Форма вызова [`json_array_extend`](../../docs/core_catalog/bindings/document.lm2#L59828):**

  ```lm2
  document\json\jansson\array_extend(input_array input_other)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:297](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L297)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_3929a38ea37369b5).

- [`document\json\array_get`](../../docs/core_catalog/bindings/document.lm2#L59391)

  **Форма вызова [`json_array_get`](../../docs/core_catalog/bindings/document.lm2#L59391):**

  ```lm2
  document\json\jansson\array_get(input_array input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:290](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_0fdd7fd9f7c002e2).

- [`document\json\array_insert`](../../docs/core_catalog/bindings/document.lm2#L59720)

  **Форма вызова [`json_array_insert`](../../docs/core_catalog/bindings/document.lm2#L59720):**

  ```lm2
  document\json\jansson\array_insert(input_array input_ind input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:307](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e746b9dd76031947).

- [`document\json\array_insert_new`](../../docs/core_catalog/bindings/document.lm2#L59740)

  **Форма вызова [`json_array_insert_new`](../../docs/core_catalog/bindings/document.lm2#L59740):**

  ```lm2
  document\json\jansson\array_insert_new(input_array input_index input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:294](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_91fadc09aa8bb619).

- [`document\json\array_remove`](../../docs/core_catalog/bindings/document.lm2#L59706)

  **Форма вызова [`json_array_remove`](../../docs/core_catalog/bindings/document.lm2#L59706):**

  ```lm2
  document\json\jansson\array_remove(input_array input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:295](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_d40ab37dd578ba11).

- [`document\json\array_set`](../../docs/core_catalog/bindings/document.lm2#L59727)

  **Форма вызова [`json_array_set`](../../docs/core_catalog/bindings/document.lm2#L59727):**

  ```lm2
  document\json\jansson\array_set(input_array input_ind input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:299](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_eb6cf46792a72f6e).

- [`document\json\array_set_new`](../../docs/core_catalog/bindings/document.lm2#L59747)

  **Форма вызова [`json_array_set_new`](../../docs/core_catalog/bindings/document.lm2#L59747):**

  ```lm2
  document\json\jansson\array_set_new(input_array input_index input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:292](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_013046d98d4bfcf6).

- [`document\json\array_size`](../../docs/core_catalog/bindings/document.lm2#L59066)

  **Форма вызова [`json_array_size`](../../docs/core_catalog/bindings/document.lm2#L59066):**

  ```lm2
  document\json\jansson\array_size(input_array)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:289](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_304891d655ed20f0).

<a id="example-capi_7996a557560719f4"></a>
### Шаблон вызова: `document\json\GetArraySize`

Разбор [1,2,3] и подсчёт трёх дочерних элементов.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_systems_cjson_readonly_cJSON_8d0cc1e28d: array
        return: int
        run:
            return: document\json\GetArraySize(array)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `array` | A nonnull cJSON array returned by a successful parse of the complete JSON text [1,2,3]. |

Условия этого примера:

- The fixture checks parsing and the array kind before calling the accessor.
- The root owns its array children. Delete the root once with cJSON_Delete after the accessor returns; do not independently delete owned children.

Проверка ожидает нативный результат: `3`.

[Пример LMX](../../docs/core_catalog/bindings/systems_cjson.help.lm2#L51) · [Проверка LMX](../../docs/core_catalog/bindings/systems_cjson.help.lm2#L64)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-values"></a>
## Значения и типы

JSON различает числа, строки, логические значения и null. Для чтения сначала проверяют тип; строковая длина относится к данным строки, а не к её записи с кавычками.

| Аргументы | Назначение и использование |
| --- | --- |
| `value`, `item`, `object`, `json` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `string`, `key` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `len`, `sort`, `integer`, `real`, `number`, `boolean`, `valuestring` | Скалярное значение, исходный текст или массив значений для создания JSON. Sort в NCJ обозначает разновидность JSON-узла. |

- [`document\json\NCJaddstring`](../../docs/core_catalog/bindings/document.lm2#L60412)

  Добавьте atomic значение к object array или dict.

  **Форма вызова [`NCJaddstring`](../../docs/core_catalog/bindings/document.lm2#L60412):**

  ```lm2
  document\json\netcdf\NCJaddstring(input_json input_sort input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L98) · [ncjson.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e35390824b54e6ef).

- [`document\json\NCJappendstring`](../../docs/core_catalog/bindings/document.lm2#L60426)

  Добавьте строковое значение в object array или dict.

  **Форма вызова [`NCJappendstring`](../../docs/core_catalog/bindings/document.lm2#L60426):**

  ```lm2
  document\json\netcdf\NCJappendstring(input_object input_sort input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.c:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1069) · [ncjson.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7068552461a41a37).

- [`document\json\NCJinsertstring`](../../docs/core_catalog/bindings/document.lm2#L60368)

  Вставьте пару ключ-значение в object dict. ключ и значение будут скопированы

  **Форма вызова [`NCJinsertstring`](../../docs/core_catalog/bindings/document.lm2#L60368):**

  ```lm2
  document\json\netcdf\NCJinsertstring(input_object input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.c:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1014) · [ncjson.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9e6b722a66fac293).

- [`document\json\NCJnewstring`](../../docs/core_catalog/bindings/document.lm2#L60295)

  Создать новый object json с заданным строковым содержимым.

  **Форма вызова [`NCJnewstring`](../../docs/core_catalog/bindings/document.lm2#L60295):**

  ```lm2
  document\json\netcdf\NCJnewstring(input_sort input_value input_jsonp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L83) · [ncjson.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4839f8bbb92435c6).

- [`document\json\NCJnewstringn`](../../docs/core_catalog/bindings/document.lm2#L60325)

  Создайте новый object json с заданным содержимым подсчитанной string.

  **Форма вызова [`NCJnewstringn`](../../docs/core_catalog/bindings/document.lm2#L60325):**

  ```lm2
  document\json\netcdf\NCJnewstringn(input_sort input_len input_value input_jsonp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L86) · [ncjson.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7f3f63a2957bff6d).

- [`document\json\CreateBool`](../../docs/core_catalog/bindings/document.lm2#L57975)

  **Форма вызова [`cJSON_CreateBool`](../../docs/core_catalog/bindings/document.lm2#L57975):**

  ```lm2
  document\json\cjson\CreateBool(input_boolean)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:204](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0ec1f23e77ce61c8).

- [`document\json\CreateFalse`](../../docs/core_catalog/bindings/document.lm2#L58774)

  **Форма вызова [`cJSON_CreateFalse`](../../docs/core_catalog/bindings/document.lm2#L58774):**

  ```lm2
  document\json\cjson\CreateFalse()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [cJSON.h:203](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_8d882cbd2e36b344).

- [`document\json\CreateNull`](../../docs/core_catalog/bindings/document.lm2#L58780)

  Эти вызовы создают элемент cJSON соответствующего type.

  **Форма вызова [`cJSON_CreateNull`](../../docs/core_catalog/bindings/document.lm2#L58780):**

  ```lm2
  document\json\cjson\CreateNull()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [cJSON.h:200](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L200) · [cJSON.h:201](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_55eb6cb3082f6b16).

- [`document\json\CreateNumber`](../../docs/core_catalog/bindings/document.lm2#L58196)

  **Форма вызова [`cJSON_CreateNumber`](../../docs/core_catalog/bindings/document.lm2#L58196):**

  ```lm2
  document\json\cjson\CreateNumber(input_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:205](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_72fec9bea70cfa89).

- [`document\json\CreateString`](../../docs/core_catalog/bindings/document.lm2#L58170)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

  **Форма вызова [`cJSON_CreateString`](../../docs/core_catalog/bindings/document.lm2#L58170):**

  ```lm2
  document\json\cjson\CreateString(input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:206](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L206) · [test.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0896bc4d15671f96).

- [`document\json\CreateStringReference`](../../docs/core_catalog/bindings/document.lm2#L58176)

  Создайте string, в которой string значений ссылается на string, чтобы она не была освобождена cJSON_Delete.

  **Форма вызова [`cJSON_CreateStringReference`](../../docs/core_catalog/bindings/document.lm2#L58176):**

  ```lm2
  document\json\cjson\CreateStringReference(input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:212](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L212) · [cJSON.h:214](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_572f2d4478e81705).

- [`document\json\CreateTrue`](../../docs/core_catalog/bindings/document.lm2#L58790)

  **Форма вызова [`cJSON_CreateTrue`](../../docs/core_catalog/bindings/document.lm2#L58790):**

  ```lm2
  document\json\cjson\CreateTrue()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [cJSON.h:202](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c22f956b8c477581).

- [`document\json\GetNumberValue`](../../docs/core_catalog/bindings/document.lm2#L58128)

  **Форма вызова [`cJSON_GetNumberValue`](../../docs/core_catalog/bindings/document.lm2#L58128):**

  ```lm2
  document\json\cjson\GetNumberValue(input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:186](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_298964f847a81abd).

- [`document\json\GetStringValue`](../../docs/core_catalog/bindings/document.lm2#L58138)

  Проверьте type элемента и верните его значение

  **Форма вызова [`cJSON_GetStringValue`](../../docs/core_catalog/bindings/document.lm2#L58138):**

  ```lm2
  document\json\cjson\GetStringValue(input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:184](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L184) · [cJSON.h:185](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_262fa54ff6113e0d).

- [`document\json\IsBool`](../../docs/core_catalog/bindings/document.lm2#L58078)

  **Форма вызова [`cJSON_IsBool`](../../docs/core_catalog/bindings/document.lm2#L58078):**

  ```lm2
  document\json\cjson\IsBool(input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:192](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_6a0ddea37a20d74e).

- [`document\json\IsFalse`](../../docs/core_catalog/bindings/document.lm2#L58083)

  **Форма вызова [`cJSON_IsFalse`](../../docs/core_catalog/bindings/document.lm2#L58083):**

  ```lm2
  document\json\cjson\IsFalse(input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:190](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c571cb2e33aa3ded).

- [`document\json\IsInvalid`](../../docs/core_catalog/bindings/document.lm2#L58089)

  Эти function проверяют type элемента.

  **Форма вызова [`cJSON_IsInvalid`](../../docs/core_catalog/bindings/document.lm2#L58089):**

  ```lm2
  document\json\cjson\IsInvalid(input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:188](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L188) · [cJSON.h:189](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_f6edb7b8f71c3b58).

- [`document\json\IsNull`](../../docs/core_catalog/bindings/document.lm2#L58094)

  **Форма вызова [`cJSON_IsNull`](../../docs/core_catalog/bindings/document.lm2#L58094):**

  ```lm2
  document\json\cjson\IsNull(input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:193](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_947bbfc53ed53b1c).

- [`document\json\IsNumber`](../../docs/core_catalog/bindings/document.lm2#L58099)

  **Форма вызова [`cJSON_IsNumber`](../../docs/core_catalog/bindings/document.lm2#L58099):**

  ```lm2
  document\json\cjson\IsNumber(input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:194](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_b9de74b4c3d2ce70).

- [`document\json\IsRaw`](../../docs/core_catalog/bindings/document.lm2#L58109)

  **Форма вызова [`cJSON_IsRaw`](../../docs/core_catalog/bindings/document.lm2#L58109):**

  ```lm2
  document\json\cjson\IsRaw(input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:198](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_3c12740fda6d7661).

- [`document\json\IsString`](../../docs/core_catalog/bindings/document.lm2#L58114)

  **Форма вызова [`cJSON_IsString`](../../docs/core_catalog/bindings/document.lm2#L58114):**

  ```lm2
  document\json\cjson\IsString(input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:195](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_cfea6d78c22a84c5).

- [`document\json\IsTrue`](../../docs/core_catalog/bindings/document.lm2#L58119)

  **Форма вызова [`cJSON_IsTrue`](../../docs/core_catalog/bindings/document.lm2#L58119):**

  ```lm2
  document\json\cjson\IsTrue(input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:191](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_451fad2f91a06a8f).

- [`document\json\SetNumberHelper`](../../docs/core_catalog/bindings/document.lm2#L58682)

  помощник для макроса cJSON_SetNumberValue

  **Форма вызова [`cJSON_SetNumberHelper`](../../docs/core_catalog/bindings/document.lm2#L58682):**

  ```lm2
  document\json\cjson\SetNumberHelper(input_object input_number)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:282](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L282) · [cJSON.h:283](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_64fd9ff7160b37f2).

- [`document\json\SetValuestring`](../../docs/core_catalog/bindings/document.lm2#L58618)

  Измените строку значений object cJSON_String, вступает в силу только в том случае, если type object — cJSON_String.

  **Форма вызова [`cJSON_SetValuestring`](../../docs/core_catalog/bindings/document.lm2#L58618):**

  ```lm2
  document\json\cjson\SetValuestring(input_object input_valuestring)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:285](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L285) · [cJSON.h:286](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_e0fcbbfe16a474bd).

- [`document\json\false`](../../docs/core_catalog/bindings/document.lm2#L59771)

  **Форма вызова [`json_false`](../../docs/core_catalog/bindings/document.lm2#L59771):**

  ```lm2
  document\json\jansson\false()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [jansson.h:104](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e8a81c1c0eb2c33b).

- [`document\json\integer`](../../docs/core_catalog/bindings/document.lm2#L59022)

  integer **

  **Форма вызова [`json_integer`](../../docs/core_catalog/bindings/document.lm2#L59022):**

  ```lm2
  document\json\jansson\integer(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [value.c:882](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L882) · [jansson.h:101](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a7cffc64e44397ab).

- [`document\json\integer_set`](../../docs/core_catalog/bindings/document.lm2#L59482)

  **Форма вызова [`json_integer_set`](../../docs/core_catalog/bindings/document.lm2#L59482):**

  ```lm2
  document\json\jansson\integer_set(input_integer input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:321](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_3f0516e89a24bbe6).

- [`document\json\integer_value`](../../docs/core_catalog/bindings/document.lm2#L59075)

  **Форма вызова [`json_integer_value`](../../docs/core_catalog/bindings/document.lm2#L59075):**

  ```lm2
  document\json\jansson\integer_value(input_integer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:313](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a25c15bc972eb10a).

- [`document\json\null`](../../docs/core_catalog/bindings/document.lm2#L59776)

  **Форма вызова [`json_null`](../../docs/core_catalog/bindings/document.lm2#L59776):**

  ```lm2
  document\json\jansson\null()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [jansson.h:106](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_d45d771b27ee3a11).

- [`document\json\number_value`](../../docs/core_catalog/bindings/document.lm2#L59085)

  номер **

  **Форма вызова [`json_number_value`](../../docs/core_catalog/bindings/document.lm2#L59085):**

  ```lm2
  document\json\jansson\number_value(input_json)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [value.c:963](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L963) · [jansson.h:315](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_d3554a9c0c990f82).

- [`document\json\real`](../../docs/core_catalog/bindings/document.lm2#L59153)

  настоящий **

  **Форма вызова [`json_real`](../../docs/core_catalog/bindings/document.lm2#L59153):**

  ```lm2
  document\json\jansson\real(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [value.c:920](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L920) · [jansson.h:102](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e4e86c2173006d3f).

- [`document\json\real_set`](../../docs/core_catalog/bindings/document.lm2#L59643)

  **Форма вызова [`json_real_set`](../../docs/core_catalog/bindings/document.lm2#L59643):**

  ```lm2
  document\json\jansson\real_set(input_real input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:322](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_9c55e11a69a4709e).

- [`document\json\real_value`](../../docs/core_catalog/bindings/document.lm2#L59103)

  **Форма вызова [`json_real_value`](../../docs/core_catalog/bindings/document.lm2#L59103):**

  ```lm2
  document\json\jansson\real_value(input_real)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:314](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_ddeb70d6e46238df).

- [`document\json\string`](../../docs/core_catalog/bindings/document.lm2#L59041)

  **Форма вызова [`json_string`](../../docs/core_catalog/bindings/document.lm2#L59041):**

  ```lm2
  document\json\jansson\string(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:97](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a7e78d2668b00673).

- [`document\json\string_length`](../../docs/core_catalog/bindings/document.lm2#L59121)

  **Форма вызова [`json_string_length`](../../docs/core_catalog/bindings/document.lm2#L59121):**

  ```lm2
  document\json\jansson\string_length(input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:312](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_096d9072c0f40e04).

- [`document\json\string_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59046)

  **Форма вызова [`json_string_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59046):**

  ```lm2
  document\json\jansson\string_nocheck(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:99](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_8731e3f85109456f).

- [`document\json\string_set`](../../docs/core_catalog/bindings/document.lm2#L59516)

  **Форма вызова [`json_string_set`](../../docs/core_catalog/bindings/document.lm2#L59516):**

  ```lm2
  document\json\jansson\string_set(input_string input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:317](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_674aba17385188a5).

- [`document\json\string_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59522)

  **Форма вызова [`json_string_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59522):**

  ```lm2
  document\json\jansson\string_set_nocheck(input_string input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:319](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e93ebcd9c60f22c9).

- [`document\json\string_setn`](../../docs/core_catalog/bindings/document.lm2#L59584)

  **Форма вызова [`json_string_setn`](../../docs/core_catalog/bindings/document.lm2#L59584):**

  ```lm2
  document\json\jansson\string_setn(input_string input_value input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:318](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_dfce0d50b6d9b57d).

- [`document\json\string_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59591)

  **Форма вызова [`json_string_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59591):**

  ```lm2
  document\json\jansson\string_setn_nocheck(input_string input_value input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:320](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_8d5ae43ddf530b53).

- [`document\json\string_value`](../../docs/core_catalog/bindings/document.lm2#L59112)

  **Форма вызова [`json_string_value`](../../docs/core_catalog/bindings/document.lm2#L59112):**

  ```lm2
  document\json\jansson\string_value(input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:311](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L311)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_109b988686584608).

- [`document\json\stringn`](../../docs/core_catalog/bindings/document.lm2#L59231)

  **Форма вызова [`json_stringn`](../../docs/core_catalog/bindings/document.lm2#L59231):**

  ```lm2
  document\json\jansson\stringn(input_value input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:98](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_a64763c3bd53caa7).

- [`document\json\stringn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59237)

  **Форма вызова [`json_stringn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59237):**

  ```lm2
  document\json\jansson\stringn_nocheck(input_value input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:100](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_0a007480efc1010f).

- [`document\json\true`](../../docs/core_catalog/bindings/document.lm2#L59788)

  простые значения **

  **Форма вызова [`json_true`](../../docs/core_catalog/bindings/document.lm2#L59788):**

  ```lm2
  document\json\jansson\true()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [value.c:974](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L974) · [jansson.h:103](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_6226aa7f87b4e3c0).

<a id="purpose-serialization"></a>
## Сериализация и запись JSON

Сериализация преобразует дерево в текст JSON. Результат может быть новым буфером, записью в предоставленный буфер или последовательностью вызовов обработчика вывода.

| Аргументы | Назначение и использование |
| --- | --- |
| `json`, `item`, `object`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `key` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `flags`, `fmt`, `buffer`, `output`, `length`, `prebuffer`, `format`, `callback` | Режим разбора/вывода, диагностическая ошибка и текстовый буфер либо callback. Jansson callback получает пользовательское data; output/textp получает выделенный текст там, где это предусмотрено. |

- [`document\json\NCJdump`](../../docs/core_catalog/bindings/document.lm2#L60250)

  дамп object NCjson* в выходной файл

  **Форма вызова [`NCJdump`](../../docs/core_catalog/bindings/document.lm2#L60250):**

  ```lm2
  document\json\netcdf\NCJdump(input_json input_flags input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L130) · [ncjson.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_73f88ac109857adb).

- [`document\json\NCJoverwrite`](../../docs/core_catalog/bindings/document.lm2#L60397)

  Перезаписать пару ключ-значение в object dict. Действуйте как NCJinsert, если ключ не найден.

  **Форма вызова [`NCJoverwrite`](../../docs/core_catalog/bindings/document.lm2#L60397):**

  ```lm2
  document\json\netcdf\NCJoverwrite(input_object input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.c:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1104) · [ncjson.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e847800ca78f9c91).

- [`document\json\Print`](../../docs/core_catalog/bindings/document.lm2#L58057)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

  **Форма вызова [`cJSON_Print`](../../docs/core_catalog/bindings/document.lm2#L58057):**

  ```lm2
  document\json\cjson\Print(input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:161](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L161) · [cJSON.h:162](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_daa1ad85f1c3d335).

- [`document\json\PrintBuffered`](../../docs/core_catalog/bindings/document.lm2#L58411)

  Преобразуйте объект cJSON в текст, используя стратегию буферизации. prebuffer — это предположение об окончательном размере. хорошее угадывание уменьшает перераспределение. fmt=0 дает неформатированное значение, =1 дает отформатированное

  **Форма вызова [`cJSON_PrintBuffered`](../../docs/core_catalog/bindings/document.lm2#L58411):**

  ```lm2
  document\json\cjson\PrintBuffered(input_item input_prebuffer input_fmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:165](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L165) · [cJSON.h:166](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_637eec934817bced).

- [`document\json\PrintPreallocated`](../../docs/core_catalog/bindings/document.lm2#L58744)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

  **Форма вызова [`cJSON_PrintPreallocated`](../../docs/core_catalog/bindings/document.lm2#L58744):**

  ```lm2
  document\json\cjson\PrintPreallocated(input_item input_buffer input_length input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:168](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L168) · [cJSON.h:169](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_f95daf60173b78e0).

- [`document\json\PrintUnformatted`](../../docs/core_catalog/bindings/document.lm2#L58063)

  Преобразуйте объект cJSON в текст для передачи/хранения без какого-либо форматирования.

  **Форма вызова [`cJSON_PrintUnformatted`](../../docs/core_catalog/bindings/document.lm2#L58063):**

  ```lm2
  document\json\cjson\PrintUnformatted(input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:163](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L163) · [cJSON.h:164](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_7a063f6659c8e1d6).

- [`document\json\dump_callback`](../../docs/core_catalog/bindings/document.lm2#L59296)

  **Форма вызова [`json_dump_callback`](../../docs/core_catalog/bindings/document.lm2#L59296):**

  ```lm2
  document\json\jansson\dump_callback(input_json input_callback input_data input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:399](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L399)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_af4b923613ae09d9).

- [`document\json\dump_file`](../../docs/core_catalog/bindings/document.lm2#L59322)

  **Форма вызова [`json_dump_file`](../../docs/core_catalog/bindings/document.lm2#L59322):**

  ```lm2
  document\json\jansson\dump_file(input_json input_path input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:398](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_ef98f85adcfbd30b).

- [`document\json\dumpb`](../../docs/core_catalog/bindings/document.lm2#L59379)

  **Форма вызова [`json_dumpb`](../../docs/core_catalog/bindings/document.lm2#L59379):**

  ```lm2
  document\json\jansson\dumpb(input_json input_buffer input_size input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:395](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L395)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_1a40d491e65c96a6).

- [`document\json\dumpf`](../../docs/core_catalog/bindings/document.lm2#L59363)

  **Форма вызова [`json_dumpf`](../../docs/core_catalog/bindings/document.lm2#L59363):**

  ```lm2
  document\json\jansson\dumpf(input_json input_output input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:396](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L396)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_1fde950fe44ebfe5).

- [`document\json\dumpfd`](../../docs/core_catalog/bindings/document.lm2#L59349)

  **Форма вызова [`json_dumpfd`](../../docs/core_catalog/bindings/document.lm2#L59349):**

  ```lm2
  document\json\jansson\dumpfd(input_json input_output input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:397](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_6edc1ef179b468ac).

- [`document\json\dumps`](../../docs/core_catalog/bindings/document.lm2#L59402)

  **Форма вызова [`json_dumps`](../../docs/core_catalog/bindings/document.lm2#L59402):**

  ```lm2
  document\json\jansson\dumps(input_json input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:394](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_b9156ccd2ddf1730).

- [`document\json\sprintf`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f40f7612785b2f6b)

  спринтф

  **Форма вызова `json_sprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [jansson.h:340](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L340) · [jansson.h:342](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_f40f7612785b2f6b).

- [`document\json\vsprintf`](../../docs/core_catalog/bindings/document.lm2#L59219)

  **Форма вызова [`json_vsprintf`](../../docs/core_catalog/bindings/document.lm2#L59219):**

  ```lm2
  document\json\jansson\vsprintf(input_fmt input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:344](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_7f75ac2d2c3ad6b4).

- [`document\json\NCJunparse`](../../docs/core_catalog/bindings/document.lm2#L60265)

  Unparser для преобразования object NCjson в текст в buffer

  **Форма вызова [`NCJunparse`](../../docs/core_catalog/bindings/document.lm2#L60265):**

  ```lm2
  document\json\netcdf\NCJunparse(input_json input_flags input_textp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.c:1140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1140) · [ncjson.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_63f397ee83c8f1ab).

<a id="purpose-resources"></a>
## Контексты, память и сравнение

Копирование, сравнение и освобождение работают с объектами конкретной библиотеки. Настройки аллокаторов задают происхождение памяти; NCJ, cJSON и Jansson сохраняют собственные правила владения.

### Вспомогательные JSON-значения netCDF

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `json`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `key`, `n` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `object`, `key`, `json`, `value`, `dict`, `clonep`, `valuep`, `outsort` | Значение NCJ, ключ словаря и места для полученного узла/копии/вида. Копирование возвращает независимое представление через clonep. |

- [`document\json\NCJappend`](../../docs/core_catalog/bindings/document.lm2#L60474)

  Добавить значение к object array или dict.

  **Форма вызова [`NCJappend`](../../docs/core_catalog/bindings/document.lm2#L60474):**

  ```lm2
  document\json\netcdf\NCJappend(input_object input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.c:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1052) · [ncjson.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_661e470e6a3e732d).

- [`document\json\NCJappendint`](../../docs/core_catalog/bindings/document.lm2#L60338)

  Добавьте значение int к object array или dict.

  **Форма вызова [`NCJappendint`](../../docs/core_catalog/bindings/document.lm2#L60338):**

  ```lm2
  document\json\netcdf\NCJappendint(input_object input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.c:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1088) · [ncjson.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_da1d17e1f998d296).

- [`document\json\NCJclone`](../../docs/core_catalog/bindings/document.lm2#L60223)

  Глубокое клонирование object json

  **Форма вызова [`NCJclone`](../../docs/core_catalog/bindings/document.lm2#L60223):**

  ```lm2
  document\json\netcdf\NCJclone(input_json input_clonep)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L125) · [ncjson.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_cbd23dda9812a0d9).

- [`document\json\NCJcvt`](../../docs/core_catalog/bindings/document.lm2#L60210)

  Преобразовать одну сортировку json в значение другого type; не используйте объединение, чтобы мы знали, когда вернуть sval

  **Форма вызова [`NCJcvt`](../../docs/core_catalog/bindings/document.lm2#L60210):**

  ```lm2
  document\json\netcdf\NCJcvt(input_value input_outsort input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.c:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L729) · [ncjson.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9c5f6c395dde1360).

- [`document\json\NCJdictget`](../../docs/core_catalog/bindings/document.lm2#L60195)

  Получить значение ключа dict по имени

  **Форма вызова [`NCJdictget`](../../docs/core_catalog/bindings/document.lm2#L60195):**

  ```lm2
  document\json\netcdf\NCJdictget(input_dict input_key input_valuep)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L89) · [ncjson.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4c6c927347fc31d1).

- [`document\json\NCJdictlookup`](../../docs/core_catalog/bindings/document.lm2#L60180)

  Функциональная версия NCJdictget

  **Форма вызова [`NCJdictlookup`](../../docs/core_catalog/bindings/document.lm2#L60180):**

  ```lm2
  document\json\netcdf\NCJdictlookup(input_dict input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.c:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L647) · [ncjson.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fa8736fb2695f30a).

- [`document\json\NCJdictsort`](../../docs/core_catalog/bindings/document.lm2#L60453)

  Сортировка словаря по ключу

  **Форма вызова [`NCJdictsort`](../../docs/core_catalog/bindings/document.lm2#L60453):**

  ```lm2
  document\json\netcdf\NCJdictsort(input_jdict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L136) · [ncjson.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_454e151352c9664b).

- [`document\json\NCJinsert`](../../docs/core_catalog/bindings/document.lm2#L60383)

  Вставьте пару (string)ключ-(NCjson*)значение в object dict. ключ будет скопирован; jvalue не будет

  **Форма вызова [`NCJinsert`](../../docs/core_catalog/bindings/document.lm2#L60383):**

  ```lm2
  document\json\netcdf\NCJinsert(input_object input_key input_jvalue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.c:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L973) · [ncjson.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c3fae8addd96309b).

- [`document\json\NCJinsertint`](../../docs/core_catalog/bindings/document.lm2#L60353)

  Вставьте пару ключ-значение в object dict. ключ и значение будут скопированы

  **Форма вызова [`NCJinsertint`](../../docs/core_catalog/bindings/document.lm2#L60353):**

  ```lm2
  document\json\netcdf\NCJinsertint(input_object input_key input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.c:1031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1031) · [ncjson.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_423059d24ca92e9a).

- [`document\json\NCJnew`](../../docs/core_catalog/bindings/document.lm2#L60308)

  Создайте новый узел JSON заданного типа.

  **Форма вызова [`NCJnew`](../../docs/core_catalog/bindings/document.lm2#L60308):**

  ```lm2
  document\json\netcdf\NCJnew(input_sort input_objectp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.c:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L566) · [ncjson.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_226285a09c93e559).

- [`document\json\NCJreclaim`](../../docs/core_catalog/bindings/document.lm2#L60462)

  Восстановить дерево JSON

  **Форма вызова [`NCJreclaim`](../../docs/core_catalog/bindings/document.lm2#L60462):**

  ```lm2
  document\json\netcdf\NCJreclaim(input_json)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L77) · [ncjson.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_09723d711859db97).

- [`document\json\NCJtotext`](../../docs/core_catalog/bindings/document.lm2#L60236)

  преобразовать object NCjson* в выходную string

  **Форма вызова [`NCJtotext`](../../docs/core_catalog/bindings/document.lm2#L60236):**

  ```lm2
  document\json\netcdf\NCJtotext(input_json input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncjson.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L133) · [ncjson.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_efe9d103c1218070).

### Сравнение, копирование и JSON Patch

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `value`, `target`, `item` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `from`, `to`, `patches`, `patch`, `a`, `b`, `value1`, `value2` | Исходный/целевой документ, JSON Patch либо два значения для сравнения. Recurse выбирает глубокую копию; case_sensitive задаёт сравнение ключей cJSON. |

- [`document\json\cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/document.lm2#L58310)

  Возвращает 0 в случае успеха.

  **Форма вызова [`cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/document.lm2#L58310):**

  ```lm2
  document\json\cjson\cJSONUtils_ApplyPatches(input_object input_patches)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON_Utils.h:43](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L43) · [cJSON_Utils.h:44](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_6f3e6a0190bcb582).

- [`document\json\cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58316)

  **Форма вызова [`cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58316):**

  ```lm2
  document\json\cjson\cJSONUtils_ApplyPatchesCaseSensitive(input_object input_patches)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON_Utils.h:45](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_0d65ca09e311aefb).

- [`document\json\cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/document.lm2#L57988)

  примечание: это изменяет object в 'from' и 'to', сортируя элементы по их ключу.

  **Форма вызова [`cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/document.lm2#L57988):**

  ```lm2
  document\json\cjson\cJSONUtils_GenerateMergePatch(input_from input_to)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON_Utils.h:73](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L73) · [cJSON_Utils.h:74](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_fb19933555533426).

- [`document\json\cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L57994)

  **Форма вызова [`cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L57994):**

  ```lm2
  document\json\cjson\cJSONUtils_GenerateMergePatchCaseSensitive(input_from input_to)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON_Utils.h:75](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_fdea25977f4a30bd).

- [`document\json\cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/document.lm2#L58001)

  примечание: это изменяет object в 'from' и 'to', сортируя элементы по их ключу.

  **Форма вызова [`cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/document.lm2#L58001):**

  ```lm2
  document\json\cjson\cJSONUtils_GeneratePatches(input_from input_to)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON_Utils.h:38](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L38) · [cJSON_Utils.h:39](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_da0dc2df211ea13d).

- [`document\json\cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58007)

  **Форма вызова [`cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58007):**

  ```lm2
  document\json\cjson\cJSONUtils_GeneratePatchesCaseSensitive(input_from input_to)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON_Utils.h:40](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c1342475a3494547).

- [`document\json\cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/document.lm2#L58566)

  цель будет изменена патчем. return value — новый PTR для цели.

  **Форма вызова [`cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/document.lm2#L58566):**

  ```lm2
  document\json\cjson\cJSONUtils_MergePatch(input_target input_patch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON_Utils.h:69](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L69) · [cJSON_Utils.h:70](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_3027d21dc7dec654).

- [`document\json\cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58572)

  **Форма вызова [`cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58572):**

  ```lm2
  document\json\cjson\cJSONUtils_MergePatchCaseSensitive(input_target input_patch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON_Utils.h:71](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_5e58eb7d4eeafcb5).

- [`document\json\Compare`](../../docs/core_catalog/bindings/document.lm2#L58427)

  Рекурсивно сравнить два элемента cJSON на предмет равенства. Если a или b имеют значение NULL или недействительны, они будут считаться неравными. case_sensitive определяет, обрабатываются ли ключи object с учетом регистра (1) или без учета регистра (0).

  **Форма вызова [`cJSON_Compare`](../../docs/core_catalog/bindings/document.lm2#L58427):**

  ```lm2
  document\json\cjson\Compare(input_a input_b input_case_sensitive)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:259](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L259) · [cJSON.h:261](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_8f265bd96daedb57).

- [`document\json\Duplicate`](../../docs/core_catalog/bindings/document.lm2#L58370)

  Дублирование элемента cJSON

  **Форма вызова [`cJSON_Duplicate`](../../docs/core_catalog/bindings/document.lm2#L58370):**

  ```lm2
  document\json\cjson\Duplicate(input_item input_recurse)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:254](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L254) · [cJSON.h:255](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_bc19b8166d03b36f).

- [`document\json\copy`](../../docs/core_catalog/bindings/document.lm2#L59952)

  копирование

  **Форма вызова [`json_copy`](../../docs/core_catalog/bindings/document.lm2#L59952):**

  ```lm2
  document\json\jansson\copy(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [value.c:1056](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L1056) · [jansson.h:351](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_7f90e103d223f411).

- [`document\json\deep_copy`](../../docs/core_catalog/bindings/document.lm2#L59142)

  **Форма вызова [`json_deep_copy`](../../docs/core_catalog/bindings/document.lm2#L59142):**

  ```lm2
  document\json\jansson\deep_copy(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:354](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L354)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_8bffdc5ee66d3cd2).

- [`document\json\equal`](../../docs/core_catalog/bindings/document.lm2#L59133)

  равенство

  **Форма вызова [`json_equal`](../../docs/core_catalog/bindings/document.lm2#L59133):**

  ```lm2
  document\json\jansson\equal(input_value1 input_value2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [value.c:1020](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L1020) · [jansson.h:347](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_c0c2021a34cf995c).

### Память, владение и сведения о версии

| Аргументы | Назначение и использование |
| --- | --- |
| `json`, `object`, `item` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `fmt`, `malloc_fn`, `free_fn`, `error`, `flags`, `realloc_fn`, `pointer`, `hooks` | Согласованные аллокаторы и выделенная память, format-описание pack/unpack либо тройка версии для сравнения. |

- [`document\json\cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/document.lm2#L58209)

  Реализовать спецификацию RFC6901 (https://tools.ietf.org/html/rfc6901) JSON Pointer.

  **Форма вызова [`cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/document.lm2#L58209):**

  ```lm2
  document\json\cjson\cJSONUtils_GetPointer(input_object input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON_Utils.h:33](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L33) · [cJSON_Utils.h:34](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_1489abc5688aab5d).

- [`document\json\cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58215)

  **Форма вызова [`cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58215):**

  ```lm2
  document\json\cjson\cJSONUtils_GetPointerCaseSensitive(input_object input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON_Utils.h:35](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_1081368bfd397ef5).

- [`document\json\CreateRaw`](../../docs/core_catalog/bindings/document.lm2#L58161)

  необработанный JSON

  **Форма вызова [`cJSON_CreateRaw`](../../docs/core_catalog/bindings/document.lm2#L58161):**

  ```lm2
  document\json\cjson\CreateRaw(input_raw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:207](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L207) · [cJSON.h:208](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_15c90a02fae96779).

- [`document\json\Delete`](../../docs/core_catalog/bindings/document.lm2#L58829)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

  **Форма вызова [`cJSON_Delete`](../../docs/core_catalog/bindings/document.lm2#L58829):**

  ```lm2
  document\json\cjson\Delete(input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:170](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L170) · [cJSON.h:171](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_c285911607d0ab37).

- [`document\json\GetErrorPtr`](../../docs/core_catalog/bindings/document.lm2#L58755)

  Для анализа неудачных парсов. Это возвращает pointer на ошибку синтаксического анализа. Вам, вероятно, придется просмотреть несколько символов назад, чтобы понять это. Определяется, когда cJSON_Parse() возвращает 0. 0 , когда cJSON_Parse() завершается успешно.

  **Форма вызова [`cJSON_GetErrorPtr`](../../docs/core_catalog/bindings/document.lm2#L58755):**

  ```lm2
  document\json\cjson\GetErrorPtr()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [cJSON.h:181](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L181) · [cJSON.h:182](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_34d6625128c4b72a).

- [`document\json\InitHooks`](../../docs/core_catalog/bindings/document.lm2#L58839)

  Предоставьте function malloc, realloc и free для cJSON.

  **Форма вызова [`cJSON_InitHooks`](../../docs/core_catalog/bindings/document.lm2#L58839):**

  ```lm2
  document\json\cjson\InitHooks(input_hooks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:149](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L149) · [cJSON.h:150](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_df737a5add77b3f8).

- [`document\json\Minify`](../../docs/core_catalog/bindings/document.lm2#L58851)

  Уменьшите string, удалите из string пустые символы (например, ' ', '\t', '\r', '\n') ). pointer ввода json не может указывать на область адреса, доступную read-only, например строковую константу, но должен указывать на область адреса, доступную для чтения и записи.

  **Форма вызова [`cJSON_Minify`](../../docs/core_catalog/bindings/document.lm2#L58851):**

  ```lm2
  document\json\cjson\Minify(input_json)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:263](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L263) · [cJSON.h:266](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_b9b4174e0abfe58c).

- [`document\json\Version`](../../docs/core_catalog/bindings/document.lm2#L58761)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

  **Форма вызова [`cJSON_Version`](../../docs/core_catalog/bindings/document.lm2#L58761):**

  ```lm2
  document\json\cjson\Version()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [cJSON.h:146](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L146) · [cJSON.h:147](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_f06f233d0a8ebb48).

- [`document\json\free`](../../docs/core_catalog/bindings/document.lm2#L58799)

  **Форма вызова [`cJSON_free`](../../docs/core_catalog/bindings/document.lm2#L58799):**

  ```lm2
  document\json\cjson\free(input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:300](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L300)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_82f823ad5301e890).

- [`document\json\malloc`](../../docs/core_catalog/bindings/document.lm2#L58862)

  object malloc/free, использующие function malloc/free, установленные с помощью cJSON_InitHooks.

  **Форма вызова [`cJSON_malloc`](../../docs/core_catalog/bindings/document.lm2#L58862):**

  ```lm2
  document\json\cjson\malloc(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cJSON.h:298](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L298) · [cJSON.h:299](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_cjson.ru.md#method-capi_a969b97d074e0f05).

- [`document\json\jansson_version_cmp`](../../docs/core_catalog/bindings/document.lm2#L59167)

  **Пример LMX:**

  ```lm2
  document\json\jansson\jansson_version_cmp(2 15 1)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 0. Пример не запускался (NOT_RUN).

  **Форма вызова [`jansson_version_cmp`](../../docs/core_catalog/bindings/document.lm2#L59167):**

  ```lm2
  document\json\jansson\jansson_version_cmp(input_major input_minor input_micro)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:419](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_49f65f3906c14e7d).

- [`document\json\jansson_version_str`](../../docs/core_catalog/bindings/document.lm2#L59757)

  проверка версии во время выполнения

  **Форма вызова [`jansson_version_str`](../../docs/core_catalog/bindings/document.lm2#L59757):**

  ```lm2
  document\json\jansson\jansson_version_str()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [jansson.h:416](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L416) · [jansson.h:418](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_6219d15ac036be8f).

- [`document\json\jsmn_init`](../../docs/core_catalog/bindings/document.lm2#L60162)

  Создайте parser JSON для array token.

  **Форма вызова [`jsmn_init`](../../docs/core_catalog/bindings/document.lm2#L60162):**

  ```lm2
  document\json\jsmn\jsmn_init(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jsmn.h:89](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L89) · [jsmn.h:92](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_jsmn.ru.md#method-capi_9ce7ca0b18ad1db1).

- [`document\json\decref`](../../docs/core_catalog/bindings/document.lm2#L59871)

  **Форма вызова [`json_decref`](../../docs/core_catalog/bindings/document.lm2#L59871):**

  ```lm2
  document\json\jansson\decref(input_json)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:131](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_708542bb97f5a051).

- [`document\json\decrefp`](../../docs/core_catalog/bindings/document.lm2#L59961)

  **Форма вызова [`json_decrefp`](../../docs/core_catalog/bindings/document.lm2#L59961):**

  ```lm2
  document\json\jansson\decrefp(input_json)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:137](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_3d295399b7bf484e).

- [`document\json\delete`](../../docs/core_catalog/bindings/document.lm2#L59877)

  не звоните json_delete напрямую

  **Форма вызова [`json_delete`](../../docs/core_catalog/bindings/document.lm2#L59877):**

  ```lm2
  document\json\jansson\delete(input_json)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [value.c:991](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L991) · [jansson.h:128](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_67f111ced3c6be18).

- [`document\json\error_code`](../../docs/core_catalog/bindings/document.lm2#L59056)

  **Форма вызова [`json_error_code`](../../docs/core_catalog/bindings/document.lm2#L59056):**

  ```lm2
  document\json\jansson\error_code(input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:181](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_3e7862ae784863ec).

- [`document\json\get_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L59457)

  **Форма вызова [`json_get_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L59457):**

  ```lm2
  document\json\jansson\get_alloc_funcs(input_malloc_fn input_free_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:409](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_50943e125e697b05).

- [`document\json\get_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L59470)

  **Форма вызова [`json_get_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L59470):**

  ```lm2
  document\json\jansson\get_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:413](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_26df8d67bd5428e0).

- [`document\json\incref`](../../docs/core_catalog/bindings/document.lm2#L59863)

  **Форма вызова [`json_incref`](../../docs/core_catalog/bindings/document.lm2#L59863):**

  ```lm2
  document\json\jansson\incref(input_json)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:122](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_f7915f7939ceff4e).

- [`document\json\pack`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e79c0d07a7e298e0)

  упаковать, распаковать

  **Форма вызова `json_pack`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [jansson.h:324](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L324) · [jansson.h:326](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L326)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e79c0d07a7e298e0).

- [`document\json\pack_ex`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_71617a4fd8e6cc18)

  **Форма вызова `json_pack_ex`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [jansson.h:327](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_71617a4fd8e6cc18).

- [`document\json\set_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L59194)

  **Форма вызова [`json_set_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L59194):**

  ```lm2
  document\json\jansson\set_alloc_funcs(input_malloc_fn input_free_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:408](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_e4c39e7be7f1d60f).

- [`document\json\set_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L59207)

  **Форма вызова [`json_set_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L59207):**

  ```lm2
  document\json\jansson\set_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:411](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_b8d9340d0ff3b406).

- [`document\json\unpack`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_17c5e2a3a6a0f997)

  **Форма вызова `json_unpack`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [jansson.h:335](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_17c5e2a3a6a0f997).

- [`document\json\unpack_ex`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_9a3840dc1fb199cd)

  **Форма вызова `json_unpack_ex`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [jansson.h:336](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_9a3840dc1fb199cd).

- [`document\json\vpack_ex`](../../docs/core_catalog/bindings/document.lm2#L59446)

  **Форма вызова [`json_vpack_ex`](../../docs/core_catalog/bindings/document.lm2#L59446):**

  ```lm2
  document\json\jansson\vpack_ex(input_error input_flags input_fmt input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:329](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_f55b97655a34bc95).

- [`document\json\vunpack_ex`](../../docs/core_catalog/bindings/document.lm2#L59694)

  **Форма вызова [`json_vunpack_ex`](../../docs/core_catalog/bindings/document.lm2#L59694):**

  ```lm2
  document\json\jansson\vunpack_ex(input_root input_error input_flags input_fmt input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jansson.h:337](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#method-capi_2f16ad575d7351f6).

<a id="example-capi_49f65f3906c14e7d"></a>
#### Пример: `document\json\jansson_version_cmp`

Сравнение версии Jansson с 2.15.1.

```lm2
Examples:
    usage:
        int: major 2
        int: minor 15
        int: micro 1
        return: int
        run:
            return: document\json\jansson_version_cmp(major minor micro)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_acoustic_jansson\Examples\usage\run()
```

Проверка ожидает нативный результат: `0`.

[Пример LMX](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

В исходниках проверок заданы следующие варианты:

| Аргументы | Результат |
| --- | --- |
| `2 15 1` | `0` |
| `2 15 0` | `1` |
