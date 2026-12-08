# text_hash_extra:inih — справка по методам

Закреплённая версия исходников: `63 in upstream Meson; pinned upstream commit`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_a7d97347b980a1f3"></a>
## `ini_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `handler` | `ini_handler` | Обработчик получения разобранных раздела, имени свойства и значения; ноль сообщает об ошибке обработки. † |
| `user` | `@` | Контекст приложения, передаваемый обработчику свойств. † |

**Тип результата LMX:** `int`.

```c
INI_API int ini_parse ( const char * filename , ini_handler handler , void * user )
```

Разобрать файл в стиле INI. Может содержать [разделы], пары имя=значение (пробелы удалены) и комментарии, начинающиеся с ';' (точка с запятой). Раздел имеет вид "", если пара имя=значение анализируется перед любым заголовком раздела. Пары имя:значение также поддерживаются в качестве уступки configparser Python.

Для каждой проанализированной пары имя=значение вызовите function-обработчик с заданным pointer пользователя, а также разделом, именем и значением (данные действительны только на время вызова обработчика). Обработчик должен возвращать ненулевое значение в случае успеха и ноль в случае ошибки.

Возвращает 0 в случае успеха, номер строки первой ошибки в случае ошибки синтаксического анализа (не останавливается при первой ошибке), -1 в случае ошибки открытия файла, -2 в случае ошибки memory allocation (только когда INI_USE_STACK равен нулю) или -3 в случае ошибки чтения файла.

См. документацию в заголовочном файле.

**Нативный результат:** `int`.

**Форма вызова [`ini_parse`](../document.lm2#L22729):**

```lm2
document\config\inih\ini_parse(input_filename input_handler input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ini.c:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-280)

Источник: [ini.c:279](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L279) · [ini.h:69](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L69) · [ini.h:82](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L82)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: INI](https://ru.wikipedia.org/wiki/INI) · [Репозиторий: inih: ini_parse](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L82)


<a id="method-capi_9a260b6f922c351c"></a>
## `ini_parse_file`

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

То же, что ini_parse(), но вместо имени файла принимает FILE*. Это не закрывает файл после его завершения — это должен сделать вызывающий объект.

См. документацию в заголовочном файле.

**Нативный результат:** `int`.

**Форма вызова [`ini_parse_file`](../document.lm2#L22796):**

```lm2
document\config\inih\ini_parse_file(input_file input_handler input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ini.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-273)

Источник: [ini.c:272](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L272) · [ini.h:84](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L84) · [ini.h:86](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L86)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: INI](https://ru.wikipedia.org/wiki/INI) · [Репозиторий: inih: ini_parse_file](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L86)


<a id="method-capi_40fc52218d9c1768"></a>
## `ini_parse_stream`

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

То же, что ini_parse(), но вместо имени файла принимает function pointer ini_reader. Используется для реализации пользовательского или строкового ввода-вывода (см. также ini_parse_string).

См. документацию в заголовочном файле.

**Нативный результат:** `int`.

**Форма вызова [`ini_parse_stream`](../document.lm2#L22780):**

```lm2
document\config\inih\ini_parse_stream(input_reader input_stream input_handler input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ini.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-95)

Источник: [ini.c:94](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L94) · [ini.h:88](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L88) · [ini.h:91](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L91)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: INI](https://ru.wikipedia.org/wiki/INI) · [Репозиторий: inih: ini_parse_stream](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L91)


<a id="method-capi_1117ef09b39579e4"></a>
## `ini_parse_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `handler` | `ini_handler` | Обработчик получения разобранных раздела, имени свойства и значения; ноль сообщает об ошибке обработки. † |
| `user` | `@` | Контекст приложения, передаваемый обработчику свойств. † |

**Тип результата LMX:** `int`.

```c
INI_API int ini_parse_string ( const char * string , ini_handler handler , void * user )
```

То же, что ini_parse(), но вместо файла принимает string с нулевым завершением и данными INI. Полезно для анализа данных INI из сетевого socket или тех, которые уже находятся в memory.

См. документацию в заголовочном файле.

**Нативный результат:** `int`.

**Форма вызова [`ini_parse_string`](../document.lm2#L22744):**

```lm2
document\config\inih\ini_parse_string(input_string input_handler input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ini.c:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-321)

Источник: [ini.c:320](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L320) · [ini.h:94](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L94) · [ini.h:97](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L97)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: INI](https://ru.wikipedia.org/wiki/INI) · [Репозиторий: inih: ini_parse_string](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L97)


<a id="method-capi_9e33c6ee265ffd85"></a>
## `ini_parse_string_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `size_t` | Число доступных входных байтов INI в переданной строке. † |
| `handler` | `ini_handler` | Обработчик получения разобранных раздела, имени свойства и значения; ноль сообщает об ошибке обработки. † |
| `user` | `@` | Контекст приложения, передаваемый обработчику свойств. † |

**Тип результата LMX:** `int`.

```c
INI_API int ini_parse_string_length ( const char * string , size_t length , ini_handler handler , void * user )
```

То же, что ini_parse_string(), но принимает string и ее длину, исключая strlen(). Полезно для анализа данных INI из сетевого socket или тех, которые уже находятся в memory, или для взаимодействия с C++ std::string_view.

См. документацию в заголовочном файле.

**Нативный результат:** `int`.

**Форма вызова [`ini_parse_string_length`](../document.lm2#L22762):**

```lm2
document\config\inih\ini_parse_string_length(input_string input_length input_handler input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ini.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=ru#line-326)

Источник: [ini.c:325](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L325) · [ini.h:99](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L99) · [ini.h:102](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L102)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: INI](https://ru.wikipedia.org/wiki/INI) · [Репозиторий: inih: ini_parse_string_length](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L102)
