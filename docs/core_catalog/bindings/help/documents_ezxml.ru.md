# documents:ezxml — справка по методам

Закреплённая версия исходников: `0.8.6`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_5e5993d402406093"></a>
## `ezxml_add_child`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |
| `off` | `size_t` | Параметр исходного C-объявления. |

```c
ezxml_t ezxml_add_child ( ezxml_t xml , const char * name , size_t off )
```

Добавляет дочерний тег. off — это offset дочернего тега относительно начала символьного содержимого родительского тега. Возвращает дочерний тег.

**Native result:** `ezxml_t`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_add_child(xml := input_xml; name := input_name; off := input_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L890) · [ezxml.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L124) · [ezxml.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L126)


<a id="method-capi_d40db43917262b03"></a>
## `ezxml_attr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Параметр исходного C-объявления. |
| `attr` | `const char *` | Параметр исходного C-объявления. |

```c
const char * ezxml_attr ( ezxml_t xml , const char * attr )
```

возвращает значение запрошенного атрибута тега или NULL, если не найдено

возвращает значение запрошенного атрибута тега или NULL, если не найдено

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_attr(xml := input_xml; attr := input_attr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L75) · [ezxml.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L93) · [ezxml.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L94)


<a id="method-capi_992928b90745f64e"></a>
## `ezxml_child`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |

```c
ezxml_t ezxml_child ( ezxml_t xml , const char * name )
```

возвращает первый дочерний тег (на один уровень глубже) с заданным именем или NULL, если не найден

**Native result:** `ezxml_t`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_child(xml := input_xml; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L75) · [ezxml.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L77)


<a id="method-capi_23e3cb58bf89e52b"></a>
## `ezxml_cut`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Параметр исходного C-объявления. |

```c
ezxml_t ezxml_cut ( ezxml_t xml )
```

удаляет тег вместе с его подтегами, не освобождая его memory

**Native result:** `ezxml_t`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_cut(xml := input_xml)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L965) · [ezxml.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L150) · [ezxml.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L151)


<a id="method-capi_faee904cba24c597"></a>
## `ezxml_error`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Параметр исходного C-объявления. |

```c
const char * ezxml_error ( ezxml_t xml )
```

возвращает сообщение об ошибке parser или пустую string, если ее нет

вернуть сообщение об ошибке parser или пустую string, если ее нет

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_error(xml := input_xml)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L826) · [ezxml.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L115) · [ezxml.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L116)


<a id="method-capi_29727c81456c35c2"></a>
## `ezxml_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Параметр исходного C-объявления. |

```c
void ezxml_free ( ezxml_t xml )
```

освобождает memory, выделенную для structure ezxml

освободить memory, выделенную для structure ezxml

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_free(xml := input_xml)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L783) · [ezxml.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L112) · [ezxml.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L113)


<a id="method-capi_e15635c914c8e95e"></a>
## `ezxml_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
ezxml_t ezxml_get ( ezxml_t xml , ... )
```

Обходит структуру ezxml для получения определенного вложенного тега. Принимает список имен и index тегов переменной длины. Список argument должен завершаться либо index -1, либо именем пустого строкового тега. Пример: title = ezxml_get(library, "shelf", 0, "book", 2, "title", -1); . Возвращает название третьей книги на первой полке библиотеки. Возвращает NULL, если не найдено.

**Native result:** `ezxml_t`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [ezxml.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L96) · [ezxml.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L102)


<a id="method-capi_e808c9fb7010b0a3"></a>
## `ezxml_idx`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Параметр исходного C-объявления. |
| `idx` | `int` | Параметр исходного C-объявления. |

```c
ezxml_t ezxml_idx ( ezxml_t xml , int idx )
```

Возвращает N-й тег с тем же именем в том же разделе на той же глубине или NULL, если он не найден. index 0 возвращает указанный тег.

возвращает N-й тег с тем же именем в том же подразделе или NULL, если не найден

**Native result:** `ezxml_t`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_idx(xml := input_xml; idx := input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L67) · [ezxml.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L83) · [ezxml.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L85)


<a id="method-capi_6f2046823b043242"></a>
## `ezxml_insert`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Параметр исходного C-объявления. |
| `dest` | `ezxml_t` | Параметр исходного C-объявления. |
| `off` | `size_t` | Параметр исходного C-объявления. |

```c
ezxml_t ezxml_insert ( ezxml_t xml , ezxml_t dest , size_t off )
```

вставляет существующий тег в structure ezxml

**Native result:** `ezxml_t`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_insert(xml := input_xml; dest := input_dest; off := input_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L848) · [ezxml.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L153) · [ezxml.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L154)


<a id="method-capi_9bc2d779acaa09fb"></a>
## `ezxml_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | Параметр исходного C-объявления. |

```c
ezxml_t ezxml_new ( const char * name )
```

возвращает новую пустую structure ezxml с заданным именем корневого тега

**Native result:** `ezxml_t`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_new(name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L833) · [ezxml.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L118) · [ezxml.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L119)


