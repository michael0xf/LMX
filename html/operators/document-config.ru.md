# Конфигурационные форматы

Конфигурационные форматы — библиотеки gb, inih, LibYAML и tomlc99.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\config`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L22778) | Память, строки, контейнеры, файлы и системные службы. |
| LibYAML | [Справка](../../docs/core_catalog/bindings/documents_libyaml.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L22963) | Сканирование, разбор и вывод YAML с явным временем жизни парсера, средства вывода и событий. |
| tomlc99 | [Справка](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L23796) | Разбор конфигурационных таблиц TOML и чтение типизированных значений. |
| inih | [Справка](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/text_hash_extra_inih.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L22843) | Разбор INI с синхронным обработчиком записей и указанием первой некорректной строки. |

## Содержание

- [Разбор и чтение конфигурации](#purpose-parsing)
- [Поиск и преобразование значений](#purpose-lookup)
- [Изменение и запись](#purpose-update)
- [Объекты, массивы и ресурсы](#purpose-structure)

<a id="purpose-parsing"></a>
## Разбор и чтение конфигурации

INI передаёт найденные пары обработчику. TOML возвращает дерево таблиц, а YAML допускает работу с токенами, событиями или целым документом; способ разбора выбирают до чтения данных.

| Аргументы | Назначение и использование |
| --- | --- |
| `parser`, `document`, `event`, `token` | Парсер, emitter, документ или узел конфигурации. TOML arr/tab принадлежат разобранному документу; события и токены YAML имеют собственные операции освобождения. |
| `handler`, `user`, `data`, `file`, `string`, `filename`, `handler_func`, `input` | Источник текста с длиной, файл или callback чтения. INI handler получает section/key/value и переданное user-состояние. |
| `errbuf`, `errbufsz`, `err`, `encoding` | Буфер диагностического текста и его ёмкость либо объект ошибки; encoding выбирает кодировку YAML-входа. |

- [`document\config\ini_error_string`](../../docs/core_catalog/bindings/document.lm2#L22796)

  **Форма вызова [`gb_ini_error_string`](../../docs/core_catalog/bindings/document.lm2#L22796):**

  ```lm2
  document\config\gb\ini_error_string(input_err)
  ```

  **Реализация в заголовке:** [gb_ini.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:22791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22791)

  Источник: [gb_ini.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:22791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22791)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f7a5b65cecd0b080).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb_ini.h:245 (gb: gb_ini_error_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:22791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22791)

- [`document\config\ini_parse`](../../docs/core_catalog/bindings/document.lm2#L22820)

  **Форма вызова [`gb_ini_parse`](../../docs/core_catalog/bindings/document.lm2#L22820):**

  ```lm2
  document\config\gb\ini_parse(input_filename input_handler_func input_data)
  ```

  **Реализация в заголовке:** [gb_ini.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-333) · [Адаптер LMX: document.lm2:22811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22811)

  Источник: [gb_ini.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:22811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22811)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1c8fd6913e4e8f25).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb_ini.h:242 (gb: gb_ini_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:22811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22811)

- [`document\config\ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22834)

  **Форма вызова [`gb_ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22834):**

  ```lm2
  document\config\gb\ini_parse_file(input_file input_handler_func input_data)
  ```

  **Реализация в заголовке:** [gb_ini.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-347) · [Адаптер LMX: document.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22825)

  Источник: [gb_ini.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-243) · [Адаптер LMX: document.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22825)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_475832fbac434872).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb_ini.h:243 (gb: gb_ini_parse_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-243) · [Адаптер LMX: document.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22825)

- [`document\config\inih\ini_parse`](../../docs/core_catalog/bindings/document.lm2#L22879)

  Разобрать файл в стиле INI. Может содержать [разделы], пары имя=значение (пробелы удалены) и комментарии, начинающиеся с ';' (точка с запятой). Раздел имеет вид "", если пара имя=значение анализируется перед любым заголовком раздела. Пары имя:значение также поддерживаются в качестве уступки configparser Python.

  **Форма вызова [`ini_parse`](../../docs/core_catalog/bindings/document.lm2#L22879):**

  ```lm2
  document\config\inih\ini_parse(input_filename input_handler input_user)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для каждой проанализированной пары имя=значение вызовите function-обработчик с заданным pointer пользователя, а также разделом, именем и значением (данные действительны только на время вызова обработчика). Обработчик должен возвращать ненулевое значение в случае успеха и ноль в случае ошибки.

  Возвращает 0 в случае успеха, номер строки первой ошибки в случае ошибки синтаксического анализа (не останавливается при первой ошибке), -1 в случае ошибки открытия файла, -2 в случае ошибки memory allocation (только когда INI_USE_STACK равен нулю) или -3 в случае ошибки чтения файла.

  См. документацию в заголовочном файле.

  </details>

  **Реализация C:** [ini.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-280)

  Источник: [ini.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-279) · [ini.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:22866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22866)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_inih.ru.md#method-capi_a7d97347b980a1f3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: INI](https://ru.wikipedia.org/wiki/INI) · [Исходник C: ini.h:82 (inih: ini_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:22866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22866)

- [`document\config\inih\ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22950)

  То же, что ini_parse(), но вместо имени файла принимает FILE*. Это не закрывает файл после его завершения — это должен сделать вызывающий объект.

  **Форма вызова [`ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22950):**

  ```lm2
  document\config\inih\ini_parse_file(input_file input_handler input_user)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. документацию в заголовочном файле.

  </details>

  **Реализация C:** [ini.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-273)

  Источник: [ini.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-272) · [ini.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:22938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22938)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_inih.ru.md#method-capi_9a260b6f922c351c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: INI](https://ru.wikipedia.org/wiki/INI) · [Исходник C: ini.h:86 (inih: ini_parse_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:22938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22938)

- [`document\config\ini_parse_stream`](../../docs/core_catalog/bindings/document.lm2#L22933)

  То же, что ini_parse(), но вместо имени файла принимает function pointer ini_reader. Используется для реализации пользовательского или строкового ввода-вывода (см. также ini_parse_string).

  **Форма вызова [`ini_parse_stream`](../../docs/core_catalog/bindings/document.lm2#L22933):**

  ```lm2
  document\config\inih\ini_parse_stream(input_reader input_stream input_handler input_user)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. документацию в заголовочном файле.

  </details>

  **Реализация C:** [ini.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-95)

  Источник: [ini.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-94) · [ini.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:22919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22919)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_inih.ru.md#method-capi_40fc52218d9c1768).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: INI](https://ru.wikipedia.org/wiki/INI) · [Исходник C: ini.h:91 (inih: ini_parse_stream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:22919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22919)

- [`document\config\ini_parse_string`](../../docs/core_catalog/bindings/document.lm2#L22895)

  То же, что ini_parse(), но вместо файла принимает string с нулевым завершением и данными INI. Полезно для анализа данных INI из сетевого socket или тех, которые уже находятся в memory.

  **Форма вызова [`ini_parse_string`](../../docs/core_catalog/bindings/document.lm2#L22895):**

  ```lm2
  document\config\inih\ini_parse_string(input_string input_handler input_user)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. документацию в заголовочном файле.

  </details>

  **Реализация C:** [ini.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-321)

  Источник: [ini.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-320) · [ini.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:22883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22883)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_inih.ru.md#method-capi_1117ef09b39579e4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: INI](https://ru.wikipedia.org/wiki/INI) · [Исходник C: ini.h:97 (inih: ini_parse_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:22883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22883)

  <a id="scenario-more_data_ini_settings"></a>
  **Прочитать настройки INI и найти ошибочную строку**

  Разберём секцию sensor с именем и частотой измерений. Обработчик получает секцию, ключ и значение и записывает только известные настройки в структуру.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/text_hash_extra_inih.lm2"

  IniSettings:
      return: int
      run:
          InihNative\Settings: settings
          Standard\memset(@settings, 0, sizeof(settings))
          Standard\assert(document\config\ini_parse_string("[sensor]\nname=north\nrate=42\n", InihNative\settingsCallback(), @settings) = 0)
          Standard\assert(settings\rate = 42 && Standard\strcmp(@settings\name[0], "north") = 0 && settings\fields = 2)
          Standard\assert(document\config\ini_parse_string("[sensor]\ninvalid\n", InihNative\settingsCallback(), @settings) = 2)
          Standard\puts("INI sensor north: rate 42; invalid line 2")
          return: 0
  ```

  Проверим имя north, частоту 42 и два принятых поля. Во втором документе строка без знака равенства возвращает номер ошибочной строки 2.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ini_settings.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ini_settings.lm3&lang=ru&ref=main#line-1)

- [`document\config\ini_parse_string_length`](../../docs/core_catalog/bindings/document.lm2#L22914)

  То же, что ini_parse_string(), но принимает string и ее длину, исключая strlen(). Полезно для анализа данных INI из сетевого socket или тех, которые уже находятся в memory, или для взаимодействия с C++ std::string_view.

  **Форма вызова [`ini_parse_string_length`](../../docs/core_catalog/bindings/document.lm2#L22914):**

  ```lm2
  document\config\inih\ini_parse_string_length(input_string input_length input_handler input_user)
  ```

  <a id="worked-capi_9e33c6ee265ffd85"></a>
  **Пример на LMX · `ini_parse_string_length`**

  Буфер содержит текст INI известной длины. Передадим обработчику пары имён и значений и сохраним номер первой ошибочной строки.

  ```lm2
  int: status := document\config\inih\ini_parse_string_length(source byteCount handler context)
  int: errorLine := 0
  if: status > 0
      errorLine := status
  ```

  Успешный разбор возвращает 0. Положительный код указывает строку с ошибкой. Отрицательный код описывает сбой самого чтения или обработки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. документацию в заголовочном файле.

  </details>

  **Реализация C:** [ini.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-326)

  Источник: [ini.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-325) · [ini.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:22900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22900)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_inih.ru.md#method-capi_9e33c6ee265ffd85).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: INI](https://ru.wikipedia.org/wiki/INI) · [Исходник C: ini.h:102 (inih: ini_parse_string_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:22900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22900)

- [`document\config\toml_parse`](../../docs/core_catalog/bindings/document.lm2#L23865)

  Разберите string, содержащую полную конфигурацию. Вернуть таблицу в случае успеха или 0 в противном случае. Вызывающий должен после использования toml_free(возвращаемое значение).

  **Форма вызова [`toml_parse`](../../docs/core_catalog/bindings/document.lm2#L23865):**

  ```lm2
  document\config\tomlc99\toml_parse(input_conf input_errbuf input_errbufsz)
  ```

  **Реализация C:** [toml.c:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1402)

  Источник: [toml.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:23854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23854) · [toml.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:23854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23854)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_e9da4580c34079bf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:55 (tomlc99: toml_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:23854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23854)

- [`document\config\toml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L23849)

  Разобрать файл. Вернуть таблицу в случае успеха или 0 в противном случае. Вызывающий должен после использования toml_free(возвращаемое значение).

  **Фрагмент исходного примера:**

  ```c
  }

  static void cat(FILE *fp) {
    char errbuf[200];

    toml_table_t *tab = toml_parse_file(fp, errbuf, sizeof(errbuf));
    if (!tab) {
      fprintf(stderr, "ERROR: %s\n", errbuf);
      exit(1);
    }

    print_table(tab);
    printf("\n");
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L23849):**

  ```lm2
  document\config\tomlc99\toml_parse_file(input_fp input_errbuf input_errbufsz)
  ```

  **Реализация C:** [toml.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1480)

  Источник: [toml.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-46) · [Адаптер LMX: document.lm2:23839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23839) · [toml.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-49) · [Адаптер LMX: document.lm2:23839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23839)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_a7e2c8a4373ace87).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:49 (tomlc99: toml_parse_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-49) · [Адаптер LMX: document.lm2:23839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23839)

- [`document\config\yaml_parser_delete`](../../docs/core_catalog/bindings/document.lm2#L23529)

  **Фрагмент исходного примера:**

  ```c

          if (!yaml_emitter_emit(&emitter, &event))
              goto emitter_error;
      }

      yaml_parser_delete(&parser);
      yaml_emitter_delete(&emitter);

      return 0;

  parser_error:

      /* Display a parser error message. */
  ```

  Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

  **Форма вызова [`yaml_parser_delete`](../../docs/core_catalog/bindings/document.lm2#L23529):**

  ```lm2
  document\config\libyaml\yaml_parser_delete(input_parser)
  ```

  **Реализация C:** [api.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-220)

  Источник: [yaml.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1332) · [Адаптер LMX: document.lm2:23525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23525) · [example-reformatter.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-106)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_ff77ab45a161a1e3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1332 (libyaml: yaml_parser_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1332) · [Адаптер LMX: document.lm2:23525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23525)

- [`document\config\yaml_parser_initialize`](../../docs/core_catalog/bindings/document.lm2#L23521)

  **Фрагмент исходного примера:**

  ```c
      return 0;
  }

  /* Initialize the parser and emitter objects. */

  if (!yaml_parser_initialize(&parser))
      goto parser_error;

  if (!yaml_emitter_initialize(&emitter))
      goto emitter_error;

  /* Set the parser parameters. */

  ```

  Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

  **Форма вызова [`yaml_parser_initialize`](../../docs/core_catalog/bindings/document.lm2#L23521):**

  ```lm2
  document\config\libyaml\yaml_parser_initialize(input_parser)
  ```

  **Реализация C:** [api.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-177)

  Источник: [yaml.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1323) · [Адаптер LMX: document.lm2:23516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23516) · [example-reformatter.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-68)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_0b9aafe4da5a38ce).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1323 (libyaml: yaml_parser_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1323) · [Адаптер LMX: document.lm2:23516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23516)

- [`document\config\yaml_parser_load`](../../docs/core_catalog/bindings/document.lm2#L23354)

  **Форма вызова [`yaml_parser_load`](../../docs/core_catalog/bindings/document.lm2#L23354):**

  ```lm2
  document\config\libyaml\yaml_parser_load(input_parser input_document)
  ```

  **Реализация C:** [loader.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Floader.c&lang=ru#line-87)

  Источник: [yaml.h:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1457) · [Адаптер LMX: document.lm2:23347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23347) · [yaml.h:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1451) · [Адаптер LMX: document.lm2:23347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23347)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_123d0afba056685c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1457 (libyaml: yaml_parser_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1457) · [Адаптер LMX: document.lm2:23347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23347)

  <a id="scenario-more_data_yaml_sequence"></a>
  **Прочитать последовательность YAML**

  Загрузим YAML-последовательность из двух скалярных значений. Элементы последовательности хранят номера узлов; сам узел получим через yaml_document_get_node.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/documents_libyaml.lm2"

  YamlSequence:
      return: int
      run:
          []char: input := "- red\n- blue\n\0"
          document\config\libyaml\yaml_parser_t: parser
          document\config\libyaml\yaml_document_t: yamlDocument
          Standard\assert(document\config\yaml_parser_initialize(@parser))
          document\config\yaml_parser_set_input_string(@parser, (cast: (const: @uchar) @input[0]), 13)
          Standard\assert(document\config\yaml_parser_load(@parser, @yamlDocument))
          @document\config\libyaml\yaml_node_t: root := document\config\yaml_document_get_root_node(@yamlDocument)
          Standard\assert(root != 0 && root\type = YamlNative\YAML_SEQUENCE_NODE())
          Standard\assert(YamlNative\sequenceLength(root) = 2)
          @document\config\libyaml\yaml_node_t: first := document\config\yaml_document_get_node(@yamlDocument, root\data\sequence\items\start[0])
          @document\config\libyaml\yaml_node_t: second := document\config\yaml_document_get_node(@yamlDocument, root\data\sequence\items\start[1])
          Standard\assert(first\type = YamlNative\YAML_SCALAR_NODE() && second\type = YamlNative\YAML_SCALAR_NODE())
          Standard\assert(Standard\strcmp((cast: (const: @char) first\data\scalar\value), "red") = 0)
          Standard\assert(Standard\strcmp((cast: (const: @char) second\data\scalar\value), "blue") = 0)
          document\config\yaml_document_delete(@yamlDocument)
          document\config\yaml_parser_delete(@parser)
          Standard\puts("YAML colors: red, blue")
          return: 0
  ```

  Проверим два элемента и строки red и blue. Сначала удалим документ, владеющий узлами, затем состояние парсера.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_yaml_sequence.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_yaml_sequence.lm3&lang=ru&ref=main#line-1)

- [`document\config\yaml_parser_parse`](../../docs/core_catalog/bindings/document.lm2#L23366)

  **Фрагмент исходного примера:**

  ```c

  while (!done)
  {
      /* Get the next event. */

      if (!yaml_parser_parse(&parser, &event))
          goto parser_error;

      /* Check if this is the stream end. */

      if (event.type == YAML_STREAM_END_EVENT) {
          done = 1;
      }
  ```

  Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

  **Форма вызова [`yaml_parser_parse`](../../docs/core_catalog/bindings/document.lm2#L23366):**

  ```lm2
  document\config\libyaml\yaml_parser_parse(input_parser input_event)
  ```

  **Реализация C:** [parser.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=ru#line-189)

  Источник: [yaml.h:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1432) · [Адаптер LMX: document.lm2:23359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23359) · [example-reformatter.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_3c71e56ca4bb5cc4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1432 (libyaml: yaml_parser_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1432) · [Адаптер LMX: document.lm2:23359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23359)

- [`document\config\yaml_parser_scan`](../../docs/core_catalog/bindings/document.lm2#L23391)

  **Форма вызова [`yaml_parser_scan`](../../docs/core_catalog/bindings/document.lm2#L23391):**

  ```lm2
  document\config\libyaml\yaml_parser_scan(input_parser input_token)
  ```

  **Реализация C:** [scanner.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fscanner.c&lang=ru#line-749)

  Источник: [yaml.h:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1408) · [Адаптер LMX: document.lm2:23384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23384) · [yaml.h:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1401) · [Адаптер LMX: document.lm2:23384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23384)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_1d61867547553cc2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1408 (libyaml: yaml_parser_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1408) · [Адаптер LMX: document.lm2:23384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23384)

- [`document\config\yaml_parser_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23402)

  **Форма вызова [`yaml_parser_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23402):**

  ```lm2
  document\config\libyaml\yaml_parser_set_encoding(input_parser input_encoding)
  ```

  **Реализация C:** [api.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-342)

  Источник: [yaml.h:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1384) · [Адаптер LMX: document.lm2:23396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23396) · [yaml.h:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1380) · [Адаптер LMX: document.lm2:23396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23396)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_4fd6a018efd7f0d5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1384 (libyaml: yaml_parser_set_encoding)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1384) · [Адаптер LMX: document.lm2:23396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23396)

- [`document\config\yaml_parser_set_input`](../../docs/core_catalog/bindings/document.lm2#L23379)

  **Форма вызова [`yaml_parser_set_input`](../../docs/core_catalog/bindings/document.lm2#L23379):**

  ```lm2
  document\config\libyaml\yaml_parser_set_input(input_parser input_handler input_data)
  ```

  **Реализация C:** [api.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-326)

  Источник: [yaml.h:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1373) · [Адаптер LMX: document.lm2:23371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23371) · [yaml.h:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1368) · [Адаптер LMX: document.lm2:23371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23371)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_1c3463a2b87c72db).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1373 (libyaml: yaml_parser_set_input)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1373) · [Адаптер LMX: document.lm2:23371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23371)

- [`document\config\yaml_parser_set_input_file`](../../docs/core_catalog/bindings/document.lm2#L23342)

  **Фрагмент исходного примера:**

  ```c
  if (!yaml_emitter_initialize(&emitter))
      goto emitter_error;

  /* Set the parser parameters. */

  yaml_parser_set_input_file(&parser, stdin);

  /* Set the emitter parameters. */

  yaml_emitter_set_output_file(&emitter, stdout);

  yaml_emitter_set_canonical(&emitter, canonical);
  yaml_emitter_set_unicode(&emitter, unicode);
  ```

  Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

  **Форма вызова [`yaml_parser_set_input_file`](../../docs/core_catalog/bindings/document.lm2#L23342):**

  ```lm2
  document\config\libyaml\yaml_parser_set_input_file(input_parser input_file)
  ```

  **Реализация C:** [api.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-309)

  Источник: [yaml.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1361) · [Адаптер LMX: document.lm2:23336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23336) · [example-reformatter.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_4cb66fe9f4078aed).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1361 (libyaml: yaml_parser_set_input_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1361) · [Адаптер LMX: document.lm2:23336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23336)

- [`document\config\yaml_parser_set_input_string`](../../docs/core_catalog/bindings/document.lm2#L23331)

  **Форма вызова [`yaml_parser_set_input_string`](../../docs/core_catalog/bindings/document.lm2#L23331):**

  ```lm2
  document\config\libyaml\yaml_parser_set_input_string(input_parser input_input input_size)
  ```

  **Реализация C:** [api.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-289)

  Источник: [yaml.h:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1347) · [Адаптер LMX: document.lm2:23323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23323) · [yaml.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1342) · [Адаптер LMX: document.lm2:23323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23323)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_a8565292d2ff7967).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1347 (libyaml: yaml_parser_set_input_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1347) · [Адаптер LMX: document.lm2:23323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23323)

<a id="example-capi_1117ef09b39579e4"></a>
### Пример на LMX · `ini_parse_string`

В строке C запишем `[app]` и `[broken` на отдельных строках. Обработчик принимает все корректные записи. Передадим ему контекст приложения.

```lm2
ErrorLine:
    const: @char: text
    document\config\inih\ini_handler: handler
    @: context
    return: int
    run:
        return: document\config\inih\ini_parse_string(text handler context)
```

У второго заголовка отсутствует закрывающая скобка. Разборщик вернёт 2, номер первой ошибочной строки.

[`ini_parse_string`](../../docs/core_catalog/bindings/help/text_hash_extra_inih.ru.md#method-capi_1117ef09b39579e4) · [Исходные данные](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lm2#L57) · [Проверка вызова](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lm2#L72)

**Практические примеры**

- [Прочитать настройки INI и найти ошибочную строку](../../docs/core_catalog/bindings/help/text_hash_extra_inih.ru.md#scenario-more_data_ini_settings)

<a id="purpose-lookup"></a>
## Поиск и преобразование значений

TOML различает поиск по ключу таблицы и по индексу массива. Типизированные запросы проверяют представление значения; наличие ключа и успешное преобразование проверяются отдельно.

| Аргументы | Назначение и использование |
| --- | --- |
| `arr`, `document`, `event`, `tab` | Парсер, emitter, документ или узел конфигурации. TOML arr/tab принадлежат разобранному документу; события и токены YAML имеют собственные операции освобождения. |
| `idx`, `key`, `index`, `anchor` | Имя ключа, индекс массива или идентификатор узла YAML. Mapping связывает ключ и значение, sequence получает очередной item; anchor/tag задают метаданные YAML. |

- [`document\config\toml_array_at`](../../docs/core_catalog/bindings/document.lm2#L23878)

  ... получить array или таблицу по index.

  **Фрагмент исходного примера:**

  ```c

  const int n = toml_array_nelem(curarr);
  for (int i = 0; i < n; i++) {
    printf("%s", i > 0 ? "," : "");

    if (0 != (arr = toml_array_at(curarr, i))) {
      print_array(arr);
      continue;
    }

    if (0 != (tab = toml_table_at(curarr, i))) {
      print_table(tab);
      continue;
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_array_at`](../../docs/core_catalog/bindings/document.lm2#L23878):**

  ```lm2
  document\config\tomlc99\toml_array_at(input_arr input_idx)
  ```

  **Реализация C:** [toml.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1956)

  Источник: [toml.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:23870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23870) · [toml.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:23870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23870)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_9210f89c0c483df3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:103 (tomlc99: toml_array_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:23870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23870)

- [`document\config\toml_array_type`](../../docs/core_catalog/bindings/document.lm2#L24128)

  Для type array 'v'alue верните type значений i:int, d:double, b:bool, s:string, t:time, D:date, T:timestamp, 'm'ixed 0, если неизвестно.

  **Форма вызова [`toml_array_type`](../../docs/core_catalog/bindings/document.lm2#L24128):**

  ```lm2
  document\config\tomlc99\toml_array_type(input_arr)
  ```

  **Реализация C:** [toml.c:1930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1930)

  Источник: [toml.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:24115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24115) · [toml.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:24115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24115)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_637e536d5d965baf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:136 (tomlc99: toml_array_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:24115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24115)

- [`document\config\toml_bool_at`](../../docs/core_catalog/bindings/document.lm2#L23900)

  **Фрагмент исходного примера:**

  ```c
    printf(",\n");
    free(d.u.s);
    continue;
  }

  d = toml_bool_at(curarr, i);
  if (d.ok) {
    prindent();
    printf("%s,\n", d.u.b ? "true" : "false");
    continue;
  }

  d = toml_int_at(curarr, i);
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_bool_at`](../../docs/core_catalog/bindings/document.lm2#L23900):**

  ```lm2
  document\config\tomlc99\toml_bool_at(input_arr input_idx)
  ```

  **Реализация C:** [toml.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2272)

  Источник: [toml.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23893) · [toml_cat.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-246)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_b4e770b49faa2f07).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:98 (tomlc99: toml_bool_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23893)

- [`document\config\toml_double_at`](../../docs/core_catalog/bindings/document.lm2#L23906)

  **Фрагмент исходного примера:**

  ```c
    prindent();
    printf("%" PRId64 ",\n", d.u.i);
    continue;
  }

  d = toml_double_at(curarr, i);
  if (d.ok) {
    prindent();
    printf("%f,\n", d.u.d);
    continue;
  }

  d = toml_timestamp_at(curarr, i);
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_double_at`](../../docs/core_catalog/bindings/document.lm2#L23906):**

  ```lm2
  document\config\tomlc99\toml_double_at(input_arr input_idx)
  ```

  **Реализация C:** [toml.c:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2286)

  Источник: [toml.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23893) · [toml_cat.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-260)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_f21c5d51df147b8d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:100 (tomlc99: toml_double_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23893)

- [`document\config\toml_int_at`](../../docs/core_catalog/bindings/document.lm2#L23912)

  **Фрагмент исходного примера:**

  ```c
    prindent();
    printf("%s,\n", d.u.b ? "true" : "false");
    continue;
  }

  d = toml_int_at(curarr, i);
  if (d.ok) {
    prindent();
    printf("%" PRId64 ",\n", d.u.i);
    continue;
  }

  d = toml_double_at(curarr, i);
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_int_at`](../../docs/core_catalog/bindings/document.lm2#L23912):**

  ```lm2
  document\config\tomlc99\toml_int_at(input_arr input_idx)
  ```

  **Реализация C:** [toml.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2279)

  Источник: [toml.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23893) · [toml_cat.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-253)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_4374b2a1f03ccada).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:99 (tomlc99: toml_int_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23893)

- [`document\config\toml_key_exists`](../../docs/core_catalog/bindings/document.lm2#L23985)

  ... возвращает 1, если ключ существует на вкладке, 0 в противном случае.

  **Форма вызова [`toml_key_exists`](../../docs/core_catalog/bindings/document.lm2#L23985):**

  ```lm2
  document\config\tomlc99\toml_key_exists(input_tab input_key)
  ```

  **Реализация C:** [toml.c:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1880)

  Источник: [toml.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:23977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23977) · [toml.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:23977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23977)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_59e49fa8ca06d773).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:110 (tomlc99: toml_key_exists)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:23977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23977)

- [`document\config\toml_raw_at`](../../docs/core_catalog/bindings/document.lm2#L23936)

  **Фрагмент исходного примера:**

  ```c
  if (0 != (tab = toml_table_at(curarr, i))) {
    print_table(tab);
    continue;
  }

  raw = toml_raw_at(curarr, i);
  if (raw) {
    print_raw(raw);
    continue;
  }

  fflush(stdout);
  fprintf(stderr, "ERROR: unable to decode value in array\n");
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_raw_at`](../../docs/core_catalog/bindings/document.lm2#L23936):**

  ```lm2
  document\config\tomlc99\toml_raw_at(input_arr input_idx)
  ```

  **Реализация C:** [toml.c:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1924)

  Источник: [toml.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:23929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23929) · [toml_json.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-178)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_ac66702396f1ee0a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:167 (tomlc99: toml_raw_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:23929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23929)

  <a id="scenario-data_toml_array"></a>
  **Суммировать массив из TOML**

  Получим массив weights из конфигурации и прочитаем каждое значение как 64-битное целое. Размер массива задаёт границу цикла, а успешное преобразование проверяется для каждого элемента.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  TomlArray:
      return: int
      run:
          []char: weightsKey := "weights\0"
          []char: sourceBytes := "weights = [3, 5, 8]\n\0"
          const: @char: source := @sourceBytes[0]
          @char: configuration := Standard\malloc(Standard\strlen(source) + 1)
          @char: error := Standard\malloc(200)
          Standard\assert(configuration != 0 && error != 0)
          Standard\strcpy(configuration, source)
          @document\config\tomlc99\toml_table_t: root := document\config\toml_parse(configuration, error, 200)
          Standard\assert(root != 0)
          @document\config\tomlc99\toml_array_t: weights := document\config\toml_array_in(root, @weightsKey[0])
          Standard\assert(weights != 0)
          int: count := document\config\toml_array_nelem(weights)
          int64_t: total := 0
          int64_t: value := 0
          int: i := 0
          while: i < count
              Standard\assert(document\config\toml_rtoi(document\config\toml_raw_at(weights, i), @value) = 0)
              total := total + value
              i := i + 1
          Standard\assert(count = 3 && total = 16)
          Standard\assert(count = 3 && total = 16)
          Standard\puts("weights: 3, total: 16")
          document\config\toml_free(root)
          Standard\free(error)
          Standard\free(configuration)
          return: 0
  ```

  Три веса 3, 5 и 8 дают сумму 16. Сам массив принадлежит дереву TOML и освобождается вместе с корнем.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_array.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_array.lm3&lang=ru&ref=main#line-1)

- [`document\config\toml_string_at`](../../docs/core_catalog/bindings/document.lm2#L23919)

  ... получить значения с помощью index.

  **Фрагмент исходного примера:**

  ```c
    prindent();
    printf("},\n");
    continue;
  }

  d = toml_string_at(curarr, i);
  if (d.ok) {
    prindent();
    print_string(d.u.s);
    printf(",\n");
    free(d.u.s);
    continue;
  }
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_string_at`](../../docs/core_catalog/bindings/document.lm2#L23919):**

  ```lm2
  document\config\tomlc99\toml_string_at(input_arr input_idx)
  ```

  **Реализация C:** [toml.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2265)

  Источник: [toml.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23893) · [toml.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23893)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_01b0211771c2d7b3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:97 (tomlc99: toml_string_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23893)

- [`document\config\toml_table_at`](../../docs/core_catalog/bindings/document.lm2#L23889)

  **Фрагмент исходного примера:**

  ```c
  static void print_table_array(toml_array_t *curarr) {
    int i;
    toml_table_t *tab;

    printf("[");
    for (i = 0; 0 != (tab = toml_table_at(curarr, i)); i++) {
      printf("%s", i > 0 ? "," : "");
      print_table(tab);
    }
    printf("]");
  }

  static void print_array(toml_array_t *curarr) {
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_table_at`](../../docs/core_catalog/bindings/document.lm2#L23889):**

  ```lm2
  document\config\tomlc99\toml_table_at(input_arr input_idx)
  ```

  **Реализация C:** [toml.c:1960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1960)

  Источник: [toml.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:23882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23882) · [toml_json.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_84c3a3ce64cc9632).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:104 (tomlc99: toml_table_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:23882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23882)

- [`document\config\toml_timestamp_at`](../../docs/core_catalog/bindings/document.lm2#L23925)

  **Фрагмент исходного примера:**

  ```c
    prindent();
    printf("%f,\n", d.u.d);
    continue;
  }

  d = toml_timestamp_at(curarr, i);
  if (d.ok) {
    prindent();
    print_timestamp(d);
    printf(",\n");
    free(d.u.ts);
    continue;
  }
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_timestamp_at`](../../docs/core_catalog/bindings/document.lm2#L23925):**

  ```lm2
  document\config\tomlc99\toml_timestamp_at(input_arr input_idx)
  ```

  **Реализация C:** [toml.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2293)

  Источник: [toml.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23893) · [toml_cat.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-267)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_c38484a05faf165c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:101 (tomlc99: toml_timestamp_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23893)

- [`document\config\yaml_alias_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23228)

  **Форма вызова [`yaml_alias_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23228):**

  ```lm2
  document\config\libyaml\yaml_alias_event_initialize(input_event input_anchor)
  ```

  **Реализация C:** [api.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-797)

  Источник: [yaml.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-555) · [Адаптер LMX: document.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23221) · [yaml.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23221)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_aa8772a89603b566).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:555 (libyaml: yaml_alias_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-555) · [Адаптер LMX: document.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23221)

- [`document\config\yaml_document_get_node`](../../docs/core_catalog/bindings/document.lm2#L22982)

  **Форма вызова [`yaml_document_get_node`](../../docs/core_catalog/bindings/document.lm2#L22982):**

  ```lm2
  document\config\libyaml\yaml_document_get_node(input_document input_index)
  ```

  **Реализация C:** [api.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1165)

  Источник: [yaml.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-862) · [Адаптер LMX: document.lm2:22975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22975) · [yaml.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-855) · [Адаптер LMX: document.lm2:22975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22975)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_374859ede9aab319).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:862 (libyaml: yaml_document_get_node)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-862) · [Адаптер LMX: document.lm2:22975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22975)

- [`document\config\yaml_document_get_root_node`](../../docs/core_catalog/bindings/document.lm2#L23442)

  **Форма вызова [`yaml_document_get_root_node`](../../docs/core_catalog/bindings/document.lm2#L23442):**

  ```lm2
  document\config\libyaml\yaml_document_get_root_node(input_document)
  ```

  **Реализация C:** [api.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1180)

  Источник: [yaml.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-881) · [Адаптер LMX: document.lm2:23437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23437) · [yaml.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-875) · [Адаптер LMX: document.lm2:23437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23437)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_407a4af8de805eae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:881 (libyaml: yaml_document_get_root_node)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-881) · [Адаптер LMX: document.lm2:23437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23437)

- [`document\config\yaml_get_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L23419)

  **Форма вызова [`yaml_get_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L23419):**

  ```lm2
  document\config\libyaml\yaml_get_max_nest_level()
  ```

  **Реализация C:** [parser.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=ru#line-172)

  Источник: [yaml.h:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1477) · [Адаптер LMX: document.lm2:23414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23414)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_1a91736824a0826b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1477 (libyaml: yaml_get_max_nest_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1477) · [Адаптер LMX: document.lm2:23414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23414)

- [`document\config\yaml_get_version`](../../docs/core_catalog/bindings/document.lm2#L23432)

  **Форма вызова [`yaml_get_version`](../../docs/core_catalog/bindings/document.lm2#L23432):**

  ```lm2
  document\config\libyaml\yaml_get_version(input_major input_minor input_patch)
  ```

  **Реализация C:** [api.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-19)

  Источник: [yaml.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:23424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23424) · [yaml.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-64) · [Адаптер LMX: document.lm2:23424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23424)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_c51473f694120975).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:70 (libyaml: yaml_get_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:23424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23424)

- [`document\config\yaml_get_version_string`](../../docs/core_catalog/bindings/document.lm2#L23411)

  **Форма вызова [`yaml_get_version_string`](../../docs/core_catalog/bindings/document.lm2#L23411):**

  ```lm2
  document\config\libyaml\yaml_get_version_string()
  ```

  <a id="worked-capi_fe32af449fdb6bfb"></a>
  **Пример на LMX · `yaml_get_version_string`**

  Сохраним адрес, возвращённый `yaml_get_version_string`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := document\config\libyaml\yaml_get_version_string()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [api.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-9)

  Источник: [yaml.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:23406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23406)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_fe32af449fdb6bfb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:59 (libyaml: yaml_get_version_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:23406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23406)

<a id="example-capi_1a91736824a0826b"></a>
### Пример на LMX · `yaml_get_max_nest_level`

Оценим, укладывается ли вложенность YAML из 20 уровней в предел, установленный разборщиком.

```lm2
DepthWithinLimit:
    return: int
    run:
        int: limit := document\config\libyaml\yaml_get_max_nest_level()
        return: limit >= 20
```

При стандартном пределе 1000 уровней запас достаточен. Синтаксис документа проверяется отдельно при чтении.

[`yaml_get_max_nest_level`](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_1a91736824a0826b) · [Исходные данные](../../docs/core_catalog/bindings/documents_libyaml.help.lm2#L43) · [Проверка вызова](../../docs/core_catalog/bindings/documents_libyaml.help.lm2#L55)

**Практические примеры**

- [Прочитать последовательность YAML](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#scenario-more_data_yaml_sequence)

<a id="purpose-update"></a>
## Изменение и запись

YAML-документ строят из scalar, sequence и mapping, затем передают средству вывода. Его параметры задают ширину, отступы и форму записи; завершение освобождает связанные объекты.

| Аргументы | Назначение и использование |
| --- | --- |
| `emitter`, `document`, `event`, `token` | Парсер, emitter, документ или узел конфигурации. TOML arr/tab принадлежат разобранному документу; события и токены YAML имеют собственные операции освобождения. |
| `value`, `length`, `output`, `size`, `size_written`, `file`, `handler`, `data` | Scalar-значение с длиной и назначение вывода. Для вывода в память output/size задают буфер, size_written получает число записанных байтов. |
| `style`, `canonical`, `encoding`, `indent`, `width`, `line_break`, `unicode` | Стиль YAML, отступы, ширина, переводы строк и признаки неявных тегов/границ. Эти параметры меняют запись документа, сохраняя заданные значения узлов. |

- [`document\config\toml_set_memutil`](../../docs/core_catalog/bindings/document.lm2#L23805)

  **Форма вызова [`toml_set_memutil`](../../docs/core_catalog/bindings/document.lm2#L23805):**

  ```lm2
  document\config\tomlc99\toml_set_memutil(input_xxmalloc input_xxfree)
  ```

  **Реализация C:** [toml.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-41)

  Источник: [toml.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:23799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23799)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_6addb3a4df304d5a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:158 (tomlc99: toml_set_memutil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:23799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23799)

- [`document\config\yaml_document_add_mapping`](../../docs/core_catalog/bindings/document.lm2#L23044)

  **Форма вызова [`yaml_document_add_mapping`](../../docs/core_catalog/bindings/document.lm2#L23044):**

  ```lm2
  document\config\libyaml\yaml_document_add_mapping(input_document input_tag input_style)
  ```

  **Реализация C:** [api.c:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1290)

  Источник: [yaml.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-931) · [Адаптер LMX: document.lm2:23035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23035) · [yaml.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-923) · [Адаптер LMX: document.lm2:23035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23035)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_d208e0a9f6c2cf40).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:931 (libyaml: yaml_document_add_mapping)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-931) · [Адаптер LMX: document.lm2:23035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23035)

- [`document\config\yaml_document_add_scalar`](../../docs/core_catalog/bindings/document.lm2#L23030)

  **Форма вызова [`yaml_document_add_scalar`](../../docs/core_catalog/bindings/document.lm2#L23030):**

  ```lm2
  document\config\libyaml\yaml_document_add_scalar(input_document input_tag input_value input_length input_style)
  ```

  **Реализация C:** [api.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1195)

  Источник: [yaml.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-898) · [Адаптер LMX: document.lm2:23017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23017) · [yaml.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-888) · [Адаптер LMX: document.lm2:23017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23017)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_75203c21606f8642).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:898 (libyaml: yaml_document_add_scalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-898) · [Адаптер LMX: document.lm2:23017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23017)

- [`document\config\yaml_document_add_sequence`](../../docs/core_catalog/bindings/document.lm2#L23058)

  **Форма вызова [`yaml_document_add_sequence`](../../docs/core_catalog/bindings/document.lm2#L23058):**

  ```lm2
  document\config\libyaml\yaml_document_add_sequence(input_document input_tag input_style)
  ```

  **Реализация C:** [api.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1245)

  Источник: [yaml.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-915) · [Адаптер LMX: document.lm2:23049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23049) · [yaml.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-907) · [Адаптер LMX: document.lm2:23049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23049)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_616ae835c8c7f099).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:915 (libyaml: yaml_document_add_sequence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-915) · [Адаптер LMX: document.lm2:23049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23049)

- [`document\config\yaml_document_delete`](../../docs/core_catalog/bindings/document.lm2#L23450)

  **Форма вызова [`yaml_document_delete`](../../docs/core_catalog/bindings/document.lm2#L23450):**

  ```lm2
  document\config\libyaml\yaml_document_delete(input_document)
  ```

  **Реализация C:** [api.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1123)

  Источник: [yaml.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-847) · [Адаптер LMX: document.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23446) · [yaml.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-843) · [Адаптер LMX: document.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23446)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_2d3a77310999549b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:847 (libyaml: yaml_document_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-847) · [Адаптер LMX: document.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23446)

- [`document\config\yaml_emitter_delete`](../../docs/core_catalog/bindings/document.lm2#L23483)

  **Фрагмент исходного примера:**

  ```c
          if (!yaml_emitter_emit(&emitter, &event))
              goto emitter_error;
      }

      yaml_parser_delete(&parser);
      yaml_emitter_delete(&emitter);

      return 0;

  parser_error:

      /* Display a parser error message. */

  ```

  Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

  **Форма вызова [`yaml_emitter_delete`](../../docs/core_catalog/bindings/document.lm2#L23483):**

  ```lm2
  document\config\libyaml\yaml_emitter_delete(input_emitter)
  ```

  **Реализация C:** [api.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-392)

  Источник: [yaml.h:1833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1833) · [Адаптер LMX: document.lm2:23479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23479) · [example-reformatter.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-107)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_026502298859ccb8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1833 (libyaml: yaml_emitter_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1833) · [Адаптер LMX: document.lm2:23479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23479)

- [`document\config\yaml_emitter_dump`](../../docs/core_catalog/bindings/document.lm2#L23157)

  **Форма вызова [`yaml_emitter_dump`](../../docs/core_catalog/bindings/document.lm2#L23157):**

  ```lm2
  document\config\libyaml\yaml_emitter_dump(input_emitter input_document)
  ```

  **Реализация C:** [dumper.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=ru#line-112)

  Источник: [yaml.h:1999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1999) · [Адаптер LMX: document.lm2:23150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23150) · [yaml.h:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1993) · [Адаптер LMX: document.lm2:23150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23150)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_519ad1ebd882cc1f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1999 (libyaml: yaml_emitter_dump)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1999) · [Адаптер LMX: document.lm2:23150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23150)

- [`document\config\yaml_emitter_set_break`](../../docs/core_catalog/bindings/document.lm2#L23193)

  **Форма вызова [`yaml_emitter_set_break`](../../docs/core_catalog/bindings/document.lm2#L23193):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_break(input_emitter input_line_break)
  ```

  **Реализация C:** [api.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-572)

  Источник: [yaml.h:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1939) · [Адаптер LMX: document.lm2:23187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187) · [yaml.h:1934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1934) · [Адаптер LMX: document.lm2:23187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_47cd6092b191ed54).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1939 (libyaml: yaml_emitter_set_break)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1939) · [Адаптер LMX: document.lm2:23187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187)

- [`document\config\yaml_emitter_set_canonical`](../../docs/core_catalog/bindings/document.lm2#L23089)

  **Фрагмент исходного примера:**

  ```c

  /* Set the emitter parameters. */

  yaml_emitter_set_output_file(&emitter, stdout);

  yaml_emitter_set_canonical(&emitter, canonical);
  yaml_emitter_set_unicode(&emitter, unicode);

  /* The main loop. */

  while (!done)
  {
      /* Get the next event. */
  ```

  Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

  **Форма вызова [`yaml_emitter_set_canonical`](../../docs/core_catalog/bindings/document.lm2#L23089):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_canonical(input_emitter input_canonical)
  ```

  **Реализация C:** [api.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-524)

  Источник: [yaml.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1899) · [Адаптер LMX: document.lm2:23083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23083) · [example-reformatter.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-82)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_0daf0d54090aca0e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1899 (libyaml: yaml_emitter_set_canonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1899) · [Адаптер LMX: document.lm2:23083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23083)

- [`document\config\yaml_emitter_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23204)

  **Форма вызова [`yaml_emitter_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23204):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_encoding(input_emitter input_encoding)
  ```

  **Реализация C:** [api.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-511)

  Источник: [yaml.h:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1888) · [Адаптер LMX: document.lm2:23198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23198) · [yaml.h:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1883) · [Адаптер LMX: document.lm2:23198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23198)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_2f7502fa4e4616bc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1888 (libyaml: yaml_emitter_set_encoding)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1888) · [Адаптер LMX: document.lm2:23198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23198)

- [`document\config\yaml_emitter_set_indent`](../../docs/core_catalog/bindings/document.lm2#L23099)

  **Форма вызова [`yaml_emitter_set_indent`](../../docs/core_catalog/bindings/document.lm2#L23099):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_indent(input_emitter input_indent)
  ```

  **Реализация C:** [api.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-536)

  Источник: [yaml.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1909) · [Адаптер LMX: document.lm2:23093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23093) · [yaml.h:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1904) · [Адаптер LMX: document.lm2:23093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23093)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_3ef51ff19062bd6d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1909 (libyaml: yaml_emitter_set_indent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1909) · [Адаптер LMX: document.lm2:23093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23093)

- [`document\config\yaml_emitter_set_output`](../../docs/core_catalog/bindings/document.lm2#L23182)

  **Форма вызова [`yaml_emitter_set_output`](../../docs/core_catalog/bindings/document.lm2#L23182):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_output(input_emitter input_handler input_data)
  ```

  **Реализация C:** [api.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-495)

  Источник: [yaml.h:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1877) · [Адаптер LMX: document.lm2:23174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23174) · [yaml.h:1872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1872) · [Адаптер LMX: document.lm2:23174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23174)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_a3553ff50ea31b1a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1877 (libyaml: yaml_emitter_set_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1877) · [Адаптер LMX: document.lm2:23174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23174)

- [`document\config\yaml_emitter_set_output_file`](../../docs/core_catalog/bindings/document.lm2#L23130)

  **Фрагмент исходного примера:**

  ```c

  yaml_parser_set_input_file(&parser, stdin);

  /* Set the emitter parameters. */

  yaml_emitter_set_output_file(&emitter, stdout);

  yaml_emitter_set_canonical(&emitter, canonical);
  yaml_emitter_set_unicode(&emitter, unicode);

  /* The main loop. */

  while (!done)
  ```

  Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

  **Форма вызова [`yaml_emitter_set_output_file`](../../docs/core_catalog/bindings/document.lm2#L23130):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_output_file(input_emitter input_file)
  ```

  **Реализация C:** [api.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-478)

  Источник: [yaml.h:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1865) · [Адаптер LMX: document.lm2:23124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23124) · [example-reformatter.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-80)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_298c088b0780f441).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1865 (libyaml: yaml_emitter_set_output_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1865) · [Адаптер LMX: document.lm2:23124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23124)

- [`document\config\yaml_emitter_set_output_string`](../../docs/core_catalog/bindings/document.lm2#L23145)

  **Форма вызова [`yaml_emitter_set_output_string`](../../docs/core_catalog/bindings/document.lm2#L23145):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_output_string(input_emitter input_output input_size input_size_written)
  ```

  **Реализация C:** [api.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-457)

  Источник: [yaml.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1851) · [Адаптер LMX: document.lm2:23135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23135) · [yaml.h:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1843) · [Адаптер LMX: document.lm2:23135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23135)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_b87d3db75bc675f6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1851 (libyaml: yaml_emitter_set_output_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1851) · [Адаптер LMX: document.lm2:23135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23135)

- [`document\config\yaml_emitter_set_unicode`](../../docs/core_catalog/bindings/document.lm2#L23109)

  **Фрагмент исходного примера:**

  ```c
  /* Set the emitter parameters. */

  yaml_emitter_set_output_file(&emitter, stdout);

  yaml_emitter_set_canonical(&emitter, canonical);
  yaml_emitter_set_unicode(&emitter, unicode);

  /* The main loop. */

  while (!done)
  {
      /* Get the next event. */

  ```

  Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

  **Форма вызова [`yaml_emitter_set_unicode`](../../docs/core_catalog/bindings/document.lm2#L23109):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_unicode(input_emitter input_unicode)
  ```

  **Реализация C:** [api.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-560)

  Источник: [yaml.h:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1929) · [Адаптер LMX: document.lm2:23103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23103) · [example-reformatter.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-83)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_d7e71f1a79311bca).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1929 (libyaml: yaml_emitter_set_unicode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1929) · [Адаптер LMX: document.lm2:23103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23103)

- [`document\config\yaml_emitter_set_width`](../../docs/core_catalog/bindings/document.lm2#L23119)

  **Форма вызова [`yaml_emitter_set_width`](../../docs/core_catalog/bindings/document.lm2#L23119):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_width(input_emitter input_width)
  ```

  <a id="worked-capi_f3e7d40768469049"></a>
  **Пример на LMX · `yaml_emitter_set_width`**

  Вызовем `yaml_emitter_set_width` только при изменении настроек.

  ```lm2
  if: settingsChanged
      document\config\libyaml\yaml_emitter_set_width(emitter width)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация C:** [api.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-548)

  Источник: [yaml.h:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1919) · [Адаптер LMX: document.lm2:23113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23113) · [yaml.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1914) · [Адаптер LMX: document.lm2:23113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23113)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_f3e7d40768469049).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1919 (libyaml: yaml_emitter_set_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1919) · [Адаптер LMX: document.lm2:23113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23113)

- [`document\config\yaml_event_delete`](../../docs/core_catalog/bindings/document.lm2#L23511)

  **Форма вызова [`yaml_event_delete`](../../docs/core_catalog/bindings/document.lm2#L23511):**

  ```lm2
  document\config\libyaml\yaml_event_delete(input_event)
  ```

  **Реализация C:** [api.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-985)

  Источник: [yaml.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-657) · [Адаптер LMX: document.lm2:23507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23507) · [yaml.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-653) · [Адаптер LMX: document.lm2:23507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23507)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_5adb1a7fb7cbbba3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:657 (libyaml: yaml_event_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-657) · [Адаптер LMX: document.lm2:23507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23507)

- [`document\config\yaml_set_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L22970)

  **Форма вызова [`yaml_set_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L22970):**

  ```lm2
  document\config\libyaml\yaml_set_max_nest_level(input_max)
  ```

  **Реализация C:** [parser.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=ru#line-179)

  Источник: [yaml.h:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1491) · [Адаптер LMX: document.lm2:22966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22966) · [yaml.h:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1487) · [Адаптер LMX: document.lm2:22966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22966)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_b61e8c0853d4a3dc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1491 (libyaml: yaml_set_max_nest_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1491) · [Адаптер LMX: document.lm2:22966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22966)

- [`document\config\yaml_token_delete`](../../docs/core_catalog/bindings/document.lm2#L23538)

  **Форма вызова [`yaml_token_delete`](../../docs/core_catalog/bindings/document.lm2#L23538):**

  ```lm2
  document\config\libyaml\yaml_token_delete(input_token)
  ```

  **Реализация C:** [api.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-584)

  Источник: [yaml.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-345) · [Адаптер LMX: document.lm2:23534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23534) · [yaml.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-341) · [Адаптер LMX: document.lm2:23534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23534)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_41d5ade9f8a89567).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:345 (libyaml: yaml_token_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-345) · [Адаптер LMX: document.lm2:23534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23534)

<a id="purpose-structure"></a>
## Объекты, массивы и ресурсы

Таблицы и массивы TOML обходят в пределах разобранного документа. В YAML связи между узлами задают элементы sequence и пары mapping; удаление документа освобождает его узлы.

| Аргументы | Назначение и использование |
| --- | --- |
| `event`, `tab`, `arr`, `emitter`, `document` | Парсер, emitter, документ или узел конфигурации. TOML arr/tab принадлежат разобранному документу; события и токены YAML имеют собственные операции освобождения. |
| `key`, `anchor`, `tag`, `keyidx`, `mapping`, `sequence`, `item` | Имя ключа, индекс массива или идентификатор узла YAML. Mapping связывает ключ и значение, sequence получает очередной item; anchor/tag задают метаданные YAML. |
| `value`, `length` | Scalar-значение с длиной и назначение вывода. Для вывода в память output/size задают буфер, size_written получает число записанных байтов. |
| `implicit`, `style`, `encoding`, `plain_implicit`, `quoted_implicit`, `start_implicit`, `end_implicit` | Стиль YAML, отступы, ширина, переводы строк и признаки неявных тегов/границ. Эти параметры меняют запись документа, сохраняя заданные значения узлов. |

- [`document\config\toml_array_in`](../../docs/core_catalog/bindings/document.lm2#L23997)

  .. получить array или таблицу с помощью ключа.

  **Фрагмент исходного примера:**

  ```c
    print_escape_string(key);
    printf("\":");

    if (0 != (raw = toml_raw_in(curtab, key))) {
      print_raw(raw);
    } else if (0 != (arr = toml_array_in(curtab, key))) {
      print_array(arr);
    } else if (0 != (tab = toml_table_in(curtab, key))) {
      print_table(tab);
    } else {
      abort();
    }
  }
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_array_in`](../../docs/core_catalog/bindings/document.lm2#L23997):**

  ```lm2
  document\config\tomlc99\toml_array_in(input_tab input_key)
  ```

  **Реализация C:** [toml.c:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1906)

  Источник: [toml.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:23989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23989) · [toml.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-121) · [Адаптер LMX: document.lm2:23989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23989)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_77e21fd890345d6b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:121 (tomlc99: toml_array_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-121) · [Адаптер LMX: document.lm2:23989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23989)

- [`document\config\toml_array_key`](../../docs/core_catalog/bindings/document.lm2#L24138)

  Вернуть ключ array

  **Форма вызова [`toml_array_key`](../../docs/core_catalog/bindings/document.lm2#L24138):**

  ```lm2
  document\config\tomlc99\toml_array_key(input_arr)
  ```

  <a id="worked-capi_9f74ed88731bde31"></a>
  **Пример на LMX · `toml_array_key`**

  Сохраним адрес, возвращённый `toml_array_key`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := document\config\tomlc99\toml_array_key(arr)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [toml.c:1942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1942)

  Источник: [toml.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:24132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24132) · [toml.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:24132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24132)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_9f74ed88731bde31).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:139 (tomlc99: toml_array_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:24132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24132)

- [`document\config\toml_array_kind`](../../docs/core_catalog/bindings/document.lm2#L24121)

  Возвращает тип array: 't'able, 'a'rray, 'v'alue, 'm'ixed.

  **Фрагмент исходного примера:**

  ```c
    }
    printf("]");
  }

  static void print_array(toml_array_t *curarr) {
    if (toml_array_kind(curarr) == 't') {
      print_table_array(curarr);
      return;
    }

    printf("[");

    const char *raw;
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_array_kind`](../../docs/core_catalog/bindings/document.lm2#L24121):**

  ```lm2
  document\config\tomlc99\toml_array_kind(input_arr)
  ```

  **Реализация C:** [toml.c:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1928)

  Источник: [toml.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:24115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24115) · [toml.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:24115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24115)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_6bac848a8e56de2f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:130 (tomlc99: toml_array_kind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:24115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24115)

- [`document\config\toml_array_nelem`](../../docs/core_catalog/bindings/document.lm2#L24148)

  ... получить размер array.

  **Фрагмент исходного примера:**

  ```c

  const char *raw;
  toml_array_t *arr;
  toml_table_t *tab;

  const int n = toml_array_nelem(curarr);
  for (int i = 0; i < n; i++) {
    printf("%s", i > 0 ? "," : "");

    if (0 != (arr = toml_array_at(curarr, i))) {
      print_array(arr);
      continue;
    }
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_array_nelem`](../../docs/core_catalog/bindings/document.lm2#L24148):**

  ```lm2
  document\config\tomlc99\toml_array_nelem(input_arr)
  ```

  **Реализация C:** [toml.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1940)

  Источник: [toml.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:24142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24142) · [toml.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:24142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24142)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_f17a05b71ce615c8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:95 (tomlc99: toml_array_nelem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:24142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24142)

- [`document\config\toml_bool_in`](../../docs/core_catalog/bindings/document.lm2#L23948)

  **Фрагмент исходного примера:**

  ```c
    printf(",\n");
    free(d.u.s);
    continue;
  }

  d = toml_bool_in(curtab, key);
  if (d.ok) {
    prindent();
    printf("%s = %s,\n", key, d.u.b ? "true" : "false");
    continue;
  }

  d = toml_int_in(curtab, key);
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_bool_in`](../../docs/core_catalog/bindings/document.lm2#L23948):**

  ```lm2
  document\config\tomlc99\toml_bool_in(input_arr input_key)
  ```

  **Реализация C:** [toml.c:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2333)

  Источник: [toml.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23941) · [toml_cat.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-170)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_ea0cd8ac819a0185).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:114 (tomlc99: toml_bool_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23941)

- [`document\config\toml_double_in`](../../docs/core_catalog/bindings/document.lm2#L23954)

  **Фрагмент исходного примера:**

  ```c
    prindent();
    printf("%s = %" PRId64 ",\n", key, d.u.i);
    continue;
  }

  d = toml_double_in(curtab, key);
  if (d.ok) {
    prindent();
    printf("%s = %f,\n", key, d.u.d);
    continue;
  }

  d = toml_timestamp_in(curtab, key);
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_double_in`](../../docs/core_catalog/bindings/document.lm2#L23954):**

  ```lm2
  document\config\tomlc99\toml_double_in(input_arr input_key)
  ```

  **Реализация C:** [toml.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2347)

  Источник: [toml.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23941) · [toml_cat.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_730875c89f027077).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:116 (tomlc99: toml_double_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23941)

- [`document\config\toml_free`](../../docs/core_catalog/bindings/document.lm2#L24192)

  Освободите таблицу, возвращенную function toml_parse() или toml_parse_file(). После вызова этой function любые handle, к которым осуществляется прямой или косвенный доступ через эту вкладку, перестают быть действительными.

  **Фрагмент исходного примера:**

  ```c
    }

    print_table(tab);
    printf("\n");

    toml_free(tab);
  }

  int main(int argc, const char *argv[]) {
    int i;
    if (argc == 1) {
      cat(stdin);
    } else {
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_free`](../../docs/core_catalog/bindings/document.lm2#L24192):**

  ```lm2
  document\config\tomlc99\toml_free(input_tab)
  ```

  **Реализация C:** [toml.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1583)

  Источник: [toml.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-58) · [Адаптер LMX: document.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24186) · [toml.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24186)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_7a6fd6cc0cb8d1f7).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:62 (tomlc99: toml_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24186)

- [`document\config\toml_int_in`](../../docs/core_catalog/bindings/document.lm2#L23960)

  **Фрагмент исходного примера:**

  ```c
    prindent();
    printf("%s = %s,\n", key, d.u.b ? "true" : "false");
    continue;
  }

  d = toml_int_in(curtab, key);
  if (d.ok) {
    prindent();
    printf("%s = %" PRId64 ",\n", key, d.u.i);
    continue;
  }

  d = toml_double_in(curtab, key);
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_int_in`](../../docs/core_catalog/bindings/document.lm2#L23960):**

  ```lm2
  document\config\tomlc99\toml_int_in(input_arr input_key)
  ```

  **Реализация C:** [toml.c:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2340)

  Источник: [toml.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23941) · [toml_cat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-177)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_bb64740d2b42fc09).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:115 (tomlc99: toml_int_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23941)

- [`document\config\toml_key_in`](../../docs/core_catalog/bindings/document.lm2#L24032)

  ... получить ключ в таблице keyidx. Верните 0, если оно выходит за пределы диапазона.

  **Фрагмент исходного примера:**

  ```c
  const char *raw;
  toml_array_t *arr;
  toml_table_t *tab;

  printf("{");
  for (i = 0; 0 != (key = toml_key_in(curtab, i)); i++) {

    printf("%s\"", i > 0 ? "," : "");
    print_escape_string(key);
    printf("\":");

    if (0 != (raw = toml_raw_in(curtab, key))) {
      print_raw(raw);
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_key_in`](../../docs/core_catalog/bindings/document.lm2#L24032):**

  ```lm2
  document\config\tomlc99\toml_key_in(input_tab input_keyidx)
  ```

  **Реализация C:** [toml.c:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1865)

  Источник: [toml.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:24024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24024) · [toml.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:24024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24024)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_013ef6d12a9986db).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:108 (tomlc99: toml_key_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:24024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24024)

- [`document\config\toml_raw_in`](../../docs/core_catalog/bindings/document.lm2#L24019)

  **Фрагмент исходного примера:**

  ```c

  printf("%s\"", i > 0 ? "," : "");
  print_escape_string(key);
  printf("\":");

  if (0 != (raw = toml_raw_in(curtab, key))) {
    print_raw(raw);
  } else if (0 != (arr = toml_array_in(curtab, key))) {
    print_array(arr);
  } else if (0 != (tab = toml_table_in(curtab, key))) {
    print_table(tab);
  } else {
    abort();
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_raw_in`](../../docs/core_catalog/bindings/document.lm2#L24019):**

  ```lm2
  document\config\tomlc99\toml_raw_in(input_tab input_key)
  ```

  **Реализация C:** [toml.c:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1897)

  Источник: [toml.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:24012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24012) · [toml_json.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_84c69666f59c6af0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:166 (tomlc99: toml_raw_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:24012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24012)

- [`document\config\toml_rtob`](../../docs/core_catalog/bindings/document.lm2#L24073)

  Необработанное значение в boolean значение

  **Фрагмент исходного примера:**

  ```c
    print_escape_string(sval);
    printf("\"}");
    free(sval);
  } else if (0 == toml_rtoi(s, &ival)) {
    printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
  } else if (0 == toml_rtob(s, &bval)) {
    printf("{\"type\":\"bool\",\"value\":\"%s\"}", bval ? "true" : "false");
  } else if (0 == toml_rtod_ex(s, &dval, dbuf, sizeof(dbuf))) {
    printf("{\"type\":\"float\",\"value\":\"%s\"}", dbuf);
  } else if (0 == toml_rtots(s, &ts)) {
    char millisec[10];
    if (ts.millisec)
      sprintf(millisec, ".%03d", *ts.millisec);
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_rtob`](../../docs/core_catalog/bindings/document.lm2#L24073):**

  ```lm2
  document\config\tomlc99\toml_rtob(input_s input_ret)
  ```

  **Реализация C:** [toml.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2055)

  Источник: [toml.c:2054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2054) · [toml.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-169) · [Адаптер LMX: document.lm2:24065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24065)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_e50847cc2583c521).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:169 (tomlc99: toml_rtob)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-169) · [Адаптер LMX: document.lm2:24065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24065)

- [`document\config\toml_rtod`](../../docs/core_catalog/bindings/document.lm2#L24044)

  **Форма вызова [`toml_rtod`](../../docs/core_catalog/bindings/document.lm2#L24044):**

  ```lm2
  document\config\tomlc99\toml_rtod(input_s input_ret)
  ```

  **Реализация C:** [toml.c:2205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2205)

  Источник: [toml.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:24037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24037)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_3b2dc3718998dc4e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:171 (tomlc99: toml_rtod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:24037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24037)

- [`document\config\toml_rtod_ex`](../../docs/core_catalog/bindings/document.lm2#L24060)

  **Фрагмент исходного примера:**

  ```c
    free(sval);
  } else if (0 == toml_rtoi(s, &ival)) {
    printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
  } else if (0 == toml_rtob(s, &bval)) {
    printf("{\"type\":\"bool\",\"value\":\"%s\"}", bval ? "true" : "false");
  } else if (0 == toml_rtod_ex(s, &dval, dbuf, sizeof(dbuf))) {
    printf("{\"type\":\"float\",\"value\":\"%s\"}", dbuf);
  } else if (0 == toml_rtots(s, &ts)) {
    char millisec[10];
    if (ts.millisec)
      sprintf(millisec, ".%03d", *ts.millisec);
    else
      millisec[0] = 0;
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_rtod_ex`](../../docs/core_catalog/bindings/document.lm2#L24060):**

  ```lm2
  document\config\tomlc99\toml_rtod_ex(input_s input_ret input_buf input_buflen)
  ```

  **Реализация C:** [toml.c:2146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2146)

  Источник: [toml.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:24049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24049) · [toml_json.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_8568099e3eb2b62c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:172 (tomlc99: toml_rtod_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:24049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24049)

- [`document\config\toml_rtoi`](../../docs/core_catalog/bindings/document.lm2#L24086)

  Необработанное значение до integer

  **Фрагмент исходного примера:**

  ```c
  if (0 == toml_rtos(s, &sval)) {
    printf("{\"type\":\"string\",\"value\":\"");
    print_escape_string(sval);
    printf("\"}");
    free(sval);
  } else if (0 == toml_rtoi(s, &ival)) {
    printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
  } else if (0 == toml_rtob(s, &bval)) {
    printf("{\"type\":\"bool\",\"value\":\"%s\"}", bval ? "true" : "false");
  } else if (0 == toml_rtod_ex(s, &dval, dbuf, sizeof(dbuf))) {
    printf("{\"type\":\"float\",\"value\":\"%s\"}", dbuf);
  } else if (0 == toml_rtots(s, &ts)) {
    char millisec[10];
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_rtoi`](../../docs/core_catalog/bindings/document.lm2#L24086):**

  ```lm2
  document\config\tomlc99\toml_rtoi(input_s input_ret)
  ```

  **Реализация C:** [toml.c:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2073)

  Источник: [toml.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2072) · [toml.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:24078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24078)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_aa4ef7b1d4a1edb2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:170 (tomlc99: toml_rtoi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:24078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24078)

- [`document\config\toml_rtos`](../../docs/core_catalog/bindings/document.lm2#L24098)

  **Фрагмент исходного примера:**

  ```c
  int bval;
  double dval;
  toml_timestamp_t ts;
  char dbuf[100];

  if (0 == toml_rtos(s, &sval)) {
    printf("{\"type\":\"string\",\"value\":\"");
    print_escape_string(sval);
    printf("\"}");
    free(sval);
  } else if (0 == toml_rtoi(s, &ival)) {
    printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
  } else if (0 == toml_rtob(s, &bval)) {
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_rtos`](../../docs/core_catalog/bindings/document.lm2#L24098):**

  ```lm2
  document\config\tomlc99\toml_rtos(input_s input_ret)
  ```

  **Реализация C:** [toml.c:2210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2210)

  Источник: [toml.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:24091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24091) · [toml_json.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_67f34b1f9c2c77e8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:168 (tomlc99: toml_rtos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:24091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24091)

  <a id="scenario-data_toml_owned_string"></a>
  **Получить самостоятельную строку из TOML**

  Преобразуем записанную в TOML строку с последовательностью \n в строку с настоящим переводом строки. toml_rtos создаёт отдельный буфер, поэтому полученное значение можно сохранить после удаления дерева конфигурации.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  TomlOwnedString:
      return: int
      run:
          []char: titleKey := "title\0"
          []char: sourceBytes := "title = \"Line\\nTwo\"\n\0"
          const: @char: source := @sourceBytes[0]
          @char: configuration := Standard\malloc(Standard\strlen(source) + 1)
          @char: error := Standard\malloc(200)
          @char: title := 0
          Standard\assert(configuration != 0 && error != 0)
          Standard\strcpy(configuration, source)
          @document\config\tomlc99\toml_table_t: root := document\config\toml_parse(configuration, error, 200)
          Standard\assert(root != 0)
          Standard\assert(document\config\toml_rtos(document\config\toml_raw_in(root, @titleKey[0]), @title) = 0)
          Standard\assert(title != 0)
          document\config\toml_free(root)
          Standard\free(error)
          Standard\free(configuration)
          Standard\assert(Standard\strcmp(title, "Line\nTwo") = 0)
          Standard\assert(Standard\strlen(title) = 8)
          Standard\puts("title bytes: 8")
          Standard\free(title)
          return: 0
  ```

  После освобождения дерева строка по-прежнему содержит Line, перевод строки и Two — всего 8 байт. Её собственный буфер освобождаем последним.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_owned_string.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_owned_string.lm3&lang=ru&ref=main#line-1)

- [`document\config\toml_rtots`](../../docs/core_catalog/bindings/document.lm2#L24110)

  **Фрагмент исходного примера:**

  ```c
    printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
  } else if (0 == toml_rtob(s, &bval)) {
    printf("{\"type\":\"bool\",\"value\":\"%s\"}", bval ? "true" : "false");
  } else if (0 == toml_rtod_ex(s, &dval, dbuf, sizeof(dbuf))) {
    printf("{\"type\":\"float\",\"value\":\"%s\"}", dbuf);
  } else if (0 == toml_rtots(s, &ts)) {
    char millisec[10];
    if (ts.millisec)
      sprintf(millisec, ".%03d", *ts.millisec);
    else
      millisec[0] = 0;
    if (ts.year && ts.hour) {
      printf("{\"type\":\"%s\",\"value\":\"%04d-%02d-%02dT%02d:%02d:%02d%"
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_rtots`](../../docs/core_catalog/bindings/document.lm2#L24110):**

  ```lm2
  document\config\tomlc99\toml_rtots(input_s input_ret)
  ```

  **Реализация C:** [toml.c:1966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1966)

  Источник: [toml.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24103) · [toml_json.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-87)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_27222b4a885694a1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:173 (tomlc99: toml_rtots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24103)

- [`document\config\toml_string_in`](../../docs/core_catalog/bindings/document.lm2#L23967)

  ... получить значения с помощью ключа.

  **Фрагмент исходного примера:**

  ```c
    printf("},\n");
    stacktop--;
    continue;
  }

  d = toml_string_in(curtab, key);
  if (d.ok) {
    prindent();
    printf("%s = ", key);
    print_string(d.u.s);
    printf(",\n");
    free(d.u.s);
    continue;
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_string_in`](../../docs/core_catalog/bindings/document.lm2#L23967):**

  ```lm2
  document\config\tomlc99\toml_string_in(input_arr input_key)
  ```

  **Реализация C:** [toml.c:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2323)

  Источник: [toml.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23941) · [toml.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-112) · [Адаптер LMX: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23941)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_0094f31730766ec6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:112 (tomlc99: toml_string_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-112) · [Адаптер LMX: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23941)

- [`document\config\toml_table_in`](../../docs/core_catalog/bindings/document.lm2#L24008)

  **Фрагмент исходного примера:**

  ```c

      if (0 != (raw = toml_raw_in(curtab, key))) {
        print_raw(raw);
      } else if (0 != (arr = toml_array_in(curtab, key))) {
        print_array(arr);
      } else if (0 != (tab = toml_table_in(curtab, key))) {
        print_table(tab);
      } else {
        abort();
      }
    }
    printf("}");
  }
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_table_in`](../../docs/core_catalog/bindings/document.lm2#L24008):**

  ```lm2
  document\config\tomlc99\toml_table_in(input_tab input_key)
  ```

  **Реализация C:** [toml.c:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1915)

  Источник: [toml.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-123) · [Адаптер LMX: document.lm2:24001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24001) · [toml_json.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-131)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_75f98c4e30a945af).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:123 (tomlc99: toml_table_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-123) · [Адаптер LMX: document.lm2:24001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24001)

  <a id="scenario-data_toml_server"></a>
  **Прочитать настройки вложенной таблицы TOML**

  Разберём секцию server и отдельно преобразуем её значения в целое число и логический признак. Проверка преобразования отличает корректное значение от отсутствующего поля или неверного типа.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  TomlServer:
      return: int
      run:
          []char: sectionName := "server\0"
          []char: portKey := "port\0"
          []char: enabledKey := "enabled\0"
          []char: sourceBytes := "[server]\nport = 8080\nenabled = true\n\0"
          const: @char: source := @sourceBytes[0]
          @char: configuration := Standard\malloc(Standard\strlen(source) + 1)
          @char: error := Standard\malloc(200)
          Standard\assert(configuration != 0 && error != 0)
          Standard\strcpy(configuration, source)
          @document\config\tomlc99\toml_table_t: root := document\config\toml_parse(configuration, error, 200)
          Standard\assert(root != 0)
          @document\config\tomlc99\toml_table_t: server := document\config\toml_table_in(root, @sectionName[0])
          Standard\assert(server != 0)
          int64_t: port := 0
          int: enabled := 0
          Standard\assert(document\config\toml_rtoi(document\config\toml_raw_in(server, @portKey[0]), @port) = 0)
          Standard\assert(document\config\toml_rtob(document\config\toml_raw_in(server, @enabledKey[0]), @enabled) = 0)
          Standard\assert(port = 8080 && enabled = 1)
          Standard\assert(port = 8080 && enabled = 1)
          Standard\puts("server port: 8080, enabled: 1")
          document\config\toml_free(root)
          Standard\free(error)
          Standard\free(configuration)
          return: 0
  ```

  Порт равен 8080, enabled включён. После чтения настроек освобождаем дерево конфигурации и рабочие буферы.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_server.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_server.lm3&lang=ru&ref=main#line-1)

- [`document\config\toml_table_key`](../../docs/core_catalog/bindings/document.lm2#L24159)

  Вернуть ключ таблицы

  **Форма вызова [`toml_table_key`](../../docs/core_catalog/bindings/document.lm2#L24159):**

  ```lm2
  document\config\tomlc99\toml_table_key(input_tab)
  ```

  **Реализация C:** [toml.c:1952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1952)

  Источник: [toml.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24153) · [toml.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24153)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_1161bfb9f7724054).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:151 (tomlc99: toml_table_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24153)

- [`document\config\toml_table_narr`](../../docs/core_catalog/bindings/document.lm2#L24169)

  Возвращает количество array в таблице

  **Форма вызова [`toml_table_narr`](../../docs/core_catalog/bindings/document.lm2#L24169):**

  ```lm2
  document\config\tomlc99\toml_table_narr(input_tab)
  ```

  **Реализация C:** [toml.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1948)

  Источник: [toml.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24163) · [toml.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24163)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_68b9cbed05e47c9a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:145 (tomlc99: toml_table_narr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24163)

- [`document\config\toml_table_nkval`](../../docs/core_catalog/bindings/document.lm2#L24175)

  Вернуть количество значений ключа в таблице

  **Форма вызова [`toml_table_nkval`](../../docs/core_catalog/bindings/document.lm2#L24175):**

  ```lm2
  document\config\tomlc99\toml_table_nkval(input_tab)
  ```

  **Реализация C:** [toml.c:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1946)

  Источник: [toml.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24163) · [toml.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24163)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_378a55c6d3ed52a8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:142 (tomlc99: toml_table_nkval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24163)

- [`document\config\toml_table_ntab`](../../docs/core_catalog/bindings/document.lm2#L24181)

  Возвращает количество подтаблиц в таблице

  **Форма вызова [`toml_table_ntab`](../../docs/core_catalog/bindings/document.lm2#L24181):**

  ```lm2
  document\config\tomlc99\toml_table_ntab(input_tab)
  ```

  **Реализация C:** [toml.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1950)

  Источник: [toml.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24163) · [toml.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24163)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_0eade40fe32480b6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:148 (tomlc99: toml_table_ntab)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24163)

- [`document\config\toml_timestamp_in`](../../docs/core_catalog/bindings/document.lm2#L23973)

  **Фрагмент исходного примера:**

  ```c
    prindent();
    printf("%s = %f,\n", key, d.u.d);
    continue;
  }

  d = toml_timestamp_in(curtab, key);
  if (d.ok) {
    prindent();
    printf("%s = ", key);
    print_timestamp(d);
    printf(",\n");
    free(d.u.ts);
    continue;
  ```

  Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

  **Форма вызова [`toml_timestamp_in`](../../docs/core_catalog/bindings/document.lm2#L23973):**

  ```lm2
  document\config\tomlc99\toml_timestamp_in(input_arr input_key)
  ```

  **Реализация C:** [toml.c:2354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2354)

  Источник: [toml.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23941) · [toml_cat.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-191)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_17a10be1d9259004).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:118 (tomlc99: toml_timestamp_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23941)

- [`document\config\toml_ucs_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L23834)

  Преобразуйте код UCS char  в код utf8 и верните его в buf. Возвращает #byte, использованных в buf для кодирования char или -1 в случае ошибки.

  **Форма вызова [`toml_ucs_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L23834):**

  ```lm2
  document\config\tomlc99\toml_ucs_to_utf8(input_code input_buf)
  ```

  **Реализация C:** [toml.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-198)

  Источник: [toml.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-193) · [toml.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-157) · [Адаптер LMX: document.lm2:23825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23825)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_47901208b90c119c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:157 (tomlc99: toml_ucs_to_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-157) · [Адаптер LMX: document.lm2:23825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23825)

- [`document\config\toml_utf8_to_ucs`](../../docs/core_catalog/bindings/document.lm2#L23820)

  Преобразуйте char в utf8 в UCS и сохраните его в *ret. Возвращает количество использованных byte или -1 в случае сбоя.

  **Форма вызова [`toml_utf8_to_ucs`](../../docs/core_catalog/bindings/document.lm2#L23820):**

  ```lm2
  document\config\tomlc99\toml_utf8_to_ucs(input_orig input_len input_ret)
  ```

  **Реализация C:** [toml.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-97)

  Источник: [toml.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-93) · [toml.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:23810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23810)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_d2ce916e8e035c7e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Исходник C: toml.h:156 (tomlc99: toml_utf8_to_ucs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:23810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23810)

- [`document\config\yaml_document_append_mapping_pair`](../../docs/core_catalog/bindings/document.lm2#L23012)

  **Форма вызова [`yaml_document_append_mapping_pair`](../../docs/core_catalog/bindings/document.lm2#L23012):**

  ```lm2
  document\config\libyaml\yaml_document_append_mapping_pair(input_document input_mapping input_key input_value)
  ```

  **Реализация C:** [api.c:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1363)

  Источник: [yaml.h:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-960) · [Адаптер LMX: document.lm2:23001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23001) · [yaml.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-951) · [Адаптер LMX: document.lm2:23001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23001)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_e8549628be11afe1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:960 (libyaml: yaml_document_append_mapping_pair)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-960) · [Адаптер LMX: document.lm2:23001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23001)

- [`document\config\yaml_document_append_sequence_item`](../../docs/core_catalog/bindings/document.lm2#L22996)

  **Форма вызова [`yaml_document_append_sequence_item`](../../docs/core_catalog/bindings/document.lm2#L22996):**

  ```lm2
  document\config\libyaml\yaml_document_append_sequence_item(input_document input_sequence input_item)
  ```

  **Реализация C:** [api.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1335)

  Источник: [yaml.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-945) · [Адаптер LMX: document.lm2:22987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22987) · [yaml.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-937) · [Адаптер LMX: document.lm2:22987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22987)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_f828f9735d289732).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:945 (libyaml: yaml_document_append_sequence_item)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-945) · [Адаптер LMX: document.lm2:22987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22987)

- [`document\config\yaml_document_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23216)

  **Форма вызова [`yaml_document_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23216):**

  ```lm2
  document\config\libyaml\yaml_document_end_event_initialize(input_event input_implicit)
  ```

  **Реализация C:** [api.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-781)

  Источник: [yaml.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-543) · [Адаптер LMX: document.lm2:23209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23209) · [yaml.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:23209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23209)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_e4b0bb01db806874).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:543 (libyaml: yaml_document_end_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-543) · [Адаптер LMX: document.lm2:23209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23209)

- [`document\config\yaml_document_initialize`](../../docs/core_catalog/bindings/document.lm2#L23078)

  **Форма вызова [`yaml_document_initialize`](../../docs/core_catalog/bindings/document.lm2#L23078):**

  ```lm2
  document\config\libyaml\yaml_document_initialize(input_document input_version_directive input_tag_directives_start input_tag_directives_end input_start_implicit input_end_implicit)
  ```

  **Реализация C:** [api.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1036)

  Источник: [yaml.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-834) · [Адаптер LMX: document.lm2:23063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23063) · [yaml.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-818) · [Адаптер LMX: document.lm2:23063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23063)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_2bdee284069d4a92).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:834 (libyaml: yaml_document_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-834) · [Адаптер LMX: document.lm2:23063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23063)

- [`document\config\yaml_document_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23306)

  **Форма вызова [`yaml_document_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23306):**

  ```lm2
  document\config\libyaml\yaml_document_start_event_initialize(input_event input_version_directive input_tag_directives_start input_tag_directives_end input_implicit)
  ```

  **Реализация C:** [api.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-702)

  Источник: [yaml.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:23293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23293) · [yaml.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-510) · [Адаптер LMX: document.lm2:23293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23293)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_34a292517f1964a0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:524 (libyaml: yaml_document_start_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:23293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23293)

- [`document\config\yaml_emitter_close`](../../docs/core_catalog/bindings/document.lm2#L23460)

  **Форма вызова [`yaml_emitter_close`](../../docs/core_catalog/bindings/document.lm2#L23460):**

  ```lm2
  document\config\libyaml\yaml_emitter_close(input_emitter)
  ```

  **Реализация C:** [dumper.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=ru#line-86)

  Источник: [yaml.h:1982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1982) · [Адаптер LMX: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455) · [yaml.h:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1976) · [Адаптер LMX: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_1470938906b3d461).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1982 (libyaml: yaml_emitter_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1982) · [Адаптер LMX: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455)

- [`document\config\yaml_emitter_emit`](../../docs/core_catalog/bindings/document.lm2#L23169)

  **Фрагмент исходного примера:**

  ```c
          done = 1;
      }

      /* Emit the event. */

      if (!yaml_emitter_emit(&emitter, &event))
          goto emitter_error;
  }

  yaml_parser_delete(&parser);
  yaml_emitter_delete(&emitter);

  return 0;
  ```

  Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

  **Форма вызова [`yaml_emitter_emit`](../../docs/core_catalog/bindings/document.lm2#L23169):**

  ```lm2
  document\config\libyaml\yaml_emitter_emit(input_emitter input_event)
  ```

  **Реализация C:** [emitter.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Femitter.c&lang=ru#line-281)

  Источник: [yaml.h:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1956) · [Адаптер LMX: document.lm2:23162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23162) · [example-reformatter.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_db07db0376b5f832).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1956 (libyaml: yaml_emitter_emit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1956) · [Адаптер LMX: document.lm2:23162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23162)

- [`document\config\yaml_emitter_flush`](../../docs/core_catalog/bindings/document.lm2#L23465)

  **Форма вызова [`yaml_emitter_flush`](../../docs/core_catalog/bindings/document.lm2#L23465):**

  ```lm2
  document\config\libyaml\yaml_emitter_flush(input_emitter)
  ```

  **Реализация C:** [writer.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fwriter.c&lang=ru#line-32)

  Источник: [yaml.h:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-2010) · [Адаптер LMX: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455) · [yaml.h:2004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-2004) · [Адаптер LMX: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_b31cc29627ac10a0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:2010 (libyaml: yaml_emitter_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-2010) · [Адаптер LMX: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455)

- [`document\config\yaml_emitter_initialize`](../../docs/core_catalog/bindings/document.lm2#L23470)

  **Фрагмент исходного примера:**

  ```c
  /* Initialize the parser and emitter objects. */

  if (!yaml_parser_initialize(&parser))
      goto parser_error;

  if (!yaml_emitter_initialize(&emitter))
      goto emitter_error;

  /* Set the parser parameters. */

  yaml_parser_set_input_file(&parser, stdin);

  /* Set the emitter parameters. */
  ```

  Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

  **Форма вызова [`yaml_emitter_initialize`](../../docs/core_catalog/bindings/document.lm2#L23470):**

  ```lm2
  document\config\libyaml\yaml_emitter_initialize(input_emitter)
  ```

  **Реализация C:** [api.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-355)

  Источник: [yaml.h:1824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1824) · [Адаптер LMX: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455) · [example-reformatter.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-71)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_146a6e56f19d81ea).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1824 (libyaml: yaml_emitter_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1824) · [Адаптер LMX: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455)

- [`document\config\yaml_emitter_open`](../../docs/core_catalog/bindings/document.lm2#L23475)

  **Форма вызова [`yaml_emitter_open`](../../docs/core_catalog/bindings/document.lm2#L23475):**

  ```lm2
  document\config\libyaml\yaml_emitter_open(input_emitter)
  ```

  **Реализация C:** [dumper.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=ru#line-62)

  Источник: [yaml.h:1969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1969) · [Адаптер LMX: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455) · [yaml.h:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1963) · [Адаптер LMX: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_dfee24bf8ae67038).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1969 (libyaml: yaml_emitter_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1969) · [Адаптер LMX: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455)

- [`document\config\yaml_mapping_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23493)

  **Форма вызова [`yaml_mapping_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23493):**

  ```lm2
  document\config\libyaml\yaml_mapping_end_event_initialize(input_event)
  ```

  **Реализация C:** [api.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-969)

  Источник: [yaml.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-648) · [Адаптер LMX: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488) · [yaml.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-642) · [Адаптер LMX: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_bafafde262dd29cf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:648 (libyaml: yaml_mapping_end_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-648) · [Адаптер LMX: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488)

- [`document\config\yaml_mapping_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23264)

  **Форма вызова [`yaml_mapping_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23264):**

  ```lm2
  document\config\libyaml\yaml_mapping_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
  ```

  **Реализация C:** [api.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-930)

  Источник: [yaml.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-635) · [Адаптер LMX: document.lm2:23251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23251) · [yaml.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-626) · [Адаптер LMX: document.lm2:23251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23251)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_eab280842ec8bc29).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:635 (libyaml: yaml_mapping_start_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-635) · [Адаптер LMX: document.lm2:23251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23251)

- [`document\config\yaml_scalar_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23288)

  **Форма вызова [`yaml_scalar_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23288):**

  ```lm2
  document\config\libyaml\yaml_scalar_event_initialize(input_event input_anchor input_tag input_value input_length input_plain_implicit input_quoted_implicit input_style)
  ```

  **Реализация C:** [api.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-821)

  Источник: [yaml.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-580) · [Адаптер LMX: document.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23269) · [yaml.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-566) · [Адаптер LMX: document.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23269)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_9349c36760223bc5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:580 (libyaml: yaml_scalar_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-580) · [Адаптер LMX: document.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23269)

- [`document\config\yaml_sequence_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23498)

  **Форма вызова [`yaml_sequence_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23498):**

  ```lm2
  document\config\libyaml\yaml_sequence_end_event_initialize(input_event)
  ```

  **Реализация C:** [api.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-914)

  Источник: [yaml.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-616) · [Адаптер LMX: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488) · [yaml.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-610) · [Адаптер LMX: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_88cb000880398ea7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:616 (libyaml: yaml_sequence_end_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-616) · [Адаптер LMX: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488)

- [`document\config\yaml_sequence_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23246)

  **Форма вызова [`yaml_sequence_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23246):**

  ```lm2
  document\config\libyaml\yaml_sequence_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
  ```

  **Реализация C:** [api.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-875)

  Источник: [yaml.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-603) · [Адаптер LMX: document.lm2:23233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23233) · [yaml.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-594) · [Адаптер LMX: document.lm2:23233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23233)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_d7175f78dfe9b20f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:603 (libyaml: yaml_sequence_start_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-603) · [Адаптер LMX: document.lm2:23233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23233)

- [`document\config\yaml_stream_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23503)

  **Форма вызова [`yaml_stream_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23503):**

  ```lm2
  document\config\libyaml\yaml_stream_end_event_initialize(input_event)
  ```

  **Реализация C:** [api.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-686)

  Источник: [yaml.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-502) · [Адаптер LMX: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488) · [yaml.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_f94ec5d9acb59493).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:502 (libyaml: yaml_stream_end_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-502) · [Адаптер LMX: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488)

- [`document\config\yaml_stream_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23318)

  **Форма вызова [`yaml_stream_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23318):**

  ```lm2
  document\config\libyaml\yaml_stream_start_event_initialize(input_event input_encoding)
  ```

  **Реализация C:** [api.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-669)

  Источник: [yaml.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-490) · [Адаптер LMX: document.lm2:23311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23311) · [yaml.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-484) · [Адаптер LMX: document.lm2:23311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23311)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_388ac85491bb65b4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:490 (libyaml: yaml_stream_start_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-490) · [Адаптер LMX: document.lm2:23311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23311)

<a id="example-capi_f17a05b71ce615c8"></a>
### Пример на LMX · `toml_array_nelem`

Прочитаем TOML с записью `values = [1, 2, 3]`. Получим массив через `toml_array_in` и сохраним корневую таблицу на время чтения.

```lm2
ValuesCount:
    const: @document\config\tomlc99\toml_array_t: values
    return: int
    run:
        return: document\config\tomlc99\toml_array_nelem(values)
```

Длина массива равна 3, поэтому доступны индексы 0, 1 и 2. После работы с массивом освободите таблицу через `toml_free`.

[`toml_array_nelem`](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_f17a05b71ce615c8) · [Исходные данные](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2#L60)

**Практические примеры**

- [Суммировать массив из TOML](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#scenario-data_toml_array)
- [Получить самостоятельную строку из TOML](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#scenario-data_toml_owned_string)
- [Прочитать настройки вложенной таблицы TOML](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#scenario-data_toml_server)
