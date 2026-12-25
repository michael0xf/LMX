# text_hash_extra:inih — справка по методам

Закреплённая версия исходников: `63 in upstream Meson; pinned upstream commit`. Лицензия: BSD-3-Clause.

<a id="example"></a>
## Пример на LMX · `ini_parse_string`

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

[`ini_parse_string`](#method-capi_1117ef09b39579e4)

## Практические примеры

- [Прочитать настройки INI и найти ошибочную строку](#scenario-more_data_ini_settings)

## Примеры вызовов

[`ini_parse_string_length`](#worked-capi_9e33c6ee265ffd85)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_a7d97347b980a1f3"></a>
## `ini_parse`

Разобрать файл в стиле INI. Может содержать [разделы], пары имя=значение (пробелы удалены) и комментарии, начинающиеся с ';' (точка с запятой). Раздел имеет вид "", если пара имя=значение анализируется перед любым заголовком раздела. Пары имя:значение также поддерживаются в качестве уступки configparser Python.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `handler` | `ini_handler` | Обработчик получения разобранных раздела, имени свойства и значения; ноль сообщает об ошибке обработки. † |
| `user` | `@` | Контекст приложения, передаваемый обработчику свойств. † |

**Тип результата LMX:** `int`.

```c
INI_API int ini_parse ( const char * filename , ini_handler handler , void * user )
```

**Нативный результат:** `int`.

**Форма вызова [`ini_parse`](../document.lm2#L22784):**

```lm2
document.config\inih\ini_parse(input_filename input_handler input_user)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Для каждой проанализированной пары имя=значение вызовите function-обработчик с заданным pointer пользователя, а также разделом, именем и значением (данные действительны только на время вызова обработчика). Обработчик должен возвращать ненулевое значение в случае успеха и ноль в случае ошибки.

Возвращает 0 в случае успеха, номер строки первой ошибки в случае ошибки синтаксического анализа (не останавливается при первой ошибке), -1 в случае ошибки открытия файла, -2 в случае ошибки memory allocation (только когда INI_USE_STACK равен нулю) или -3 в случае ошибки чтения файла.

См. документацию в заголовочном файле.

</details>

**Реализация C:** [ini.c:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-280)

Источник: [ini.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-279) · [ini.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-69) · [LMX adapter: document.lm2:22771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22771) · [ini.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-82) · [LMX adapter: document.lm2:22771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22771)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_9a260b6f922c351c"></a>
## `ini_parse_file`

То же, что ini_parse(), но вместо имени файла принимает FILE*. Это не закрывает файл после его завершения — это должен сделать вызывающий объект.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@FILE` | Файловый поток C, используемый операцией. † |
| `handler` | `ini_handler` | Обработчик получения разобранных раздела, имени свойства и значения; ноль сообщает об ошибке обработки. † |
| `user` | `@` | Контекст приложения, передаваемый обработчику свойств. † |

**Тип результата LMX:** `int`.

```c
INI_API int ini_parse_file ( FILE * file , ini_handler handler , void * user )
```

**Нативный результат:** `int`.

**Форма вызова [`ini_parse_file`](../document.lm2#L22855):**

```lm2
document.config\inih\ini_parse_file(input_file input_handler input_user)
```

<details>
<summary>Подробности из документации библиотеки</summary>

См. документацию в заголовочном файле.

</details>

**Реализация C:** [ini.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-273)

Источник: [ini.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-272) · [ini.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-84) · [LMX adapter: document.lm2:22843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22843) · [ini.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-86) · [LMX adapter: document.lm2:22843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22843)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_40fc52218d9c1768"></a>
## `ini_parse_stream`

То же, что ini_parse(), но вместо имени файла принимает function pointer ini_reader. Используется для реализации пользовательского или строкового ввода-вывода (см. также ini_parse_string).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `ini_reader` | Обработчик чтения очередной текстовой строки из переданного входного потока. † |
| `stream` | `@` | Контекст входного потока приложения, передаваемый пользовательскому обработчику чтения строк. † |
| `handler` | `ini_handler` | Обработчик получения разобранных раздела, имени свойства и значения; ноль сообщает об ошибке обработки. † |
| `user` | `@` | Контекст приложения, передаваемый обработчику свойств. † |

**Тип результата LMX:** `int`.

```c
INI_API int ini_parse_stream ( ini_reader reader , void * stream , ini_handler handler , void * user )
```

**Нативный результат:** `int`.

**Форма вызова [`ini_parse_stream`](../document.lm2#L22838):**

```lm2
document.config\inih\ini_parse_stream(input_reader input_stream input_handler input_user)
```

<details>
<summary>Подробности из документации библиотеки</summary>

См. документацию в заголовочном файле.

</details>

**Реализация C:** [ini.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-95)

Источник: [ini.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-94) · [ini.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-88) · [LMX adapter: document.lm2:22824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22824) · [ini.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-91) · [LMX adapter: document.lm2:22824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22824)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_1117ef09b39579e4"></a>
## `ini_parse_string`

То же, что ini_parse(), но вместо файла принимает string с нулевым завершением и данными INI. Полезно для анализа данных INI из сетевого socket или тех, которые уже находятся в memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `handler` | `ini_handler` | Обработчик получения разобранных раздела, имени свойства и значения; ноль сообщает об ошибке обработки. † |
| `user` | `@` | Контекст приложения, передаваемый обработчику свойств. † |

**Тип результата LMX:** `int`.

```c
INI_API int ini_parse_string ( const char * string , ini_handler handler , void * user )
```

**Нативный результат:** `int`.

**Форма вызова [`ini_parse_string`](../document.lm2#L22800):**

```lm2
document.config\inih\ini_parse_string(input_string input_handler input_user)
```

<details>
<summary>Подробности из документации библиотеки</summary>

См. документацию в заголовочном файле.

</details>

**Реализация C:** [ini.c:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-321)

Источник: [ini.c:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-320) · [ini.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-94) · [LMX adapter: document.lm2:22788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22788) · [ini.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-97) · [LMX adapter: document.lm2:22788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22788)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)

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

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ini_settings.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ini_settings.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_9e33c6ee265ffd85"></a>
## `ini_parse_string_length`

То же, что ini_parse_string(), но принимает string и ее длину, исключая strlen(). Полезно для анализа данных INI из сетевого socket или тех, которые уже находятся в memory, или для взаимодействия с C++ std::string_view.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `size_t` | Число доступных входных байтов INI в переданной строке. † |
| `handler` | `ini_handler` | Обработчик получения разобранных раздела, имени свойства и значения; ноль сообщает об ошибке обработки. † |
| `user` | `@` | Контекст приложения, передаваемый обработчику свойств. † |

**Тип результата LMX:** `int`.

```c
INI_API int ini_parse_string_length ( const char * string , size_t length , ini_handler handler , void * user )
```

**Нативный результат:** `int`.

**Форма вызова [`ini_parse_string_length`](../document.lm2#L22819):**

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

**Реализация C:** [ini.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-326)

Источник: [ini.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-325) · [ini.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-99) · [LMX adapter: document.lm2:22805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22805) · [ini.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=ru#line-102) · [LMX adapter: document.lm2:22805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22805)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)
