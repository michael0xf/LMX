# Конфигурационные форматы

Конфигурационные форматы — библиотеки gb, inih, LibYAML и tomlc99.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.config`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L22701) | Память, строки, контейнеры, файлы и системные службы. |
| LibYAML | [Справка](../../docs/core_catalog/bindings/documents_libyaml.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L22888) | Сканирование, разбор и вывод YAML с явным временем жизни парсера, средства вывода и событий. |
| tomlc99 | [Справка](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L23707) | Разбор конфигурационных таблиц TOML и чтение типизированных значений. |
| inih | [Справка](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/text_hash_extra_inih.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L22767) | Разбор INI с синхронным обработчиком записей и указанием первой некорректной строки. |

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

- [`document.config\ini_error_string`](../../docs/core_catalog/bindings/document.lm2#L22710)

  **Форма вызова [`gb_ini_error_string`](../../docs/core_catalog/bindings/document.lm2#L22710):**

  ```lm2
  document.config\gb\ini_error_string(input_err)
  ```

  **Реализация в заголовке:** [gb_ini.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-245) · [LMX adapter: document.lm2:22705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22705)

  Источник: [gb_ini.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-245) · [LMX adapter: document.lm2:22705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22705)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f7a5b65cecd0b080).

  <a id="reading-method-capi_f7a5b65cecd0b080"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.config\ini_parse`](../../docs/core_catalog/bindings/document.lm2#L22724)

  **Форма вызова [`gb_ini_parse`](../../docs/core_catalog/bindings/document.lm2#L22724):**

  ```lm2
  document.config\gb\ini_parse(input_filename input_handler_func input_data)
  ```

  **Реализация в заголовке:** [gb_ini.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-333) · [LMX adapter: document.lm2:22715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22715)

  Источник: [gb_ini.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-242) · [LMX adapter: document.lm2:22715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22715)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1c8fd6913e4e8f25).

  <a id="reading-method-capi_1c8fd6913e4e8f25"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.config\ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22738)

  **Форма вызова [`gb_ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22738):**

  ```lm2
  document.config\gb\ini_parse_file(input_file input_handler_func input_data)
  ```

  **Реализация в заголовке:** [gb_ini.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-347) · [LMX adapter: document.lm2:22729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22729)

  Источник: [gb_ini.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-243) · [LMX adapter: document.lm2:22729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22729)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_475832fbac434872).

  <a id="reading-method-capi_475832fbac434872"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`document.config\inih\ini_parse`](../../docs/core_catalog/bindings/document.lm2#L22784)

  Разобрать файл в стиле INI. Может содержать [разделы], пары имя=значение (пробелы удалены) и комментарии, начинающиеся с ';' (точка с запятой). Раздел имеет вид "", если пара имя=значение анализируется перед любым заголовком раздела. Пары имя:значение также поддерживаются в качестве уступки configparser Python.

  **Форма вызова [`ini_parse`](../../docs/core_catalog/bindings/document.lm2#L22784):**

  ```lm2
  document.config\inih\ini_parse(input_filename input_handler input_user)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для каждой проанализированной пары имя=значение вызовите function-обработчик с заданным pointer пользователя, а также разделом, именем и значением (данные действительны только на время вызова обработчика). Обработчик должен возвращать ненулевое значение в случае успеха и ноль в случае ошибки.

  Возвращает 0 в случае успеха, номер строки первой ошибки в случае ошибки синтаксического анализа (не останавливается при первой ошибке), -1 в случае ошибки открытия файла, -2 в случае ошибки memory allocation (только когда INI_USE_STACK равен нулю) или -3 в случае ошибки чтения файла.

  См. документацию в заголовочном файле.

  </details>

  **Реализация C:** [ini.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-280)

  Источник: [ini.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-279) · [ini.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-69) · [LMX adapter: document.lm2:22771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22771)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_inih.ru.md#method-capi_a7d97347b980a1f3).

  <a id="reading-method-capi_a7d97347b980a1f3"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\inih\ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22855)

  То же, что ini_parse(), но вместо имени файла принимает FILE*. Это не закрывает файл после его завершения — это должен сделать вызывающий объект.

  **Форма вызова [`ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22855):**

  ```lm2
  document.config\inih\ini_parse_file(input_file input_handler input_user)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. документацию в заголовочном файле.

  </details>

  **Реализация C:** [ini.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-273)

  Источник: [ini.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-272) · [ini.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-84) · [LMX adapter: document.lm2:22843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22843)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_inih.ru.md#method-capi_9a260b6f922c351c).

  <a id="reading-method-capi_9a260b6f922c351c"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\ini_parse_stream`](../../docs/core_catalog/bindings/document.lm2#L22838)

  То же, что ini_parse(), но вместо имени файла принимает function pointer ini_reader. Используется для реализации пользовательского или строкового ввода-вывода (см. также ini_parse_string).

  **Форма вызова [`ini_parse_stream`](../../docs/core_catalog/bindings/document.lm2#L22838):**

  ```lm2
  document.config\inih\ini_parse_stream(input_reader input_stream input_handler input_user)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. документацию в заголовочном файле.

  </details>

  **Реализация C:** [ini.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-95)

  Источник: [ini.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-94) · [ini.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-88) · [LMX adapter: document.lm2:22824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22824)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_inih.ru.md#method-capi_40fc52218d9c1768).

  <a id="reading-method-capi_40fc52218d9c1768"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\ini_parse_string`](../../docs/core_catalog/bindings/document.lm2#L22800)

  То же, что ini_parse(), но вместо файла принимает string с нулевым завершением и данными INI. Полезно для анализа данных INI из сетевого socket или тех, которые уже находятся в memory.

  **Форма вызова [`ini_parse_string`](../../docs/core_catalog/bindings/document.lm2#L22800):**

  ```lm2
  document.config\inih\ini_parse_string(input_string input_handler input_user)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. документацию в заголовочном файле.

  </details>

  **Реализация C:** [ini.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-321)

  Источник: [ini.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-320) · [ini.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-94) · [LMX adapter: document.lm2:22788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22788)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_inih.ru.md#method-capi_1117ef09b39579e4).

  <a id="reading-method-capi_1117ef09b39579e4"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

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
          text_hash_extra_inih.Settings: settings
          standard.memset(@settings, 0, sizeof(settings))
          standard.assert(document.config\ini_parse_string("[sensor]\nname=north\nrate=42\n", text_hash_extra_inih.settingsCallback(), @settings) = 0)
          standard.assert(settings\rate = 42 && standard.strcmp(@(settings\name[0]), "north") = 0 && settings\fields = 2)
          standard.assert(document.config\ini_parse_string("[sensor]\ninvalid\n", text_hash_extra_inih.settingsCallback(), @settings) = 2)
          standard.puts("INI sensor north: rate 42; invalid line 2")
          return: 0
  ```

  Проверим имя north, частоту 42 и два принятых поля. Во втором документе строка без знака равенства возвращает номер ошибочной строки 2.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ini_settings.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ini_settings.lm3&lang=ru&ref=main#line-1)

- [`document.config\ini_parse_string_length`](../../docs/core_catalog/bindings/document.lm2#L22819)

  То же, что ini_parse_string(), но принимает string и ее длину, исключая strlen(). Полезно для анализа данных INI из сетевого socket или тех, которые уже находятся в memory, или для взаимодействия с C++ std::string_view.

  **Форма вызова [`ini_parse_string_length`](../../docs/core_catalog/bindings/document.lm2#L22819):**

  ```lm2
  document.config\inih\ini_parse_string_length(input_string input_length input_handler input_user)
  ```

  <a id="worked-capi_9e33c6ee265ffd85"></a>
  **Пример на LMX · `ini_parse_string_length`**

  Буфер содержит текст INI известной длины. Передадим обработчику пары имён и значений и сохраним номер первой ошибочной строки.

  ```lm2
  int:
      status := document.config\inih\ini_parse_string_length(source byteCount handler context)
      errorLine := 0
  if: status > 0
      errorLine := status
  ```

  Успешный разбор возвращает 0. Положительный код указывает строку с ошибкой. Отрицательный код описывает сбой самого чтения или обработки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. документацию в заголовочном файле.

  </details>

  **Реализация C:** [ini.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-326)

  Источник: [ini.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-325) · [ini.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-99) · [LMX adapter: document.lm2:22805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22805)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_inih.ru.md#method-capi_9e33c6ee265ffd85).

  <a id="reading-method-capi_9e33c6ee265ffd85"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_parse`](../../docs/core_catalog/bindings/document.lm2#L23776)

  Разберите string, содержащую полную конфигурацию. Вернуть таблицу в случае успеха или 0 в противном случае. Вызывающий должен после использования toml_free(возвращаемое значение).

  **Форма вызова [`toml_parse`](../../docs/core_catalog/bindings/document.lm2#L23776):**

  ```lm2
  document.config\tomlc99\toml_parse(input_conf input_errbuf input_errbufsz)
  ```

  **Реализация C:** [toml.c:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1402)

  Источник: [toml.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-51) · [LMX adapter: document.lm2:23766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23766) · [toml.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-55) · [LMX adapter: document.lm2:23766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23766)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_e9da4580c34079bf).

  <a id="reading-method-capi_e9da4580c34079bf"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L23761)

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

  **Форма вызова [`toml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L23761):**

  ```lm2
  document.config\tomlc99\toml_parse_file(input_fp input_errbuf input_errbufsz)
  ```

  **Реализация C:** [toml.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1480)

  Источник: [toml.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-46) · [LMX adapter: document.lm2:23751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23751) · [toml.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-49) · [LMX adapter: document.lm2:23751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23751)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_a7e2c8a4373ace87).

  <a id="reading-method-capi_a7e2c8a4373ace87"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_parser_delete`](../../docs/core_catalog/bindings/document.lm2#L23440)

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

  **Форма вызова [`yaml_parser_delete`](../../docs/core_catalog/bindings/document.lm2#L23440):**

  ```lm2
  document.config\libyaml\yaml_parser_delete(input_parser)
  ```

  **Реализация C:** [api.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-220)

  Источник: [yaml.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1332) · [LMX adapter: document.lm2:23436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23436) · [example-reformatter.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-106)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_ff77ab45a161a1e3).

  <a id="reading-method-capi_ff77ab45a161a1e3"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_parser_initialize`](../../docs/core_catalog/bindings/document.lm2#L23432)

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

  **Форма вызова [`yaml_parser_initialize`](../../docs/core_catalog/bindings/document.lm2#L23432):**

  ```lm2
  document.config\libyaml\yaml_parser_initialize(input_parser)
  ```

  **Реализация C:** [api.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-177)

  Источник: [yaml.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1323) · [LMX adapter: document.lm2:23427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23427) · [example-reformatter.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-68)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_0b9aafe4da5a38ce).

  <a id="reading-method-capi_0b9aafe4da5a38ce"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_parser_load`](../../docs/core_catalog/bindings/document.lm2#L23267)

  **Форма вызова [`yaml_parser_load`](../../docs/core_catalog/bindings/document.lm2#L23267):**

  ```lm2
  document.config\libyaml\yaml_parser_load(input_parser input_document)
  ```

  **Реализация C:** [loader.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Floader.c&lang=ru#line-87)

  Источник: [yaml.h:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1457) · [LMX adapter: document.lm2:23260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23260) · [yaml.h:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1451) · [LMX adapter: document.lm2:23260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23260)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_123d0afba056685c).

  <a id="reading-method-capi_123d0afba056685c"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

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
          input :[]char "- red\n- blue\n\0"
          parser :document.config\libyaml\yaml_parser_t
          yamlDocument :document.config\libyaml\yaml_document_t
          standard.assert(document.config\yaml_parser_initialize(@parser))
          document.config\yaml_parser_set_input_string(@parser, (cast: (const: @uchar) @input[0]), 13)
          standard.assert(document.config\yaml_parser_load(@parser, @yamlDocument))
          root :@document.config\libyaml\yaml_node_t document.config\yaml_document_get_root_node(@yamlDocument)
          standard.assert(root != 0 && root\type = documents_libyaml.YAML_SEQUENCE_NODE())
          standard.assert(documents_libyaml.sequenceLength(root) = 2)
          @document.config\libyaml\yaml_node_t:
              first := document.config\yaml_document_get_node(@yamlDocument, root\data\sequence\items\start[0])
              second := document.config\yaml_document_get_node(@yamlDocument, root\data\sequence\items\start[1])
          standard.assert(first\type = documents_libyaml.YAML_SCALAR_NODE() && second\type = documents_libyaml.YAML_SCALAR_NODE())
          standard.assert(standard.strcmp((cast: (const: @char) first\data\scalar\value), "red") = 0)
          standard.assert(standard.strcmp((cast: (const: @char) second\data\scalar\value), "blue") = 0)
          document.config\yaml_document_delete(@yamlDocument)
          document.config\yaml_parser_delete(@parser)
          standard.puts("YAML colors: red, blue")
          return: 0
  ```

  Проверим два элемента и строки red и blue. Сначала удалим документ, владеющий узлами, затем состояние парсера.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_yaml_sequence.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_yaml_sequence.lm3&lang=ru&ref=main#line-1)

- [`document.config\yaml_parser_parse`](../../docs/core_catalog/bindings/document.lm2#L23279)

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

  **Форма вызова [`yaml_parser_parse`](../../docs/core_catalog/bindings/document.lm2#L23279):**

  ```lm2
  document.config\libyaml\yaml_parser_parse(input_parser input_event)
  ```

  **Реализация C:** [parser.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=ru#line-189)

  Источник: [yaml.h:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1432) · [LMX adapter: document.lm2:23272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23272) · [example-reformatter.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_3c71e56ca4bb5cc4).

  <a id="reading-method-capi_3c71e56ca4bb5cc4"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_parser_scan`](../../docs/core_catalog/bindings/document.lm2#L23304)

  **Форма вызова [`yaml_parser_scan`](../../docs/core_catalog/bindings/document.lm2#L23304):**

  ```lm2
  document.config\libyaml\yaml_parser_scan(input_parser input_token)
  ```

  **Реализация C:** [scanner.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fscanner.c&lang=ru#line-749)

  Источник: [yaml.h:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1408) · [LMX adapter: document.lm2:23297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23297) · [yaml.h:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1401) · [LMX adapter: document.lm2:23297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23297)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_1d61867547553cc2).

  <a id="reading-method-capi_1d61867547553cc2"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_parser_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23315)

  **Форма вызова [`yaml_parser_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23315):**

  ```lm2
  document.config\libyaml\yaml_parser_set_encoding(input_parser input_encoding)
  ```

  **Реализация C:** [api.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-342)

  Источник: [yaml.h:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1384) · [LMX adapter: document.lm2:23309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23309) · [yaml.h:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1380) · [LMX adapter: document.lm2:23309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23309)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_4fd6a018efd7f0d5).

  <a id="reading-method-capi_4fd6a018efd7f0d5"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_parser_set_input`](../../docs/core_catalog/bindings/document.lm2#L23292)

  **Форма вызова [`yaml_parser_set_input`](../../docs/core_catalog/bindings/document.lm2#L23292):**

  ```lm2
  document.config\libyaml\yaml_parser_set_input(input_parser input_handler input_data)
  ```

  **Реализация C:** [api.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-326)

  Источник: [yaml.h:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1373) · [LMX adapter: document.lm2:23284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23284) · [yaml.h:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1368) · [LMX adapter: document.lm2:23284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23284)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_1c3463a2b87c72db).

  <a id="reading-method-capi_1c3463a2b87c72db"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_parser_set_input_file`](../../docs/core_catalog/bindings/document.lm2#L23255)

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

  **Форма вызова [`yaml_parser_set_input_file`](../../docs/core_catalog/bindings/document.lm2#L23255):**

  ```lm2
  document.config\libyaml\yaml_parser_set_input_file(input_parser input_file)
  ```

  **Реализация C:** [api.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-309)

  Источник: [yaml.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1361) · [LMX adapter: document.lm2:23249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23249) · [example-reformatter.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_4cb66fe9f4078aed).

  <a id="reading-method-capi_4cb66fe9f4078aed"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_parser_set_input_string`](../../docs/core_catalog/bindings/document.lm2#L23244)

  **Форма вызова [`yaml_parser_set_input_string`](../../docs/core_catalog/bindings/document.lm2#L23244):**

  ```lm2
  document.config\libyaml\yaml_parser_set_input_string(input_parser input_input input_size)
  ```

  **Реализация C:** [api.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-289)

  Источник: [yaml.h:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1347) · [LMX adapter: document.lm2:23236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23236) · [yaml.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1342) · [LMX adapter: document.lm2:23236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23236)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_a8565292d2ff7967).

  <a id="reading-method-capi_a8565292d2ff7967"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

<a id="example-capi_1117ef09b39579e4"></a>
### Пример на LMX · `ini_parse_string`

В строке C запишем `[app]` и `[broken` на отдельных строках. Обработчик принимает все корректные записи. Передадим ему контекст приложения.

```lm2
ErrorLine:
    const: text :@char
    handler :document.config\inih\ini_handler
    context :@
    return: int
    run:
        return: document.config\inih\ini_parse_string(text handler context)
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

- [`document.config\toml_array_at`](../../docs/core_catalog/bindings/document.lm2#L23789)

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

  **Форма вызова [`toml_array_at`](../../docs/core_catalog/bindings/document.lm2#L23789):**

  ```lm2
  document.config\tomlc99\toml_array_at(input_arr input_idx)
  ```

  **Реализация C:** [toml.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1956)

  Источник: [toml.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-102) · [LMX adapter: document.lm2:23781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23781) · [toml.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-103) · [LMX adapter: document.lm2:23781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23781)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_9210f89c0c483df3).

  <a id="reading-method-capi_9210f89c0c483df3"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_array_type`](../../docs/core_catalog/bindings/document.lm2#L24039)

  Для type array 'v'alue верните type значений i:int, d:double, b:bool, s:string, t:time, D:date, T:timestamp, 'm'ixed 0, если неизвестно.

  **Форма вызова [`toml_array_type`](../../docs/core_catalog/bindings/document.lm2#L24039):**

  ```lm2
  document.config\tomlc99\toml_array_type(input_arr)
  ```

  **Реализация C:** [toml.c:1930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1930)

  Источник: [toml.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-132) · [LMX adapter: document.lm2:24026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24026) · [toml.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-136) · [LMX adapter: document.lm2:24026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24026)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_637e536d5d965baf).

  <a id="reading-method-capi_637e536d5d965baf"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_bool_at`](../../docs/core_catalog/bindings/document.lm2#L23811)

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

  **Форма вызова [`toml_bool_at`](../../docs/core_catalog/bindings/document.lm2#L23811):**

  ```lm2
  document.config\tomlc99\toml_bool_at(input_arr input_idx)
  ```

  **Реализация C:** [toml.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2272)

  Источник: [toml.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-98) · [LMX adapter: document.lm2:23804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23804) · [toml_cat.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-246)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_b4e770b49faa2f07).

  <a id="reading-method-capi_b4e770b49faa2f07"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_double_at`](../../docs/core_catalog/bindings/document.lm2#L23817)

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

  **Форма вызова [`toml_double_at`](../../docs/core_catalog/bindings/document.lm2#L23817):**

  ```lm2
  document.config\tomlc99\toml_double_at(input_arr input_idx)
  ```

  **Реализация C:** [toml.c:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2286)

  Источник: [toml.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-100) · [LMX adapter: document.lm2:23804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23804) · [toml_cat.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-260)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_f21c5d51df147b8d).

  <a id="reading-method-capi_f21c5d51df147b8d"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_int_at`](../../docs/core_catalog/bindings/document.lm2#L23823)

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

  **Форма вызова [`toml_int_at`](../../docs/core_catalog/bindings/document.lm2#L23823):**

  ```lm2
  document.config\tomlc99\toml_int_at(input_arr input_idx)
  ```

  **Реализация C:** [toml.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2279)

  Источник: [toml.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-99) · [LMX adapter: document.lm2:23804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23804) · [toml_cat.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-253)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_4374b2a1f03ccada).

  <a id="reading-method-capi_4374b2a1f03ccada"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_key_exists`](../../docs/core_catalog/bindings/document.lm2#L23896)

  ... возвращает 1, если ключ существует на вкладке, 0 в противном случае.

  **Форма вызова [`toml_key_exists`](../../docs/core_catalog/bindings/document.lm2#L23896):**

  ```lm2
  document.config\tomlc99\toml_key_exists(input_tab input_key)
  ```

  <a id="worked-capi_59e49fa8ca06d773"></a>
  **Пример на LMX · `toml_key_exists`**

  Фрагмент разбирает `retries = 3` и спрашивает, есть ли key retries.

  ```lm2
  sourceBytes :[]char "retries = 3\n\0"
  error :[200]char
  settings :@document.config\tomlc99\toml_table_t document.config\tomlc99\toml_parse(@sourceBytes[0] @error[0] 200)
  keyName :[]char "retries\0"
  document.config\tomlc99\toml_key_exists(settings @keyName[0])
  ```

  Наличие key не сообщает его type или допустимость значения. Это первый вопрос перед выбором default, значения по умолчанию.

  **Реализация C:** [toml.c:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1880)

  Источник: [toml.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-109) · [LMX adapter: document.lm2:23888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23888) · [toml.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-110) · [LMX adapter: document.lm2:23888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23888)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_59e49fa8ca06d773).

  <a id="reading-method-capi_59e49fa8ca06d773"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_raw_at`](../../docs/core_catalog/bindings/document.lm2#L23847)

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

  **Форма вызова [`toml_raw_at`](../../docs/core_catalog/bindings/document.lm2#L23847):**

  ```lm2
  document.config\tomlc99\toml_raw_at(input_arr input_idx)
  ```

  **Реализация C:** [toml.c:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1924)

  Источник: [toml.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-167) · [LMX adapter: document.lm2:23840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23840) · [toml_json.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-178)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_ac66702396f1ee0a).

  <a id="reading-method-capi_ac66702396f1ee0a"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

  <a id="scenario-data_toml_array"></a>
  **Суммировать массив из TOML**

  Получим массив weights из конфигурации и прочитаем каждое значение как 64-битное целое. Размер массива задаёт границу цикла, а успешное преобразование проверяется для каждого элемента.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  TomlArray:
      return: int
      run:
          []char:
              weightsKey := "weights\0"
              sourceBytes := "weights = [3, 5, 8]\n\0"
          const: source :@char @sourceBytes[0]
          @char:
              configuration := standard.malloc(standard.strlen(source) + 1)
              error := standard.malloc(200)
          standard.assert(configuration != 0 && error != 0)
          standard.strcpy(configuration, source)
          root :@document.config\tomlc99\toml_table_t document.config\toml_parse(configuration, error, 200)
          standard.assert(root != 0)
          weights :@document.config\tomlc99\toml_array_t document.config\toml_array_in(root, @weightsKey[0])
          standard.assert(weights != 0)
          count :int document.config\toml_array_nelem(weights)
          int64_t:
              total := 0
              value := 0
          i :int 0
          while: i < count
              standard.assert(document.config\toml_rtoi(document.config\toml_raw_at(weights, i), @value) = 0)
              total := total + value
              i := i + 1
          standard.assert(count = 3 && total = 16)
          standard.assert(count = 3 && total = 16)
          standard.puts("weights: 3, total: 16")
          document.config\toml_free(root)
          standard.free(error)
          standard.free(configuration)
          return: 0
  ```

  Три веса 3, 5 и 8 дают сумму 16. Сам массив принадлежит дереву TOML и освобождается вместе с корнем.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_array.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_array.lm3&lang=ru&ref=main#line-1)

- [`document.config\toml_string_at`](../../docs/core_catalog/bindings/document.lm2#L23830)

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

  **Форма вызова [`toml_string_at`](../../docs/core_catalog/bindings/document.lm2#L23830):**

  ```lm2
  document.config\tomlc99\toml_string_at(input_arr input_idx)
  ```

  **Реализация C:** [toml.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2265)

  Источник: [toml.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-96) · [LMX adapter: document.lm2:23804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23804) · [toml.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-97) · [LMX adapter: document.lm2:23804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23804)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_01b0211771c2d7b3).

  <a id="reading-method-capi_01b0211771c2d7b3"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_table_at`](../../docs/core_catalog/bindings/document.lm2#L23800)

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

  **Форма вызова [`toml_table_at`](../../docs/core_catalog/bindings/document.lm2#L23800):**

  ```lm2
  document.config\tomlc99\toml_table_at(input_arr input_idx)
  ```

  **Реализация C:** [toml.c:1960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1960)

  Источник: [toml.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-104) · [LMX adapter: document.lm2:23793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23793) · [toml_json.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_84c3a3ce64cc9632).

  <a id="reading-method-capi_84c3a3ce64cc9632"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_timestamp_at`](../../docs/core_catalog/bindings/document.lm2#L23836)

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

  **Форма вызова [`toml_timestamp_at`](../../docs/core_catalog/bindings/document.lm2#L23836):**

  ```lm2
  document.config\tomlc99\toml_timestamp_at(input_arr input_idx)
  ```

  **Реализация C:** [toml.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2293)

  Источник: [toml.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-101) · [LMX adapter: document.lm2:23804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23804) · [toml_cat.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-267)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_c38484a05faf165c).

  <a id="reading-method-capi_c38484a05faf165c"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_alias_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23148)

  **Форма вызова [`yaml_alias_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23148):**

  ```lm2
  document.config\libyaml\yaml_alias_event_initialize(input_event input_anchor)
  ```

  **Реализация C:** [api.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-797)

  Источник: [yaml.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-555) · [LMX adapter: document.lm2:23141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23141) · [yaml.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-549) · [LMX adapter: document.lm2:23141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23141)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_aa8772a89603b566).

  <a id="reading-method-capi_aa8772a89603b566"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_document_get_node`](../../docs/core_catalog/bindings/document.lm2#L22908)

  **Форма вызова [`yaml_document_get_node`](../../docs/core_catalog/bindings/document.lm2#L22908):**

  ```lm2
  document.config\libyaml\yaml_document_get_node(input_document input_index)
  ```

  **Реализация C:** [api.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1165)

  Источник: [yaml.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-862) · [LMX adapter: document.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22901) · [yaml.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-855) · [LMX adapter: document.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22901)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_374859ede9aab319).

  <a id="reading-method-capi_374859ede9aab319"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_document_get_root_node`](../../docs/core_catalog/bindings/document.lm2#L23353)

  **Форма вызова [`yaml_document_get_root_node`](../../docs/core_catalog/bindings/document.lm2#L23353):**

  ```lm2
  document.config\libyaml\yaml_document_get_root_node(input_document)
  ```

  **Реализация C:** [api.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1180)

  Источник: [yaml.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-881) · [LMX adapter: document.lm2:23348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23348) · [yaml.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-875) · [LMX adapter: document.lm2:23348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23348)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_407a4af8de805eae).

  <a id="reading-method-capi_407a4af8de805eae"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_get_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L23332)

  **Форма вызова [`yaml_get_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L23332):**

  ```lm2
  document.config\libyaml\yaml_get_max_nest_level()
  ```

  **Реализация C:** [parser.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=ru#line-172)

  Источник: [yaml.h:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1477) · [LMX adapter: document.lm2:23327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23327)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_1a91736824a0826b).

  <a id="reading-method-capi_1a91736824a0826b"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_get_version`](../../docs/core_catalog/bindings/document.lm2#L23343)

  **Форма вызова [`yaml_get_version`](../../docs/core_catalog/bindings/document.lm2#L23343):**

  ```lm2
  document.config\libyaml\yaml_get_version(input_major input_minor input_patch)
  ```

  **Реализация C:** [api.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-19)

  Источник: [yaml.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-70) · [LMX adapter: document.lm2:23337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23337) · [yaml.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-64) · [LMX adapter: document.lm2:23337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23337)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_c51473f694120975).

  <a id="reading-method-capi_c51473f694120975"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_get_version_string`](../../docs/core_catalog/bindings/document.lm2#L23324)

  **Форма вызова [`yaml_get_version_string`](../../docs/core_catalog/bindings/document.lm2#L23324):**

  ```lm2
  document.config\libyaml\yaml_get_version_string()
  ```

  <a id="worked-capi_fe32af449fdb6bfb"></a>
  **Пример на LMX · `yaml_get_version_string`**

  Сохраним адрес, возвращённый `yaml_get_version_string`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char document.config\libyaml\yaml_get_version_string()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [api.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-9)

  Источник: [yaml.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-59) · [LMX adapter: document.lm2:23319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23319)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_fe32af449fdb6bfb).

  <a id="reading-method-capi_fe32af449fdb6bfb"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

<a id="example-capi_1a91736824a0826b"></a>
### Пример на LMX · `yaml_get_max_nest_level`

Оценим, укладывается ли вложенность YAML из 20 уровней в предел, установленный разборщиком.

```lm2
DepthWithinLimit:
    return: int
    run:
        limit :int document.config\libyaml\yaml_get_max_nest_level()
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

- [`document.config\toml_set_memutil`](../../docs/core_catalog/bindings/document.lm2#L23717)

  **Форма вызова [`toml_set_memutil`](../../docs/core_catalog/bindings/document.lm2#L23717):**

  ```lm2
  document.config\tomlc99\toml_set_memutil(input_xxmalloc input_xxfree)
  ```

  **Реализация C:** [toml.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-41)

  Источник: [toml.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-158) · [LMX adapter: document.lm2:23711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23711)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_6addb3a4df304d5a).

  <a id="reading-method-capi_6addb3a4df304d5a"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_document_add_mapping`](../../docs/core_catalog/bindings/document.lm2#L22966)

  **Форма вызова [`yaml_document_add_mapping`](../../docs/core_catalog/bindings/document.lm2#L22966):**

  ```lm2
  document.config\libyaml\yaml_document_add_mapping(input_document input_tag input_style)
  ```

  **Реализация C:** [api.c:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1290)

  Источник: [yaml.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-931) · [LMX adapter: document.lm2:22957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22957) · [yaml.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-923) · [LMX adapter: document.lm2:22957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22957)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_d208e0a9f6c2cf40).

  <a id="reading-method-capi_d208e0a9f6c2cf40"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_document_add_scalar`](../../docs/core_catalog/bindings/document.lm2#L22952)

  **Форма вызова [`yaml_document_add_scalar`](../../docs/core_catalog/bindings/document.lm2#L22952):**

  ```lm2
  document.config\libyaml\yaml_document_add_scalar(input_document input_tag input_value input_length input_style)
  ```

  **Реализация C:** [api.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1195)

  Источник: [yaml.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-898) · [LMX adapter: document.lm2:22940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22940) · [yaml.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-888) · [LMX adapter: document.lm2:22940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22940)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_75203c21606f8642).

  <a id="reading-method-capi_75203c21606f8642"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_document_add_sequence`](../../docs/core_catalog/bindings/document.lm2#L22980)

  **Форма вызова [`yaml_document_add_sequence`](../../docs/core_catalog/bindings/document.lm2#L22980):**

  ```lm2
  document.config\libyaml\yaml_document_add_sequence(input_document input_tag input_style)
  ```

  **Реализация C:** [api.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1245)

  Источник: [yaml.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-915) · [LMX adapter: document.lm2:22971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22971) · [yaml.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-907) · [LMX adapter: document.lm2:22971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22971)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_616ae835c8c7f099).

  <a id="reading-method-capi_616ae835c8c7f099"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_document_delete`](../../docs/core_catalog/bindings/document.lm2#L23361)

  **Форма вызова [`yaml_document_delete`](../../docs/core_catalog/bindings/document.lm2#L23361):**

  ```lm2
  document.config\libyaml\yaml_document_delete(input_document)
  ```

  **Реализация C:** [api.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1123)

  Источник: [yaml.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-847) · [LMX adapter: document.lm2:23357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23357) · [yaml.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-843) · [LMX adapter: document.lm2:23357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23357)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_2d3a77310999549b).

  <a id="reading-method-capi_2d3a77310999549b"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_emitter_delete`](../../docs/core_catalog/bindings/document.lm2#L23394)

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

  **Форма вызова [`yaml_emitter_delete`](../../docs/core_catalog/bindings/document.lm2#L23394):**

  ```lm2
  document.config\libyaml\yaml_emitter_delete(input_emitter)
  ```

  **Реализация C:** [api.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-392)

  Источник: [yaml.h:1833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1833) · [LMX adapter: document.lm2:23390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23390) · [example-reformatter.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-107)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_026502298859ccb8).

  <a id="reading-method-capi_026502298859ccb8"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_emitter_dump`](../../docs/core_catalog/bindings/document.lm2#L23077)

  **Форма вызова [`yaml_emitter_dump`](../../docs/core_catalog/bindings/document.lm2#L23077):**

  ```lm2
  document.config\libyaml\yaml_emitter_dump(input_emitter input_document)
  ```

  **Реализация C:** [dumper.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=ru#line-112)

  Источник: [yaml.h:1999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1999) · [LMX adapter: document.lm2:23070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23070) · [yaml.h:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1993) · [LMX adapter: document.lm2:23070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23070)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_519ad1ebd882cc1f).

  <a id="reading-method-capi_519ad1ebd882cc1f"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_emitter_set_break`](../../docs/core_catalog/bindings/document.lm2#L23113)

  **Форма вызова [`yaml_emitter_set_break`](../../docs/core_catalog/bindings/document.lm2#L23113):**

  ```lm2
  document.config\libyaml\yaml_emitter_set_break(input_emitter input_line_break)
  ```

  **Реализация C:** [api.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-572)

  Источник: [yaml.h:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1939) · [LMX adapter: document.lm2:23107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23107) · [yaml.h:1934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1934) · [LMX adapter: document.lm2:23107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23107)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_47cd6092b191ed54).

  <a id="reading-method-capi_47cd6092b191ed54"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_emitter_set_canonical`](../../docs/core_catalog/bindings/document.lm2#L23009)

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

  **Форма вызова [`yaml_emitter_set_canonical`](../../docs/core_catalog/bindings/document.lm2#L23009):**

  ```lm2
  document.config\libyaml\yaml_emitter_set_canonical(input_emitter input_canonical)
  ```

  **Реализация C:** [api.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-524)

  Источник: [yaml.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1899) · [LMX adapter: document.lm2:23003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23003) · [example-reformatter.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-82)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_0daf0d54090aca0e).

  <a id="reading-method-capi_0daf0d54090aca0e"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_emitter_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23124)

  **Форма вызова [`yaml_emitter_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23124):**

  ```lm2
  document.config\libyaml\yaml_emitter_set_encoding(input_emitter input_encoding)
  ```

  **Реализация C:** [api.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-511)

  Источник: [yaml.h:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1888) · [LMX adapter: document.lm2:23118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23118) · [yaml.h:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1883) · [LMX adapter: document.lm2:23118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23118)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_2f7502fa4e4616bc).

  <a id="reading-method-capi_2f7502fa4e4616bc"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_emitter_set_indent`](../../docs/core_catalog/bindings/document.lm2#L23019)

  **Форма вызова [`yaml_emitter_set_indent`](../../docs/core_catalog/bindings/document.lm2#L23019):**

  ```lm2
  document.config\libyaml\yaml_emitter_set_indent(input_emitter input_indent)
  ```

  **Реализация C:** [api.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-536)

  Источник: [yaml.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1909) · [LMX adapter: document.lm2:23013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23013) · [yaml.h:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1904) · [LMX adapter: document.lm2:23013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23013)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_3ef51ff19062bd6d).

  <a id="reading-method-capi_3ef51ff19062bd6d"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_emitter_set_output`](../../docs/core_catalog/bindings/document.lm2#L23102)

  **Форма вызова [`yaml_emitter_set_output`](../../docs/core_catalog/bindings/document.lm2#L23102):**

  ```lm2
  document.config\libyaml\yaml_emitter_set_output(input_emitter input_handler input_data)
  ```

  **Реализация C:** [api.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-495)

  Источник: [yaml.h:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1877) · [LMX adapter: document.lm2:23094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23094) · [yaml.h:1872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1872) · [LMX adapter: document.lm2:23094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23094)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_a3553ff50ea31b1a).

  <a id="reading-method-capi_a3553ff50ea31b1a"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_emitter_set_output_file`](../../docs/core_catalog/bindings/document.lm2#L23050)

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

  **Форма вызова [`yaml_emitter_set_output_file`](../../docs/core_catalog/bindings/document.lm2#L23050):**

  ```lm2
  document.config\libyaml\yaml_emitter_set_output_file(input_emitter input_file)
  ```

  **Реализация C:** [api.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-478)

  Источник: [yaml.h:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1865) · [LMX adapter: document.lm2:23044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23044) · [example-reformatter.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-80)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_298c088b0780f441).

  <a id="reading-method-capi_298c088b0780f441"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_emitter_set_output_string`](../../docs/core_catalog/bindings/document.lm2#L23065)

  **Форма вызова [`yaml_emitter_set_output_string`](../../docs/core_catalog/bindings/document.lm2#L23065):**

  ```lm2
  document.config\libyaml\yaml_emitter_set_output_string(input_emitter input_output input_size input_size_written)
  ```

  **Реализация C:** [api.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-457)

  Источник: [yaml.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1851) · [LMX adapter: document.lm2:23055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23055) · [yaml.h:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1843) · [LMX adapter: document.lm2:23055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23055)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_b87d3db75bc675f6).

  <a id="reading-method-capi_b87d3db75bc675f6"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_emitter_set_unicode`](../../docs/core_catalog/bindings/document.lm2#L23029)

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

  **Форма вызова [`yaml_emitter_set_unicode`](../../docs/core_catalog/bindings/document.lm2#L23029):**

  ```lm2
  document.config\libyaml\yaml_emitter_set_unicode(input_emitter input_unicode)
  ```

  **Реализация C:** [api.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-560)

  Источник: [yaml.h:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1929) · [LMX adapter: document.lm2:23023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23023) · [example-reformatter.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-83)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_d7e71f1a79311bca).

  <a id="reading-method-capi_d7e71f1a79311bca"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_emitter_set_width`](../../docs/core_catalog/bindings/document.lm2#L23039)

  **Форма вызова [`yaml_emitter_set_width`](../../docs/core_catalog/bindings/document.lm2#L23039):**

  ```lm2
  document.config\libyaml\yaml_emitter_set_width(input_emitter input_width)
  ```

  <a id="worked-capi_f3e7d40768469049"></a>
  **Пример на LMX · `yaml_emitter_set_width`**

  Вызовем `yaml_emitter_set_width` только при изменении настроек.

  ```lm2
  if: settingsChanged
      document.config\libyaml\yaml_emitter_set_width(emitter width)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация C:** [api.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-548)

  Источник: [yaml.h:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1919) · [LMX adapter: document.lm2:23033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23033) · [yaml.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1914) · [LMX adapter: document.lm2:23033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23033)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_f3e7d40768469049).

  <a id="reading-method-capi_f3e7d40768469049"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_event_delete`](../../docs/core_catalog/bindings/document.lm2#L23422)

  **Форма вызова [`yaml_event_delete`](../../docs/core_catalog/bindings/document.lm2#L23422):**

  ```lm2
  document.config\libyaml\yaml_event_delete(input_event)
  ```

  **Реализация C:** [api.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-985)

  Источник: [yaml.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-657) · [LMX adapter: document.lm2:23418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23418) · [yaml.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-653) · [LMX adapter: document.lm2:23418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23418)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_5adb1a7fb7cbbba3).

  <a id="reading-method-capi_5adb1a7fb7cbbba3"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_set_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L22896)

  **Форма вызова [`yaml_set_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L22896):**

  ```lm2
  document.config\libyaml\yaml_set_max_nest_level(input_max)
  ```

  **Реализация C:** [parser.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=ru#line-179)

  Источник: [yaml.h:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1491) · [LMX adapter: document.lm2:22892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22892) · [yaml.h:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1487) · [LMX adapter: document.lm2:22892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22892)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_b61e8c0853d4a3dc).

  <a id="reading-method-capi_b61e8c0853d4a3dc"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_token_delete`](../../docs/core_catalog/bindings/document.lm2#L23449)

  **Форма вызова [`yaml_token_delete`](../../docs/core_catalog/bindings/document.lm2#L23449):**

  ```lm2
  document.config\libyaml\yaml_token_delete(input_token)
  ```

  **Реализация C:** [api.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-584)

  Источник: [yaml.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-345) · [LMX adapter: document.lm2:23445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23445) · [yaml.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-341) · [LMX adapter: document.lm2:23445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23445)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_41d5ade9f8a89567).

  <a id="reading-method-capi_41d5ade9f8a89567"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

<a id="purpose-structure"></a>
## Объекты, массивы и ресурсы

Таблицы и массивы TOML обходят в пределах разобранного документа. В YAML связи между узлами задают элементы sequence и пары mapping; удаление документа освобождает его узлы.

| Аргументы | Назначение и использование |
| --- | --- |
| `event`, `tab`, `arr`, `emitter`, `document` | Парсер, emitter, документ или узел конфигурации. TOML arr/tab принадлежат разобранному документу; события и токены YAML имеют собственные операции освобождения. |
| `key`, `anchor`, `tag`, `keyidx`, `mapping`, `sequence`, `item` | Имя ключа, индекс массива или идентификатор узла YAML. Mapping связывает ключ и значение, sequence получает очередной item; anchor/tag задают метаданные YAML. |
| `value`, `length` | Scalar-значение с длиной и назначение вывода. Для вывода в память output/size задают буфер, size_written получает число записанных байтов. |
| `implicit`, `style`, `encoding`, `plain_implicit`, `quoted_implicit`, `start_implicit`, `end_implicit` | Стиль YAML, отступы, ширина, переводы строк и признаки неявных тегов/границ. Эти параметры меняют запись документа, сохраняя заданные значения узлов. |

- [`document.config\toml_array_in`](../../docs/core_catalog/bindings/document.lm2#L23908)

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

  **Форма вызова [`toml_array_in`](../../docs/core_catalog/bindings/document.lm2#L23908):**

  ```lm2
  document.config\tomlc99\toml_array_in(input_tab input_key)
  ```

  **Реализация C:** [toml.c:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1906)

  Источник: [toml.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-120) · [LMX adapter: document.lm2:23900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23900) · [toml.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-121) · [LMX adapter: document.lm2:23900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23900)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_77e21fd890345d6b).

  <a id="reading-method-capi_77e21fd890345d6b"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_array_key`](../../docs/core_catalog/bindings/document.lm2#L24049)

  Вернуть ключ array

  **Форма вызова [`toml_array_key`](../../docs/core_catalog/bindings/document.lm2#L24049):**

  ```lm2
  document.config\tomlc99\toml_array_key(input_arr)
  ```

  <a id="worked-capi_9f74ed88731bde31"></a>
  **Пример на LMX · `toml_array_key`**

  Сохраним адрес, возвращённый `toml_array_key`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char document.config\tomlc99\toml_array_key(arr)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [toml.c:1942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1942)

  Источник: [toml.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-138) · [LMX adapter: document.lm2:24043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24043) · [toml.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-139) · [LMX adapter: document.lm2:24043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24043)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_9f74ed88731bde31).

  <a id="reading-method-capi_9f74ed88731bde31"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_array_kind`](../../docs/core_catalog/bindings/document.lm2#L24032)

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

  **Форма вызова [`toml_array_kind`](../../docs/core_catalog/bindings/document.lm2#L24032):**

  ```lm2
  document.config\tomlc99\toml_array_kind(input_arr)
  ```

  **Реализация C:** [toml.c:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1928)

  Источник: [toml.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-129) · [LMX adapter: document.lm2:24026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24026) · [toml.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-130) · [LMX adapter: document.lm2:24026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24026)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_6bac848a8e56de2f).

  <a id="reading-method-capi_6bac848a8e56de2f"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_array_nelem`](../../docs/core_catalog/bindings/document.lm2#L24059)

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

  **Форма вызова [`toml_array_nelem`](../../docs/core_catalog/bindings/document.lm2#L24059):**

  ```lm2
  document.config\tomlc99\toml_array_nelem(input_arr)
  ```

  **Реализация C:** [toml.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1940)

  Источник: [toml.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-94) · [LMX adapter: document.lm2:24053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24053) · [toml.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-95) · [LMX adapter: document.lm2:24053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24053)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_f17a05b71ce615c8).

  <a id="reading-method-capi_f17a05b71ce615c8"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_bool_in`](../../docs/core_catalog/bindings/document.lm2#L23859)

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

  **Форма вызова [`toml_bool_in`](../../docs/core_catalog/bindings/document.lm2#L23859):**

  ```lm2
  document.config\tomlc99\toml_bool_in(input_arr input_key)
  ```

  **Реализация C:** [toml.c:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2333)

  Источник: [toml.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-114) · [LMX adapter: document.lm2:23852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23852) · [toml_cat.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-170)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_ea0cd8ac819a0185).

  <a id="reading-method-capi_ea0cd8ac819a0185"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_double_in`](../../docs/core_catalog/bindings/document.lm2#L23865)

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

  **Форма вызова [`toml_double_in`](../../docs/core_catalog/bindings/document.lm2#L23865):**

  ```lm2
  document.config\tomlc99\toml_double_in(input_arr input_key)
  ```

  **Реализация C:** [toml.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2347)

  Источник: [toml.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-116) · [LMX adapter: document.lm2:23852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23852) · [toml_cat.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_730875c89f027077).

  <a id="reading-method-capi_730875c89f027077"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_free`](../../docs/core_catalog/bindings/document.lm2#L24103)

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

  **Форма вызова [`toml_free`](../../docs/core_catalog/bindings/document.lm2#L24103):**

  ```lm2
  document.config\tomlc99\toml_free(input_tab)
  ```

  **Реализация C:** [toml.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1583)

  Источник: [toml.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-58) · [LMX adapter: document.lm2:24097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24097) · [toml.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-62) · [LMX adapter: document.lm2:24097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24097)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_7a6fd6cc0cb8d1f7).

  <a id="reading-method-capi_7a6fd6cc0cb8d1f7"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_int_in`](../../docs/core_catalog/bindings/document.lm2#L23871)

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

  **Форма вызова [`toml_int_in`](../../docs/core_catalog/bindings/document.lm2#L23871):**

  ```lm2
  document.config\tomlc99\toml_int_in(input_arr input_key)
  ```

  <a id="worked-capi_bb64740d2b42fc09"></a>
  **Пример на LMX · `toml_int_in`**

  Фрагмент разбирает `retries = 3` и читает это целое.

  ```lm2
  sourceBytes :[]char "retries = 3\n\0"
  error :[200]char
  settings :@document.config\tomlc99\toml_table_t document.config\tomlc99\toml_parse(@sourceBytes[0] @error[0] 200)
  keyName :[]char "retries\0"
  document.config\tomlc99\toml_int_in(settings @keyName[0])
  ```

  Результат toml_datum_t включает признак ok и значение. После ok приложение проверяет диапазон: например, от 0 до 5 включительно.

  **Реализация C:** [toml.c:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2340)

  Источник: [toml.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-115) · [LMX adapter: document.lm2:23852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23852) · [toml_cat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-177)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_bb64740d2b42fc09).

  <a id="reading-method-capi_bb64740d2b42fc09"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_key_in`](../../docs/core_catalog/bindings/document.lm2#L23943)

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

  **Форма вызова [`toml_key_in`](../../docs/core_catalog/bindings/document.lm2#L23943):**

  ```lm2
  document.config\tomlc99\toml_key_in(input_tab input_keyidx)
  ```

  **Реализация C:** [toml.c:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1865)

  Источник: [toml.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-107) · [LMX adapter: document.lm2:23935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23935) · [toml.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-108) · [LMX adapter: document.lm2:23935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23935)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_013ef6d12a9986db).

  <a id="reading-method-capi_013ef6d12a9986db"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_raw_in`](../../docs/core_catalog/bindings/document.lm2#L23930)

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

  **Форма вызова [`toml_raw_in`](../../docs/core_catalog/bindings/document.lm2#L23930):**

  ```lm2
  document.config\tomlc99\toml_raw_in(input_tab input_key)
  ```

  **Реализация C:** [toml.c:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1897)

  Источник: [toml.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-166) · [LMX adapter: document.lm2:23923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23923) · [toml_json.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_84c69666f59c6af0).

  <a id="reading-method-capi_84c69666f59c6af0"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_rtob`](../../docs/core_catalog/bindings/document.lm2#L23984)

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

  **Форма вызова [`toml_rtob`](../../docs/core_catalog/bindings/document.lm2#L23984):**

  ```lm2
  document.config\tomlc99\toml_rtob(input_s input_ret)
  ```

  **Реализация C:** [toml.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2055)

  Источник: [toml.c:2054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2054) · [toml.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-169) · [LMX adapter: document.lm2:23976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23976)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_e50847cc2583c521).

  <a id="reading-method-capi_e50847cc2583c521"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_rtod`](../../docs/core_catalog/bindings/document.lm2#L23955)

  **Форма вызова [`toml_rtod`](../../docs/core_catalog/bindings/document.lm2#L23955):**

  ```lm2
  document.config\tomlc99\toml_rtod(input_s input_ret)
  ```

  **Реализация C:** [toml.c:2205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2205)

  Источник: [toml.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-171) · [LMX adapter: document.lm2:23948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23948)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_3b2dc3718998dc4e).

  <a id="reading-method-capi_3b2dc3718998dc4e"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_rtod_ex`](../../docs/core_catalog/bindings/document.lm2#L23971)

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

  **Форма вызова [`toml_rtod_ex`](../../docs/core_catalog/bindings/document.lm2#L23971):**

  ```lm2
  document.config\tomlc99\toml_rtod_ex(input_s input_ret input_buf input_buflen)
  ```

  **Реализация C:** [toml.c:2146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2146)

  Источник: [toml.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-172) · [LMX adapter: document.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23960) · [toml_json.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_8568099e3eb2b62c).

  <a id="reading-method-capi_8568099e3eb2b62c"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_rtoi`](../../docs/core_catalog/bindings/document.lm2#L23997)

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

  **Форма вызова [`toml_rtoi`](../../docs/core_catalog/bindings/document.lm2#L23997):**

  ```lm2
  document.config\tomlc99\toml_rtoi(input_s input_ret)
  ```

  **Реализация C:** [toml.c:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2073)

  Источник: [toml.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2072) · [toml.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-170) · [LMX adapter: document.lm2:23989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23989)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_aa4ef7b1d4a1edb2).

  <a id="reading-method-capi_aa4ef7b1d4a1edb2"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_rtos`](../../docs/core_catalog/bindings/document.lm2#L24009)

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

  **Форма вызова [`toml_rtos`](../../docs/core_catalog/bindings/document.lm2#L24009):**

  ```lm2
  document.config\tomlc99\toml_rtos(input_s input_ret)
  ```

  **Реализация C:** [toml.c:2210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2210)

  Источник: [toml.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-168) · [LMX adapter: document.lm2:24002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24002) · [toml_json.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_67f34b1f9c2c77e8).

  <a id="reading-method-capi_67f34b1f9c2c77e8"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

  <a id="scenario-data_toml_owned_string"></a>
  **Получить самостоятельную строку из TOML**

  Преобразуем записанную в TOML строку с последовательностью \n в строку с настоящим переводом строки. toml_rtos создаёт отдельный буфер, поэтому полученное значение можно сохранить после удаления дерева конфигурации.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  TomlOwnedString:
      return: int
      run:
          []char:
              titleKey := "title\0"
              sourceBytes := "title = \"Line\\nTwo\"\n\0"
          const: source :@char @sourceBytes[0]
          @char:
              configuration := standard.malloc(standard.strlen(source) + 1)
              error := standard.malloc(200)
              title := 0
          standard.assert(configuration != 0 && error != 0)
          standard.strcpy(configuration, source)
          root :@document.config\tomlc99\toml_table_t document.config\toml_parse(configuration, error, 200)
          standard.assert(root != 0)
          standard.assert(document.config\toml_rtos(document.config\toml_raw_in(root, @titleKey[0]), @title) = 0)
          standard.assert(title != 0)
          document.config\toml_free(root)
          standard.free(error)
          standard.free(configuration)
          standard.assert(standard.strcmp(title, "Line\nTwo") = 0)
          standard.assert(standard.strlen(title) = 8)
          standard.puts("title bytes: 8")
          standard.free(title)
          return: 0
  ```

  После освобождения дерева строка по-прежнему содержит Line, перевод строки и Two — всего 8 байт. Её собственный буфер освобождаем последним.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_owned_string.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_owned_string.lm3&lang=ru&ref=main#line-1)

- [`document.config\toml_rtots`](../../docs/core_catalog/bindings/document.lm2#L24021)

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

  **Форма вызова [`toml_rtots`](../../docs/core_catalog/bindings/document.lm2#L24021):**

  ```lm2
  document.config\tomlc99\toml_rtots(input_s input_ret)
  ```

  **Реализация C:** [toml.c:1966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1966)

  Источник: [toml.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-173) · [LMX adapter: document.lm2:24014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24014) · [toml_json.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-87)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_27222b4a885694a1).

  <a id="reading-method-capi_27222b4a885694a1"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_string_in`](../../docs/core_catalog/bindings/document.lm2#L23878)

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

  **Форма вызова [`toml_string_in`](../../docs/core_catalog/bindings/document.lm2#L23878):**

  ```lm2
  document.config\tomlc99\toml_string_in(input_arr input_key)
  ```

  <a id="worked-capi_0094f31730766ec6"></a>
  **Пример на LMX · `toml_string_in`**

  Фрагмент разбирает `retries = "3"` и читает эту string.

  ```lm2
  sourceBytes :[]char "retries = \"3\"\n\0"
  error :[200]char
  settings :@document.config\tomlc99\toml_table_t document.config\tomlc99\toml_parse(@sourceBytes[0] @error[0] 200)
  keyName :[]char "retries\0"
  document.config\tomlc99\toml_string_in(settings @keyName[0])
  ```

  Теперь type — string. Успех чтения не делает её integer; выделенную library строку освобождают согласно её договору после использования.

  **Реализация C:** [toml.c:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2323)

  Источник: [toml.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-111) · [LMX adapter: document.lm2:23852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23852) · [toml.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-112) · [LMX adapter: document.lm2:23852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23852)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_0094f31730766ec6).

  <a id="reading-method-capi_0094f31730766ec6"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_table_in`](../../docs/core_catalog/bindings/document.lm2#L23919)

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

  **Форма вызова [`toml_table_in`](../../docs/core_catalog/bindings/document.lm2#L23919):**

  ```lm2
  document.config\tomlc99\toml_table_in(input_tab input_key)
  ```

  **Реализация C:** [toml.c:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1915)

  Источник: [toml.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-123) · [LMX adapter: document.lm2:23912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23912) · [toml_json.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-131)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_75f98c4e30a945af).

  <a id="reading-method-capi_75f98c4e30a945af"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

  <a id="scenario-data_toml_server"></a>
  **Прочитать настройки вложенной таблицы TOML**

  Разберём секцию server и отдельно преобразуем её значения в целое число и логический признак. Проверка преобразования отличает корректное значение от отсутствующего поля или неверного типа.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  TomlServer:
      return: int
      run:
          []char:
              sectionName := "server\0"
              portKey := "port\0"
              enabledKey := "enabled\0"
              sourceBytes := "[server]\nport = 8080\nenabled = true\n\0"
          const: source :@char @sourceBytes[0]
          @char:
              configuration := standard.malloc(standard.strlen(source) + 1)
              error := standard.malloc(200)
          standard.assert(configuration != 0 && error != 0)
          standard.strcpy(configuration, source)
          root :@document.config\tomlc99\toml_table_t document.config\toml_parse(configuration, error, 200)
          standard.assert(root != 0)
          server :@document.config\tomlc99\toml_table_t document.config\toml_table_in(root, @sectionName[0])
          standard.assert(server != 0)
          port :int64_t 0
          enabled :int 0
          standard.assert(document.config\toml_rtoi(document.config\toml_raw_in(server, @portKey[0]), @port) = 0)
          standard.assert(document.config\toml_rtob(document.config\toml_raw_in(server, @enabledKey[0]), @enabled) = 0)
          standard.assert(port = 8080 && enabled = 1)
          standard.assert(port = 8080 && enabled = 1)
          standard.puts("server port: 8080, enabled: 1")
          document.config\toml_free(root)
          standard.free(error)
          standard.free(configuration)
          return: 0
  ```

  Порт равен 8080, enabled включён. После чтения настроек освобождаем дерево конфигурации и рабочие буферы.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_server.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_server.lm3&lang=ru&ref=main#line-1)

- [`document.config\toml_table_key`](../../docs/core_catalog/bindings/document.lm2#L24070)

  Вернуть ключ таблицы

  **Форма вызова [`toml_table_key`](../../docs/core_catalog/bindings/document.lm2#L24070):**

  ```lm2
  document.config\tomlc99\toml_table_key(input_tab)
  ```

  **Реализация C:** [toml.c:1952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1952)

  Источник: [toml.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-150) · [LMX adapter: document.lm2:24064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24064) · [toml.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-151) · [LMX adapter: document.lm2:24064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24064)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_1161bfb9f7724054).

  <a id="reading-method-capi_1161bfb9f7724054"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_table_narr`](../../docs/core_catalog/bindings/document.lm2#L24080)

  Возвращает количество array в таблице

  **Форма вызова [`toml_table_narr`](../../docs/core_catalog/bindings/document.lm2#L24080):**

  ```lm2
  document.config\tomlc99\toml_table_narr(input_tab)
  ```

  **Реализация C:** [toml.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1948)

  Источник: [toml.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-144) · [LMX adapter: document.lm2:24074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24074) · [toml.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-145) · [LMX adapter: document.lm2:24074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24074)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_68b9cbed05e47c9a).

  <a id="reading-method-capi_68b9cbed05e47c9a"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_table_nkval`](../../docs/core_catalog/bindings/document.lm2#L24086)

  Вернуть количество значений ключа в таблице

  **Форма вызова [`toml_table_nkval`](../../docs/core_catalog/bindings/document.lm2#L24086):**

  ```lm2
  document.config\tomlc99\toml_table_nkval(input_tab)
  ```

  **Реализация C:** [toml.c:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1946)

  Источник: [toml.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-141) · [LMX adapter: document.lm2:24074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24074) · [toml.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-142) · [LMX adapter: document.lm2:24074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24074)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_378a55c6d3ed52a8).

  <a id="reading-method-capi_378a55c6d3ed52a8"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_table_ntab`](../../docs/core_catalog/bindings/document.lm2#L24092)

  Возвращает количество подтаблиц в таблице

  **Форма вызова [`toml_table_ntab`](../../docs/core_catalog/bindings/document.lm2#L24092):**

  ```lm2
  document.config\tomlc99\toml_table_ntab(input_tab)
  ```

  **Реализация C:** [toml.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1950)

  Источник: [toml.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-147) · [LMX adapter: document.lm2:24074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24074) · [toml.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-148) · [LMX adapter: document.lm2:24074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24074)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_0eade40fe32480b6).

  <a id="reading-method-capi_0eade40fe32480b6"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_timestamp_in`](../../docs/core_catalog/bindings/document.lm2#L23884)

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

  **Форма вызова [`toml_timestamp_in`](../../docs/core_catalog/bindings/document.lm2#L23884):**

  ```lm2
  document.config\tomlc99\toml_timestamp_in(input_arr input_key)
  ```

  **Реализация C:** [toml.c:2354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2354)

  Источник: [toml.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-118) · [LMX adapter: document.lm2:23852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23852) · [toml_cat.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-191)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_17a10be1d9259004).

  <a id="reading-method-capi_17a10be1d9259004"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_ucs_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L23746)

  Преобразуйте код UCS char  в код utf8 и верните его в buf. Возвращает #byte, использованных в buf для кодирования char или -1 в случае ошибки.

  **Форма вызова [`toml_ucs_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L23746):**

  ```lm2
  document.config\tomlc99\toml_ucs_to_utf8(input_code input_buf)
  ```

  **Реализация C:** [toml.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-198)

  Источник: [toml.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-193) · [toml.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-157) · [LMX adapter: document.lm2:23737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23737)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_47901208b90c119c).

  <a id="reading-method-capi_47901208b90c119c"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\toml_utf8_to_ucs`](../../docs/core_catalog/bindings/document.lm2#L23732)

  Преобразуйте char в utf8 в UCS и сохраните его в *ret. Возвращает количество использованных byte или -1 в случае сбоя.

  **Форма вызова [`toml_utf8_to_ucs`](../../docs/core_catalog/bindings/document.lm2#L23732):**

  ```lm2
  document.config\tomlc99\toml_utf8_to_ucs(input_orig input_len input_ret)
  ```

  **Реализация C:** [toml.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-97)

  Источник: [toml.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-93) · [toml.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-156) · [LMX adapter: document.lm2:23722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23722)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_d2ce916e8e035c7e).

  <a id="reading-method-capi_d2ce916e8e035c7e"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_document_append_mapping_pair`](../../docs/core_catalog/bindings/document.lm2#L22935)

  **Форма вызова [`yaml_document_append_mapping_pair`](../../docs/core_catalog/bindings/document.lm2#L22935):**

  ```lm2
  document.config\libyaml\yaml_document_append_mapping_pair(input_document input_mapping input_key input_value)
  ```

  **Реализация C:** [api.c:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1363)

  Источник: [yaml.h:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-960) · [LMX adapter: document.lm2:22926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22926) · [yaml.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-951) · [LMX adapter: document.lm2:22926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22926)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_e8549628be11afe1).

  <a id="reading-method-capi_e8549628be11afe1"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_document_append_sequence_item`](../../docs/core_catalog/bindings/document.lm2#L22921)

  **Форма вызова [`yaml_document_append_sequence_item`](../../docs/core_catalog/bindings/document.lm2#L22921):**

  ```lm2
  document.config\libyaml\yaml_document_append_sequence_item(input_document input_sequence input_item)
  ```

  **Реализация C:** [api.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1335)

  Источник: [yaml.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-945) · [LMX adapter: document.lm2:22913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22913) · [yaml.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-937) · [LMX adapter: document.lm2:22913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22913)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_f828f9735d289732).

  <a id="reading-method-capi_f828f9735d289732"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_document_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23136)

  **Форма вызова [`yaml_document_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23136):**

  ```lm2
  document.config\libyaml\yaml_document_end_event_initialize(input_event input_implicit)
  ```

  **Реализация C:** [api.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-781)

  Источник: [yaml.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-543) · [LMX adapter: document.lm2:23129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23129) · [yaml.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-536) · [LMX adapter: document.lm2:23129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23129)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_e4b0bb01db806874).

  <a id="reading-method-capi_e4b0bb01db806874"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_document_initialize`](../../docs/core_catalog/bindings/document.lm2#L22998)

  **Форма вызова [`yaml_document_initialize`](../../docs/core_catalog/bindings/document.lm2#L22998):**

  ```lm2
  document.config\libyaml\yaml_document_initialize(input_document input_version_directive input_tag_directives_start input_tag_directives_end input_start_implicit input_end_implicit)
  ```

  **Реализация C:** [api.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1036)

  Источник: [yaml.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-834) · [LMX adapter: document.lm2:22985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22985) · [yaml.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-818) · [LMX adapter: document.lm2:22985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22985)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_2bdee284069d4a92).

  <a id="reading-method-capi_2bdee284069d4a92"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_document_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23219)

  **Форма вызова [`yaml_document_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23219):**

  ```lm2
  document.config\libyaml\yaml_document_start_event_initialize(input_event input_version_directive input_tag_directives_start input_tag_directives_end input_implicit)
  ```

  **Реализация C:** [api.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-702)

  Источник: [yaml.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-524) · [LMX adapter: document.lm2:23207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23207) · [yaml.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-510) · [LMX adapter: document.lm2:23207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23207)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_34a292517f1964a0).

  <a id="reading-method-capi_34a292517f1964a0"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_emitter_close`](../../docs/core_catalog/bindings/document.lm2#L23371)

  **Форма вызова [`yaml_emitter_close`](../../docs/core_catalog/bindings/document.lm2#L23371):**

  ```lm2
  document.config\libyaml\yaml_emitter_close(input_emitter)
  ```

  **Реализация C:** [dumper.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=ru#line-86)

  Источник: [yaml.h:1982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1982) · [LMX adapter: document.lm2:23366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23366) · [yaml.h:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1976) · [LMX adapter: document.lm2:23366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23366)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_1470938906b3d461).

  <a id="reading-method-capi_1470938906b3d461"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_emitter_emit`](../../docs/core_catalog/bindings/document.lm2#L23089)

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

  **Форма вызова [`yaml_emitter_emit`](../../docs/core_catalog/bindings/document.lm2#L23089):**

  ```lm2
  document.config\libyaml\yaml_emitter_emit(input_emitter input_event)
  ```

  **Реализация C:** [emitter.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Femitter.c&lang=ru#line-281)

  Источник: [yaml.h:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1956) · [LMX adapter: document.lm2:23082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23082) · [example-reformatter.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_db07db0376b5f832).

  <a id="reading-method-capi_db07db0376b5f832"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_emitter_flush`](../../docs/core_catalog/bindings/document.lm2#L23376)

  **Форма вызова [`yaml_emitter_flush`](../../docs/core_catalog/bindings/document.lm2#L23376):**

  ```lm2
  document.config\libyaml\yaml_emitter_flush(input_emitter)
  ```

  **Реализация C:** [writer.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fwriter.c&lang=ru#line-32)

  Источник: [yaml.h:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-2010) · [LMX adapter: document.lm2:23366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23366) · [yaml.h:2004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-2004) · [LMX adapter: document.lm2:23366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23366)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_b31cc29627ac10a0).

  <a id="reading-method-capi_b31cc29627ac10a0"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_emitter_initialize`](../../docs/core_catalog/bindings/document.lm2#L23381)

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

  **Форма вызова [`yaml_emitter_initialize`](../../docs/core_catalog/bindings/document.lm2#L23381):**

  ```lm2
  document.config\libyaml\yaml_emitter_initialize(input_emitter)
  ```

  **Реализация C:** [api.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-355)

  Источник: [yaml.h:1824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1824) · [LMX adapter: document.lm2:23366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23366) · [example-reformatter.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-71)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_146a6e56f19d81ea).

  <a id="reading-method-capi_146a6e56f19d81ea"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_emitter_open`](../../docs/core_catalog/bindings/document.lm2#L23386)

  **Форма вызова [`yaml_emitter_open`](../../docs/core_catalog/bindings/document.lm2#L23386):**

  ```lm2
  document.config\libyaml\yaml_emitter_open(input_emitter)
  ```

  **Реализация C:** [dumper.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=ru#line-62)

  Источник: [yaml.h:1969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1969) · [LMX adapter: document.lm2:23366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23366) · [yaml.h:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1963) · [LMX adapter: document.lm2:23366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23366)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_dfee24bf8ae67038).

  <a id="reading-method-capi_dfee24bf8ae67038"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_mapping_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23404)

  **Форма вызова [`yaml_mapping_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23404):**

  ```lm2
  document.config\libyaml\yaml_mapping_end_event_initialize(input_event)
  ```

  **Реализация C:** [api.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-969)

  Источник: [yaml.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-648) · [LMX adapter: document.lm2:23399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23399) · [yaml.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-642) · [LMX adapter: document.lm2:23399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23399)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_bafafde262dd29cf).

  <a id="reading-method-capi_bafafde262dd29cf"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_mapping_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23182)

  **Форма вызова [`yaml_mapping_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23182):**

  ```lm2
  document.config\libyaml\yaml_mapping_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
  ```

  **Реализация C:** [api.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-930)

  Источник: [yaml.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-635) · [LMX adapter: document.lm2:23170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23170) · [yaml.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-626) · [LMX adapter: document.lm2:23170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23170)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_eab280842ec8bc29).

  <a id="reading-method-capi_eab280842ec8bc29"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_scalar_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23202)

  **Форма вызова [`yaml_scalar_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23202):**

  ```lm2
  document.config\libyaml\yaml_scalar_event_initialize(input_event input_anchor input_tag input_value input_length input_plain_implicit input_quoted_implicit input_style)
  ```

  **Реализация C:** [api.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-821)

  Источник: [yaml.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-580) · [LMX adapter: document.lm2:23187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187) · [yaml.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-566) · [LMX adapter: document.lm2:23187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_9349c36760223bc5).

  <a id="reading-method-capi_9349c36760223bc5"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_sequence_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23409)

  **Форма вызова [`yaml_sequence_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23409):**

  ```lm2
  document.config\libyaml\yaml_sequence_end_event_initialize(input_event)
  ```

  **Реализация C:** [api.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-914)

  Источник: [yaml.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-616) · [LMX adapter: document.lm2:23399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23399) · [yaml.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-610) · [LMX adapter: document.lm2:23399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23399)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_88cb000880398ea7).

  <a id="reading-method-capi_88cb000880398ea7"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_sequence_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23165)

  **Форма вызова [`yaml_sequence_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23165):**

  ```lm2
  document.config\libyaml\yaml_sequence_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
  ```

  **Реализация C:** [api.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-875)

  Источник: [yaml.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-603) · [LMX adapter: document.lm2:23153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23153) · [yaml.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-594) · [LMX adapter: document.lm2:23153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23153)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_d7175f78dfe9b20f).

  <a id="reading-method-capi_d7175f78dfe9b20f"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_stream_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23414)

  **Форма вызова [`yaml_stream_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23414):**

  ```lm2
  document.config\libyaml\yaml_stream_end_event_initialize(input_event)
  ```

  **Реализация C:** [api.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-686)

  Источник: [yaml.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-502) · [LMX adapter: document.lm2:23399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23399) · [yaml.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-496) · [LMX adapter: document.lm2:23399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23399)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_f94ec5d9acb59493).

  <a id="reading-method-capi_f94ec5d9acb59493"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

- [`document.config\yaml_stream_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23231)

  **Форма вызова [`yaml_stream_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23231):**

  ```lm2
  document.config\libyaml\yaml_stream_start_event_initialize(input_event input_encoding)
  ```

  **Реализация C:** [api.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-669)

  Источник: [yaml.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-490) · [LMX adapter: document.lm2:23224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23224) · [yaml.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-484) · [LMX adapter: document.lm2:23224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23224)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_libyaml.ru.md#method-capi_388ac85491bb65b4).

  <a id="reading-method-capi_388ac85491bb65b4"></a>

  [По теме: Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)

<a id="example-capi_f17a05b71ce615c8"></a>
### Пример на LMX · `toml_array_nelem`

Прочитаем TOML с записью `values = [1, 2, 3]`. Получим массив через `toml_array_in` и сохраним корневую таблицу на время чтения.

```lm2
ValuesCount:
    const: values :@document.config\tomlc99\toml_array_t
    return: int
    run:
        return: document.config\tomlc99\toml_array_nelem(values)
```

Длина массива равна 3, поэтому доступны индексы 0, 1 и 2. После работы с массивом освободите таблицу через `toml_free`.

[`toml_array_nelem`](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#method-capi_f17a05b71ce615c8) · [Исходные данные](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2#L60)

**Практические примеры**

- [Суммировать массив из TOML](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#scenario-data_toml_array)
- [Получить самостоятельную строку из TOML](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#scenario-data_toml_owned_string)
- [Прочитать настройки вложенной таблицы TOML](../../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#scenario-data_toml_server)
