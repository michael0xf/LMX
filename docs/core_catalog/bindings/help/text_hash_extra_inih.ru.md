# text_hash_extra:inih — справка по методам

Закреплённая версия исходников: `63 in upstream Meson; pinned upstream commit`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_a7d97347b980a1f3"></a>
## `ini_parse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `handler` | `ini_handler` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
INI_API int ini_parse ( const char * filename , ini_handler handler , void * user )
```

Разобрать файл в стиле INI. Может содержать [разделы], пары имя=значение (пробелы удалены) и комментарии, начинающиеся с ';' (точка с запятой). Раздел имеет вид "", если пара имя=значение анализируется перед любым заголовком раздела. Пары имя:значение также поддерживаются в качестве уступки configparser Python.

Для каждой проанализированной пары имя=значение вызовите function-обработчик с заданным pointer пользователя, а также разделом, именем и значением (данные действительны только на время вызова обработчика). Обработчик должен возвращать ненулевое значение в случае успеха и ноль в случае ошибки.

Возвращает 0 в случае успеха, номер строки первой ошибки в случае ошибки синтаксического анализа (не останавливается при первой ошибке), -1 в случае ошибки открытия файла, -2 в случае ошибки memory allocation (только когда INI_USE_STACK равен нулю) или -3 в случае ошибки чтения файла.

См. документацию в заголовочном файле.

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\inih\ini_parse(filename := input_filename; handler := input_handler; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ini.c:279](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L279) · [ini.h:69](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L69) · [ini.h:82](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L82)


<a id="method-capi_9a260b6f922c351c"></a>
## `ini_parse_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `FILE *` | Параметр исходного C-объявления. |
| `handler` | `ini_handler` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
INI_API int ini_parse_file ( FILE * file , ini_handler handler , void * user )
```

То же, что ini_parse(), но вместо имени файла принимает FILE*. Это не закрывает файл после его завершения — это должен сделать вызывающий объект.

См. документацию в заголовочном файле.

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\inih\ini_parse_file(file := input_file; handler := input_handler; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ini.c:272](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L272) · [ini.h:84](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L84) · [ini.h:86](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L86)


<a id="method-capi_40fc52218d9c1768"></a>
## `ini_parse_stream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `reader` | `ini_reader` | Параметр исходного C-объявления. |
| `stream` | `void *` | Параметр исходного C-объявления. |
| `handler` | `ini_handler` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
INI_API int ini_parse_stream ( ini_reader reader , void * stream , ini_handler handler , void * user )
```

То же, что ini_parse(), но вместо имени файла принимает function pointer ini_reader. Используется для реализации пользовательского или строкового ввода-вывода (см. также ini_parse_string).

См. документацию в заголовочном файле.

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\inih\ini_parse_stream(reader := input_reader; stream := input_stream; handler := input_handler; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ini.c:94](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L94) · [ini.h:88](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L88) · [ini.h:91](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L91)


<a id="method-capi_1117ef09b39579e4"></a>
## `ini_parse_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `string` | `const char *` | Параметр исходного C-объявления. |
| `handler` | `ini_handler` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
INI_API int ini_parse_string ( const char * string , ini_handler handler , void * user )
```

То же, что ini_parse(), но вместо файла принимает string с нулевым завершением и данными INI. Полезно для анализа данных INI из сетевого socket или тех, которые уже находятся в memory.

См. документацию в заголовочном файле.

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\inih\ini_parse_string(string := input_string; handler := input_handler; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ini.c:320](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L320) · [ini.h:94](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L94) · [ini.h:97](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L97)


<a id="method-capi_9e33c6ee265ffd85"></a>
## `ini_parse_string_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `string` | `const char *` | Параметр исходного C-объявления. |
| `length` | `size_t` | Параметр исходного C-объявления. |
| `handler` | `ini_handler` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
INI_API int ini_parse_string_length ( const char * string , size_t length , ini_handler handler , void * user )
```

То же, что ini_parse_string(), но принимает string и ее длину, исключая strlen(). Полезно для анализа данных INI из сетевого socket или тех, которые уже находятся в memory, или для взаимодействия с C++ std::string_view.

См. документацию в заголовочном файле.

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\inih\ini_parse_string_length(string := input_string; length := input_length; handler := input_handler; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ini.c:325](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L325) · [ini.h:99](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L99) · [ini.h:102](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L102)