<a id="method-capi_e05c0ef009c8dde9"></a>
## `ezxml_parse_fd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fd` | `int` | Параметр исходного C-объявления. |

```c
ezxml_t ezxml_parse_fd ( int fd )
```

Обертка для ezxml_parse_str(), принимающая file descriptor. Первые попытки сопоставить файл с memory. В противном случае файл считывается в memory. Возвращает NULL в случае сбоя.

**Native result:** `ezxml_t`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_parse_fd(fd := input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L623) · [ezxml.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L62) · [ezxml.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L65)


<a id="method-capi_465a455d60beba97"></a>
## `ezxml_parse_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `const char *` | Параметр исходного C-объявления. |

```c
ezxml_t ezxml_parse_file ( const char * file )
```

оболочка для ezxml_parse_fd(), которая принимает имя файла

оболочка для ezxml_parse_fd, принимающая имя файла

**Native result:** `ezxml_t`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_parse_file(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L655) · [ezxml.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L67) · [ezxml.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L68)


<a id="method-capi_1db9d26b8a0fa878"></a>
## `ezxml_parse_fp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fp` | `FILE *` | Параметр исходного C-объявления. |

```c
ezxml_t ezxml_parse_fp ( FILE * fp )
```

Обертка для ezxml_parse_str(), принимающая файловый stream. Считывает весь stream в memory, а затем анализирует его. Для файлов XML используйте ezxml_parse_file() или ezxml_parse_fd().

**Native result:** `ezxml_t`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_parse_fp(fp := input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L602) · [ezxml.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L70) · [ezxml.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L73)


<a id="method-capi_fda3a8e750816438"></a>
## `ezxml_parse_str`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
ezxml_t ezxml_parse_str ( char * s , size_t len )
```

Учитывая string данных XML и ее длину, анализирует ее и создает structure ezxml. Для повышения эффективности изменяет данные, добавляя нулевые терминаторы и декодируя последовательности амперсандов. Если вы этого не хотите, скопируйте данные и передайте копию. Возвращает NULL в случае ошибки.

проанализировать данную string XML и вернуть structure ezxml

**Native result:** `ezxml_t`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_parse_str(s := input_s; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L469) · [ezxml.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L56) · [ezxml.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L60)


<a id="method-capi_98090be0e798bf9f"></a>
## `ezxml_pi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Параметр исходного C-объявления. |
| `target` | `const char *` | Параметр исходного C-объявления. |

```c
const char * * ezxml_pi ( ezxml_t xml , const char * target )
```

возвращает завершенный array инструкций обработки NULL для заданной цели

возвращает array инструкций обработки с нулевым завершением для заданной цели

**Native result:** `const char * *`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_pi(xml := input_xml; target := input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L122) · [ezxml.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L108) · [ezxml.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L110)


<a id="method-capi_de5b4a1fa60dd301"></a>
## `ezxml_set_attr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |
| `value` | `const char *` | Параметр исходного C-объявления. |

```c
ezxml_t ezxml_set_attr ( ezxml_t xml , const char * name , const char * value )
```

Устанавливает данный атрибут тега или добавляет новый атрибут, если он не найден. Значение NULL удалит указанный атрибут. Возвращает указанный тег.

**Native result:** `ezxml_t`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_set_attr(xml := input_xml; name := input_name; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L916) · [ezxml.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L139) · [ezxml.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L141)


<a id="method-capi_bbe2b58e6c125af7"></a>
## `ezxml_set_flag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Параметр исходного C-объявления. |
| `flag` | `short` | Параметр исходного C-объявления. |

```c
ezxml_t ezxml_set_flag ( ezxml_t xml , short flag )
```

устанавливает flag для данного тега и возвращает тег

**Native result:** `ezxml_t`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_set_flag(xml := input_xml; flag := input_flag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L958) · [ezxml.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L147) · [ezxml.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L148)


<a id="method-capi_d1e703225cac16c7"></a>
## `ezxml_set_txt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Параметр исходного C-объявления. |
| `txt` | `const char *` | Параметр исходного C-объявления. |

```c
ezxml_t ezxml_set_txt ( ezxml_t xml , const char * txt )
```

устанавливает символьное содержимое для данного тега и возвращает тег

**Native result:** `ezxml_t`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_set_txt(xml := input_xml; txt := input_txt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L906) · [ezxml.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L132) · [ezxml.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L133)


<a id="method-capi_3f78ca0b18a71760"></a>
## `ezxml_toxml`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Параметр исходного C-объявления. |

```c
char * ezxml_toxml ( ezxml_t xml )
```

Преобразует structure ezxml обратно в xml. Возвращает string данных XML, которую необходимо освободить.

**Native result:** `char *`.

**Форма вызова:**

```lm2
document\markup\ezxml\ezxml_toxml(xml := input_xml)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ezxml.c:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L743) · [ezxml.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L104) · [ezxml.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L106)
