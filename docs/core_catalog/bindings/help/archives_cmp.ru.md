# archives:cmp — справка по методам

Закреплённая версия исходников: `v20`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_3fede6602bf80f33"></a>
## `cmp_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `buf` | `@` | Прикладное состояние ввода-вывода, записываемое в ctx.buf для callbacks чтения, пропуска и записи. † |
| `read` | `cmp_reader` | Callback, читающий запрошенное число байтов через контекст CMP. † |
| `skip` | `cmp_skipper` | Callback, пропускающий запрошенное число входных байтов. † |
| `write` | `cmp_writer` | Callback, записывающий переданные байты через контекст CMP. † |

```c
void cmp_init ( cmp_ctx_t * ctx , void * buf , cmp_reader read , cmp_skipper skip , cmp_writer write )
```

Инициализирует context CMP.

Если вы не собираетесь читать, `read` может быть NULL, но вызов function `*read*` приведет к сбою; чека нет.

`skip` может быть NULL, и в этом случае function пропуска будут использовать `read`.

Если вы не собираетесь писать, `write` может быть NULL, но вызов function `*write*` приведет к сбою; чека нет.

**Нативный результат:** `void`.

**Форма вызова [`cmp_init`](../document.lm2#L1139):**

```lm2
document\binary\cmp\cmp_init(input_ctx input_buf input_read input_skip input_write)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-789)

Источник: [cmp.h:126](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L126) · [cmp.h:137](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L137)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_init](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L137)


<a id="method-capi_08f8746b69de6589"></a>
## `cmp_mp_version`

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint32_t`.

```c
uint32_t cmp_mp_version ( void )
```

Возвращает версию MessagePack, используемую CMP.

**Нативный результат:** `uint32_t`.

**Форма вызова [`cmp_mp_version`](../document.lm2#L2157):**

```lm2
document\binary\cmp\cmp_mp_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [cmp.c:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-803)

Источник: [cmp.h:144](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L144) · [cmp.h:145](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L145)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_mp_version](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L145)


<a id="method-capi_a349d6df85ff3434"></a>
## `cmp_object_as_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `size` | `@uint32_t` | Место для записи числа элементов из заголовка массива MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_array ( const cmp_object_t * obj , uint32_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_array`](../document.lm2#L2099):**

```lm2
document\binary\cmp\cmp_object_as_array(input_obj input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3467)

Источник: [cmp.h:546](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L546)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_array](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L546)


<a id="method-capi_3f4e9f8a777e8c8f"></a>
## `cmp_object_as_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `size` | `@uint32_t` | Место для записи длины данных в байтах из заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_bin ( const cmp_object_t * obj , uint32_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_bin`](../document.lm2#L2105):**

```lm2
document\binary\cmp\cmp_object_as_bin(input_obj input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3455)

Источник: [cmp.h:545](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L545)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_bin](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L545)


<a id="method-capi_20e4b5ec0be71f3b"></a>
## `cmp_object_as_bool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `b` | `@native_bool` | Место для записи декодированного значения MessagePack: логическое значение. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_bool ( const cmp_object_t * obj , bool * b )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_bool`](../document.lm2#L2064):**

```lm2
document\binary\cmp\cmp_object_as_bool(input_obj input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3429)

Источник: [cmp.h:543](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L543)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_bool](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L543)


<a id="method-capi_b55fc75e15ec4e10"></a>
## `cmp_object_as_char`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `c` | `@int8_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_char ( const cmp_object_t * obj , int8_t * c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_char`](../document.lm2#L2038):**

```lm2
document\binary\cmp\cmp_object_as_char(input_obj input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3223)

Источник: [cmp.h:531](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L531)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_char](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L531)


<a id="method-capi_f663c09d77551222"></a>
## `cmp_object_as_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `d` | `@double` | Место для записи декодированного значения MessagePack: число с плавающей точкой. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_double ( const cmp_object_t * obj , double * d )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_double`](../document.lm2#L1972):**

```lm2
document\binary\cmp\cmp_object_as_double(input_obj input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3419)

Источник: [cmp.h:542](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L542)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_double](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L542)


<a id="method-capi_099616cade140962"></a>
## `cmp_object_as_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |
| `size` | `@uint32_t` | Место для записи длины данных в байтах из заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_ext ( const cmp_object_t * obj , int8_t * type , uint32_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_ext`](../document.lm2#L2052):**

```lm2
document\binary\cmp\cmp_object_as_ext(input_obj input_type input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3491)

Источник: [cmp.h:548](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L548)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_ext](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L548)


<a id="method-capi_6b360e7e2776082f"></a>
## `cmp_object_as_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `f` | `@float` | Место для записи декодированного значения MessagePack: число с плавающей точкой. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_float ( const cmp_object_t * obj , float * f )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_float`](../document.lm2#L1984):**

```lm2
document\binary\cmp\cmp_object_as_float(input_obj input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3410)

Источник: [cmp.h:541](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L541)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_float](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L541)


<a id="method-capi_d80f076aa2057ba9"></a>
## `cmp_object_as_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `i` | `@int32_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_int ( const cmp_object_t * obj , int32_t * i )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_int`](../document.lm2#L2008):**

```lm2
document\binary\cmp\cmp_object_as_int(input_obj input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3269)

Источник: [cmp.h:533](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L533)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_int](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L533)


<a id="method-capi_0fc31368ad0faa54"></a>
## `cmp_object_as_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `d` | `@int64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_long ( const cmp_object_t * obj , int64_t * d )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_long`](../document.lm2#L2020):**

```lm2
document\binary\cmp\cmp_object_as_long(input_obj input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3301)

Источник: [cmp.h:534](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L534)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_long](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L534)


<a id="method-capi_1b573a2e8fa7660f"></a>
## `cmp_object_as_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `size` | `@uint32_t` | Место для записи числа пар ключ/значение из заголовка map MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_map ( const cmp_object_t * obj , uint32_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_map`](../document.lm2#L2111):**

```lm2
document\binary\cmp\cmp_object_as_map(input_obj input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3479)

Источник: [cmp.h:547](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L547)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_map](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L547)


<a id="method-capi_d654b1afb8f02b91"></a>
## `cmp_object_as_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `s` | `@int16_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_short ( const cmp_object_t * obj , int16_t * s )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_short`](../document.lm2#L1996):**

```lm2
document\binary\cmp\cmp_object_as_short(input_obj input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3243)

Источник: [cmp.h:532](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L532)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_short](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L532)


<a id="method-capi_442eb744dfa1c7d2"></a>
## `cmp_object_as_sinteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `d` | `@int64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_sinteger ( const cmp_object_t * obj , int64_t * d )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_sinteger`](../document.lm2#L2026):**

```lm2
document\binary\cmp\cmp_object_as_sinteger(input_obj input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3339)

Источник: [cmp.h:535](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L535)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_sinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L535)


<a id="method-capi_fa39518565586329"></a>
## `cmp_object_as_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `size` | `@uint32_t` | Место для записи длины данных в байтах из заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_str ( const cmp_object_t * obj , uint32_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_str`](../document.lm2#L2117):**

```lm2
document\binary\cmp\cmp_object_as_str(input_obj input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3442)

Источник: [cmp.h:544](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L544)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_str](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L544)


<a id="method-capi_3007fc834a02c3ff"></a>
## `cmp_object_as_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `c` | `@uint8_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_uchar ( const cmp_object_t * obj , uint8_t * c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_uchar`](../document.lm2#L2147):**

```lm2
document\binary\cmp\cmp_object_as_uchar(input_obj input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3343)

Источник: [cmp.h:536](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L536)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_uchar](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L536)


<a id="method-capi_883053314cf11aa8"></a>
## `cmp_object_as_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `i` | `@uint32_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_uint ( const cmp_object_t * obj , uint32_t * i )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_uint`](../document.lm2#L2088):**

```lm2
document\binary\cmp\cmp_object_as_uint(input_obj input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3368)

Источник: [cmp.h:538](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L538)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_uint](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L538)


<a id="method-capi_fdcd079d931ab1d3"></a>
## `cmp_object_as_uinteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `u` | `@uint64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_uinteger ( const cmp_object_t * obj , uint64_t * u )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_uinteger`](../document.lm2#L2129):**

```lm2
document\binary\cmp\cmp_object_as_uinteger(input_obj input_u)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3405)

Источник: [cmp.h:540](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L540)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_uinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L540)


<a id="method-capi_6d6babbc95cdf40b"></a>
## `cmp_object_as_ulong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `u` | `@uint64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_ulong ( const cmp_object_t * obj , uint64_t * u )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_ulong`](../document.lm2#L2135):**

```lm2
document\binary\cmp\cmp_object_as_ulong(input_obj input_u)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3385)

Источник: [cmp.h:539](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L539)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_ulong](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L539)


<a id="method-capi_6a6599d19c1ae86e"></a>
## `cmp_object_as_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `s` | `@uint16_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_ushort ( const cmp_object_t * obj , uint16_t * s )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_ushort`](../document.lm2#L2076):**

```lm2
document\binary\cmp\cmp_object_as_ushort(input_obj input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3354)

Источник: [cmp.h:537](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L537)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_as_ushort](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L537)


<a id="method-capi_91b77528e98c2eed"></a>
## `cmp_object_is_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_array ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_array`](../document.lm2#L2218):**

```lm2
document\binary\cmp\cmp_object_is_array(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3185)

Источник: [cmp.h:527](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L527)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_array](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L527)


<a id="method-capi_f72b4aa6c9a1cfce"></a>
## `cmp_object_is_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_bin ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_bin`](../document.lm2#L2223):**

```lm2
document\binary\cmp\cmp_object_is_bin(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3174)

Источник: [cmp.h:526](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L526)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_bin](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L526)


<a id="method-capi_00fbcc382aa185d3"></a>
## `cmp_object_is_bool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_bool ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_bool`](../document.lm2#L2228):**

```lm2
document\binary\cmp\cmp_object_is_bool(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3155)

Источник: [cmp.h:524](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L524)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_bool](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L524)


<a id="method-capi_ad8d08967e7cc141"></a>
## `cmp_object_is_char`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_char ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_char`](../document.lm2#L2233):**

```lm2
document\binary\cmp\cmp_object_is_char(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3033)

Источник: [cmp.h:511](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L511)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_char](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L511)


<a id="method-capi_56eefb40807336ef"></a>
## `cmp_object_is_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_double ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_double`](../document.lm2#L2238):**

```lm2
document\binary\cmp\cmp_object_is_double(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3141)

Источник: [cmp.h:522](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L522)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_double](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L522)


<a id="method-capi_01aefe347850432f"></a>
## `cmp_object_is_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_ext ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_ext`](../document.lm2#L2243):**

```lm2
document\binary\cmp\cmp_object_is_ext(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3207)

Источник: [cmp.h:529](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L529)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_ext](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L529)


<a id="method-capi_92faedb4bd201a55"></a>
## `cmp_object_is_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_float ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_float`](../document.lm2#L2248):**

```lm2
document\binary\cmp\cmp_object_is_float(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3134)

Источник: [cmp.h:521](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L521)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_float](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L521)


<a id="method-capi_17b1de9630b7c7c5"></a>
## `cmp_object_is_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_int ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_int`](../document.lm2#L2253):**

```lm2
document\binary\cmp\cmp_object_is_int(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3054)

Источник: [cmp.h:513](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L513)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_int](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L513)


<a id="method-capi_46221a274e9be8e1"></a>
## `cmp_object_is_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | pointer на инициализированный cmp_object_t, тег type которого проверяется. object не изменен. |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_long ( const cmp_object_t * obj )
```

Проверьте тег type уже декодированного object MessagePack. Предикат принимает integer кодировки со знаком NEGATIVE_FIXNUM, SINT8, SINT16, SINT32  и SINT64. Он не считывает byte из stream и не преобразует сохраненное значение.

**Результат:** true для пяти кодировок целых чисел со знаком, перечисленных выше; false для всех остальных тегов type, включая unsigned кодировки.

**Пример использования C:**

```c
cmp_object_t object = {0};
object.type = CMP_TYPE_SINT32;
object.as.s32 = 42;
bool is_signed = cmp_object_is_long(&object); /* true */
```

Пример использования на основе закреплённой реализации и открытого описания field object. Все читаемые field инициализированы. В рамках проверок адаптеров LMX пример не запускался.

**Форма вызова [`cmp_object_is_long`](../document.lm2#L2264):**

```lm2
document\binary\cmp\cmp_object_is_long(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3066)

Источник: [cmp.c:3066](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.c#L3066) · [cmp.h:514](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L514)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_long](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L514)


<a id="method-capi_21d879cc75dcaa27"></a>
## `cmp_object_is_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_map ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_map`](../document.lm2#L2269):**

```lm2
document\binary\cmp\cmp_object_is_map(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3196)

Источник: [cmp.h:528](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L528)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_map](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L528)


<a id="method-capi_6a53fb22002fd686"></a>
## `cmp_object_is_nil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_nil ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_nil`](../document.lm2#L2274):**

```lm2
document\binary\cmp\cmp_object_is_nil(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3148)

Источник: [cmp.h:523](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L523)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_nil](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L523)


<a id="method-capi_b1f5869b26b1c635"></a>
## `cmp_object_is_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_short ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_short`](../document.lm2#L2279):**

```lm2
document\binary\cmp\cmp_object_is_short(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3043)

Источник: [cmp.h:512](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L512)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_short](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L512)


<a id="method-capi_41246de74ca34323"></a>
## `cmp_object_is_sinteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_sinteger ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_sinteger`](../document.lm2#L2284):**

```lm2
document\binary\cmp\cmp_object_is_sinteger(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3079)

Источник: [cmp.h:515](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L515)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_sinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L515)


<a id="method-capi_1ac5dff37f26a81e"></a>
## `cmp_object_is_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_str ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_str`](../document.lm2#L2289):**

```lm2
document\binary\cmp\cmp_object_is_str(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3162)

Источник: [cmp.h:525](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L525)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_str](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L525)


<a id="method-capi_7bba487c44e95017"></a>
## `cmp_object_is_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_uchar ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_uchar`](../document.lm2#L2294):**

```lm2
document\binary\cmp\cmp_object_is_uchar(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3083)

Источник: [cmp.h:516](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L516)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_uchar](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L516)


<a id="method-capi_b0b69161659ae720"></a>
## `cmp_object_is_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_uint ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_uint`](../document.lm2#L2299):**

```lm2
document\binary\cmp\cmp_object_is_uint(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3105)

Источник: [cmp.h:518](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L518)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_uint](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L518)


<a id="method-capi_a63029ee591e75fe"></a>
## `cmp_object_is_uinteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_uinteger ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_uinteger`](../document.lm2#L2304):**

```lm2
document\binary\cmp\cmp_object_is_uinteger(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3130)

Источник: [cmp.h:520](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L520)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_uinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L520)


<a id="method-capi_ff0157105cb8d1d3"></a>
## `cmp_object_is_ulong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_ulong ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_ulong`](../document.lm2#L2309):**

```lm2
document\binary\cmp\cmp_object_is_ulong(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3117)

Источник: [cmp.h:519](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L519)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_ulong](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L519)


<a id="method-capi_d1e4a15e0b84f446"></a>
## `cmp_object_is_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_ushort ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_ushort`](../document.lm2#L2314):**

```lm2
document\binary\cmp\cmp_object_is_ushort(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3093)

Источник: [cmp.h:517](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L517)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_is_ushort](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L517)


<a id="method-capi_e546ee344773b4e7"></a>
## `cmp_object_to_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `data` | `@` | Буфер для строки, бинарных данных или расширения MessagePack, читаемых через ctx. † |
| `buf_size` | `uint32_t` | Вместимость data в байтах; при извлечении строки нужно место для завершающего нулевого байта. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_to_bin ( cmp_ctx_t * ctx , const cmp_object_t * obj , void * data , uint32_t buf_size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_to_bin`](../document.lm2#L1253):**

```lm2
document\binary\cmp\cmp_object_to_bin(input_ctx input_obj input_data input_buf_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3536)

Источник: [cmp.h:551](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L551)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_to_bin](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L551)


<a id="method-capi_052002edec359ef7"></a>
## `cmp_object_to_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `data` | `@char` | Буфер для строки, бинарных данных или расширения MessagePack, читаемых через ctx. † |
| `buf_size` | `uint32_t` | Вместимость data в байтах; при извлечении строки нужно место для завершающего нулевого байта. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_to_str ( cmp_ctx_t * ctx , const cmp_object_t * obj , char * data , uint32_t buf_size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_to_str`](../document.lm2#L1269):**

```lm2
document\binary\cmp\cmp_object_to_str(input_ctx input_obj input_data input_buf_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:3509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3509)

Источник: [cmp.h:550](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L550)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_object_to_str](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L550)


<a id="method-capi_22f8817c61e3d3ba"></a>
## `cmp_read_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `@uint32_t` | Место для записи числа элементов из заголовка массива MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_array ( cmp_ctx_t * ctx , uint32_t * size )
```

Считывает array из бэкэнда

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_array`](../document.lm2#L1647):**

```lm2
document\binary\cmp\cmp_read_array(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2416)

Источник: [cmp.h:311](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L311) · [cmp.h:312](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L312)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_array](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L312)


<a id="method-capi_7220f2a38690864d"></a>
## `cmp_read_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `@` | Буфер для строки, бинарных данных или расширения MessagePack, читаемых через ctx. † |
| `size` | `@uint32_t` | На входе — вместимость data в байтах; после успешного чтения — длина данных. Для строки также нужно место для завершающего нуля. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_bin ( cmp_ctx_t * ctx , void * data , uint32_t * size )
```

Считывает упакованные двоичные данные с серверной части.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_bin`](../document.lm2#L1154):**

```lm2
document\binary\cmp\cmp_read_bin(input_ctx input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2396)

Источник: [cmp.h:308](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L308) · [cmp.h:309](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L309)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_bin](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L309)


<a id="method-capi_84ad69c964891e61"></a>
## `cmp_read_bin_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `@uint32_t` | Место для записи длины данных в байтах из заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_bin_size ( cmp_ctx_t * ctx , uint32_t * size )
```

Считывает размер упакованных двоичных данных с серверной части.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_bin_size`](../document.lm2#L1654):**

```lm2
document\binary\cmp\cmp_read_bin_size(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2378)

Источник: [cmp.h:305](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L305) · [cmp.h:306](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L306)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_bin_size](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L306)


<a id="method-capi_84d40b2abdd0f6e5"></a>
## `cmp_read_bool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `b` | `@native_bool` | Место для записи декодированного значения MessagePack: логическое значение. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_bool ( cmp_ctx_t * ctx , bool * b )
```

Считывает boolean значение из бэкэнда

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_bool`](../document.lm2#L1597):**

```lm2
document\binary\cmp\cmp_read_bool(input_ctx input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2298)

Источник: [cmp.h:287](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L287) · [cmp.h:288](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L288)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_bool](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L288)


<a id="method-capi_83de7996539440de"></a>
## `cmp_read_bool_as_u8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `b` | `@uint8_t` | Место для записи декодированного значения MessagePack: логическое значение. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_bool_as_u8 ( cmp_ctx_t * ctx , uint8_t * b )
```

Считывает boolean значение как unsigned char из серверной части; это полезно, если ваше приложение использует другой boolean type.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_bool_as_u8`](../document.lm2#L1713):**

```lm2
document\binary\cmp\cmp_read_bool_as_u8(input_ctx input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2317)

Источник: [cmp.h:290](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L290) · [cmp.h:294](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L294)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_bool_as_u8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L294)


<a id="method-capi_10dc3be6cc15a17a"></a>
## `cmp_read_char`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `c` | `@int8_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_char ( cmp_ctx_t * ctx , int8_t * c )
```

Считывает integer со знаком, которое помещается в число char со знаком.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_char`](../document.lm2#L1382):**

```lm2
document\binary\cmp\cmp_read_char(input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1862)

Источник: [cmp.h:246](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L246) · [cmp.h:247](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L247)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_char](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L247)


<a id="method-capi_cd203e526f8457d0"></a>
## `cmp_read_decimal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `d` | `@double` | Место для записи декодированного значения MessagePack: число с плавающей точкой. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_decimal ( cmp_ctx_t * ctx , double * d )
```

Считывает значение с плавающей запятой (одинарной или с точностью double) из серверной части.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_decimal`](../document.lm2#L1282):**

```lm2
document\binary\cmp\cmp_read_decimal(input_ctx input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2265)

Источник: [cmp.h:276](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L276) · [cmp.h:281](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L281)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_decimal](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L281)


<a id="method-capi_3d74fceccddab0d3"></a>
## `cmp_read_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `d` | `@double` | Место для записи декодированного значения MessagePack: число с плавающей точкой. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_double ( cmp_ctx_t * ctx , double * d )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_double`](../document.lm2#L1288):**

```lm2
document\binary\cmp\cmp_read_double(input_ctx input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2249)

Источник: [cmp.h:484](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L484)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_double](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L484)


<a id="method-capi_8a0537806914a32c"></a>
## `cmp_read_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |
| `size` | `@uint32_t` | Место для записи длины данных расширения в байтах; data должен вмещать эти данные. † |
| `data` | `@` | Буфер для строки, бинарных данных или расширения MessagePack, читаемых через ctx. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_ext ( cmp_ctx_t * ctx , int8_t * type , uint32_t * size , void * data )
```

Считывает расширенный type из серверной части

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_ext`](../document.lm2#L1546):**

```lm2
document\binary\cmp\cmp_read_ext(input_ctx input_type input_size input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2690)

Источник: [cmp.h:320](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L320) · [cmp.h:321](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L321)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_ext](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L321)


<a id="method-capi_2bb7e4a7d205b27a"></a>
## `cmp_read_ext16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |
| `size` | `@uint16_t` | Место для записи длины данных расширения в байтах; data должен вмещать эти данные. † |
| `data` | `@` | Буфер для строки, бинарных данных или расширения MessagePack, читаемых через ctx. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_ext16 ( cmp_ctx_t * ctx , int8_t * type , uint16_t * size , void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_ext16`](../document.lm2#L1507):**

```lm2
document\binary\cmp\cmp_read_ext16(input_ctx input_type input_size input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2627)

Источник: [cmp.h:501](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L501)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_ext16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L501)


<a id="method-capi_b59c60a9923f76a9"></a>
## `cmp_read_ext16_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |
| `size` | `@uint16_t` | Место для записи длины данных в байтах из заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_ext16_marker ( cmp_ctx_t * ctx , int8_t * type , uint16_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_ext16_marker`](../document.lm2#L1491):**

```lm2
document\binary\cmp\cmp_read_ext16_marker(input_ctx input_type input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2610)

Источник: [cmp.h:500](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L500)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_ext16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L500)


<a id="method-capi_129ac3d148b97f9c"></a>
## `cmp_read_ext32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |
| `size` | `@uint32_t` | Место для записи длины данных расширения в байтах; data должен вмещать эти данные. † |
| `data` | `@` | Буфер для строки, бинарных данных или расширения MessagePack, читаемых через ctx. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_ext32 ( cmp_ctx_t * ctx , int8_t * type , uint32_t * size , void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_ext32`](../document.lm2#L1554):**

```lm2
document\binary\cmp\cmp_read_ext32(input_ctx input_type input_size input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2655)

Источник: [cmp.h:503](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L503)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_ext32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L503)


<a id="method-capi_3cee855ee91387f2"></a>
## `cmp_read_ext32_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |
| `size` | `@uint32_t` | Место для записи длины данных в байтах из заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_ext32_marker ( cmp_ctx_t * ctx , int8_t * type , uint32_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_ext32_marker`](../document.lm2#L1521):**

```lm2
document\binary\cmp\cmp_read_ext32_marker(input_ctx input_type input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2638)

Источник: [cmp.h:502](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L502)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_ext32_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L502)


<a id="method-capi_60f435cd58d7a79c"></a>
## `cmp_read_ext8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |
| `size` | `@uint8_t` | Место для записи длины данных расширения в байтах; data должен вмещать эти данные. † |
| `data` | `@` | Буфер для строки, бинарных данных или расширения MessagePack, читаемых через ctx. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_ext8 ( cmp_ctx_t * ctx , int8_t * type , uint8_t * size , void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_ext8`](../document.lm2#L1584):**

```lm2
document\binary\cmp\cmp_read_ext8(input_ctx input_type input_size input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2599)

Источник: [cmp.h:499](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L499)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_ext8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L499)


<a id="method-capi_54b7c40f758854bd"></a>
## `cmp_read_ext8_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |
| `size` | `@uint8_t` | Место для записи длины данных в байтах из заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_ext8_marker ( cmp_ctx_t * ctx , int8_t * type , uint8_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_ext8_marker`](../document.lm2#L1568):**

```lm2
document\binary\cmp\cmp_read_ext8_marker(input_ctx input_type input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2582)

Источник: [cmp.h:498](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L498)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_ext8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L498)


<a id="method-capi_fef7bf9cb72772a6"></a>
## `cmp_read_ext_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |
| `size` | `@uint32_t` | Место для записи длины данных в байтах из заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_ext_marker ( cmp_ctx_t * ctx , int8_t * type , uint32_t * size )
```

Считывает маркер расширенного type из серверной части.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_ext_marker`](../document.lm2#L1529):**

```lm2
document\binary\cmp\cmp_read_ext_marker(input_ctx input_type input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2666)

Источник: [cmp.h:317](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L317) · [cmp.h:318](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L318)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_ext_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L318)


<a id="method-capi_2926223a009f50f0"></a>
## `cmp_read_fixext1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |
| `data` | `@` | Буфер для строки, бинарных данных или расширения MessagePack, читаемых через ctx. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_fixext1 ( cmp_ctx_t * ctx , int8_t * type , void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_fixext1`](../document.lm2#L1449):**

```lm2
document\binary\cmp\cmp_read_fixext1(input_ctx input_type input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2467)

Источник: [cmp.h:488](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L488)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_fixext1](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L488)


<a id="method-capi_8f2b5e983bb08fc5"></a>
## `cmp_read_fixext16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |
| `data` | `@` | Буфер для строки, бинарных данных или расширения MessagePack, читаемых через ctx. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_fixext16 ( cmp_ctx_t * ctx , int8_t * type , void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_fixext16`](../document.lm2#L1456):**

```lm2
document\binary\cmp\cmp_read_fixext16(input_ctx input_type input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2571)

Источник: [cmp.h:496](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L496)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_fixext16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L496)


<a id="method-capi_a90b7bcad1e71f92"></a>
## `cmp_read_fixext16_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_fixext16_marker ( cmp_ctx_t * ctx , int8_t * type )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_fixext16_marker`](../document.lm2#L1411):**

```lm2
document\binary\cmp\cmp_read_fixext16_marker(input_ctx input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2556)

Источник: [cmp.h:495](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L495)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_fixext16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L495)


<a id="method-capi_d079766e66ff1e7e"></a>
## `cmp_read_fixext1_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_fixext1_marker ( cmp_ctx_t * ctx , int8_t * type )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_fixext1_marker`](../document.lm2#L1417):**

```lm2
document\binary\cmp\cmp_read_fixext1_marker(input_ctx input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2452)

Источник: [cmp.h:487](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L487)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_fixext1_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L487)


<a id="method-capi_7ba8c85e586a504e"></a>
## `cmp_read_fixext2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |
| `data` | `@` | Буфер для строки, бинарных данных или расширения MessagePack, читаемых через ctx. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_fixext2 ( cmp_ctx_t * ctx , int8_t * type , void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_fixext2`](../document.lm2#L1463):**

```lm2
document\binary\cmp\cmp_read_fixext2(input_ctx input_type input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2493)

Источник: [cmp.h:490](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L490)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_fixext2](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L490)


<a id="method-capi_849012147dd26c29"></a>
## `cmp_read_fixext2_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_fixext2_marker ( cmp_ctx_t * ctx , int8_t * type )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_fixext2_marker`](../document.lm2#L1423):**

```lm2
document\binary\cmp\cmp_read_fixext2_marker(input_ctx input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2478)

Источник: [cmp.h:489](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L489)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_fixext2_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L489)


<a id="method-capi_6b913f724dc83d07"></a>
## `cmp_read_fixext4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |
| `data` | `@` | Буфер для строки, бинарных данных или расширения MessagePack, читаемых через ctx. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_fixext4 ( cmp_ctx_t * ctx , int8_t * type , void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_fixext4`](../document.lm2#L1470):**

```lm2
document\binary\cmp\cmp_read_fixext4(input_ctx input_type input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2519)

Источник: [cmp.h:492](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L492)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_fixext4](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L492)


<a id="method-capi_2e2daa0b1e32d56f"></a>
## `cmp_read_fixext4_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_fixext4_marker ( cmp_ctx_t * ctx , int8_t * type )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_fixext4_marker`](../document.lm2#L1429):**

```lm2
document\binary\cmp\cmp_read_fixext4_marker(input_ctx input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2504)

Источник: [cmp.h:491](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L491)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_fixext4_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L491)


<a id="method-capi_a53d847888eb325b"></a>
## `cmp_read_fixext8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |
| `data` | `@` | Буфер для строки, бинарных данных или расширения MessagePack, читаемых через ctx. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_fixext8 ( cmp_ctx_t * ctx , int8_t * type , void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_fixext8`](../document.lm2#L1477):**

```lm2
document\binary\cmp\cmp_read_fixext8(input_ctx input_type input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2545)

Источник: [cmp.h:494](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L494)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_fixext8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L494)


<a id="method-capi_2e4ec09e597106dd"></a>
## `cmp_read_fixext8_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_fixext8_marker ( cmp_ctx_t * ctx , int8_t * type )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_fixext8_marker`](../document.lm2#L1435):**

```lm2
document\binary\cmp\cmp_read_fixext8_marker(input_ctx input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2530)

Источник: [cmp.h:493](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L493)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_fixext8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L493)


<a id="method-capi_91e58b5bb6d7beff"></a>
## `cmp_read_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `f` | `@float` | Место для записи декодированного значения MessagePack: число с плавающей точкой. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_float ( cmp_ctx_t * ctx , float * f )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_float`](../document.lm2#L1300):**

```lm2
document\binary\cmp\cmp_read_float(input_ctx input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2233)

Источник: [cmp.h:483](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L483)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_float](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L483)


<a id="method-capi_3514fd0c28e1008c"></a>
## `cmp_read_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `i` | `@int32_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_int ( cmp_ctx_t * ctx , int32_t * i )
```

Считывает integer со знаком, которое помещается в число int со знаком.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_int`](../document.lm2#L1332):**

```lm2
document\binary\cmp\cmp_read_int(input_ctx input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1920)

Источник: [cmp.h:252](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L252) · [cmp.h:253](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L253)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_int](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L253)


<a id="method-capi_1b54c8c3fd10a8d6"></a>
## `cmp_read_integer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `d` | `@int64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_integer ( cmp_ctx_t * ctx , int64_t * d )
```

Читает integer со знаком

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_integer`](../document.lm2#L1351):**

```lm2
document\binary\cmp\cmp_read_integer(input_ctx input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2002)

Источник: [cmp.h:258](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L258) · [cmp.h:259](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L259)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_integer](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L259)


<a id="method-capi_66826444ede93677"></a>
## `cmp_read_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `d` | `@int64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_long ( cmp_ctx_t * ctx , int64_t * d )
```

Считывает integer со знаком, которое помещается внутри длинного числа со знаком.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_long`](../document.lm2#L1358):**

```lm2
document\binary\cmp\cmp_read_long(input_ctx input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1958)

Источник: [cmp.h:255](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L255) · [cmp.h:256](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L256)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_long](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L256)


<a id="method-capi_2240241f04c0eaf3"></a>
## `cmp_read_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `@uint32_t` | Место для записи числа пар ключ/значение из заголовка map MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_map ( cmp_ctx_t * ctx , uint32_t * size )
```

Считывает карту из бэкэнда

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_map`](../document.lm2#L1661):**

```lm2
document\binary\cmp\cmp_read_map(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2434)

Источник: [cmp.h:314](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L314) · [cmp.h:315](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L315)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_map](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L315)


<a id="method-capi_8f813f73ae5de48f"></a>
## `cmp_read_nfix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `c` | `@int8_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_nfix ( cmp_ctx_t * ctx , int8_t * c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_nfix`](../document.lm2#L1388):**

```lm2
document\binary\cmp\cmp_read_nfix(input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1770)

Источник: [cmp.h:468](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L468)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_nfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L468)


<a id="method-capi_3a911def11096667"></a>
## `cmp_read_nil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_nil ( cmp_ctx_t * ctx )
```

"Reads" (больше похоже на "skips") значение NULL из серверной части.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_nil`](../document.lm2#L2184):**

```lm2
document\binary\cmp\cmp_read_nil(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2285)

Источник: [cmp.h:284](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L284) · [cmp.h:285](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L285)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_nil](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L285)


<a id="method-capi_a9b0ed096c10b257"></a>
## `cmp_read_object`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `obj` | `@cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_object ( cmp_ctx_t * ctx , cmp_object_t * obj )
```

Считывает object из бэкэнда

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_object`](../document.lm2#L1182):**

```lm2
document\binary\cmp\cmp_read_object(input_ctx input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2701)

Источник: [cmp.h:323](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L323) · [cmp.h:324](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L324)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_object](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L324)


<a id="method-capi_cec189b9f883e14b"></a>
## `cmp_read_pfix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `c` | `@uint8_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_pfix ( cmp_ctx_t * ctx , uint8_t * c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_pfix`](../document.lm2#L1724):**

```lm2
document\binary\cmp\cmp_read_pfix(input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1755)

Источник: [cmp.h:467](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L467)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_pfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L467)


<a id="method-capi_27a175e70d4ebdf1"></a>
## `cmp_read_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `s` | `@int16_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_s16 ( cmp_ctx_t * ctx , int16_t * s )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_s16`](../document.lm2#L1312):**

```lm2
document\binary\cmp\cmp_read_s16(input_ctx input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1817)

Источник: [cmp.h:472](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L472)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_s16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L472)


<a id="method-capi_cbc8f9742152c0c4"></a>
## `cmp_read_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `i` | `@int32_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_s32 ( cmp_ctx_t * ctx , int32_t * i )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_s32`](../document.lm2#L1338):**

```lm2
document\binary\cmp\cmp_read_s32(input_ctx input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1832)

Источник: [cmp.h:473](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L473)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_s32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L473)


<a id="method-capi_0d3ffc3d55f93dea"></a>
## `cmp_read_s64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `l` | `@int64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_s64 ( cmp_ctx_t * ctx , int64_t * l )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_s64`](../document.lm2#L1369):**

```lm2
document\binary\cmp\cmp_read_s64(input_ctx input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1847)

Источник: [cmp.h:474](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L474)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_s64](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L474)


<a id="method-capi_0b04e0e93a8b6347"></a>
## `cmp_read_s8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `c` | `@int8_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_s8 ( cmp_ctx_t * ctx , int8_t * c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_s8`](../document.lm2#L1394):**

```lm2
document\binary\cmp\cmp_read_s8(input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1802)

Источник: [cmp.h:471](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L471)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_s8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L471)


<a id="method-capi_9f5da3766fb9eceb"></a>
## `cmp_read_sfix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `c` | `@int8_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_sfix ( cmp_ctx_t * ctx , int8_t * c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_sfix`](../document.lm2#L1400):**

```lm2
document\binary\cmp\cmp_read_sfix(input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1785)

Источник: [cmp.h:470](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L470)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_sfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L470)


<a id="method-capi_d523b9e2044b9340"></a>
## `cmp_read_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `s` | `@int16_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_short ( cmp_ctx_t * ctx , int16_t * s )
```

Считывает integer со знаком, которое помещается внутри короткого числа со знаком.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_short`](../document.lm2#L1319):**

```lm2
document\binary\cmp\cmp_read_short(input_ctx input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1888)

Источник: [cmp.h:249](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L249) · [cmp.h:250](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L250)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_short](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L250)


<a id="method-capi_504de11b9f9bc047"></a>
## `cmp_read_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `@char` | Буфер для строки, бинарных данных или расширения MessagePack, читаемых через ctx. † |
| `size` | `@uint32_t` | На входе — вместимость data в байтах; после успешного чтения — длина данных. Для строки также нужно место для завершающего нуля. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_str ( cmp_ctx_t * ctx , char * data , uint32_t * size )
```

Считывает string из серверной части; согласно спецификации, данные string должны быть закодированы с помощью UTF-8,.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_str`](../document.lm2#L1169):**

```lm2
document\binary\cmp\cmp_read_str(input_ctx input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2355)

Источник: [cmp.h:299](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L299) · [cmp.h:303](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_str](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L303)


<a id="method-capi_9bb4d90b6f6703fd"></a>
## `cmp_read_str_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `@uint32_t` | Место для записи длины данных в байтах из заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_str_size ( cmp_ctx_t * ctx , uint32_t * size )
```

Считывает размер string из серверной части

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_str_size`](../document.lm2#L1668):**

```lm2
document\binary\cmp\cmp_read_str_size(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2336)

Источник: [cmp.h:296](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L296) · [cmp.h:297](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L297)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_str_size](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L297)


<a id="method-capi_1b61211407a14d2e"></a>
## `cmp_read_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `s` | `@uint16_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_u16 ( cmp_ctx_t * ctx , uint16_t * s )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_u16`](../document.lm2#L1609):**

```lm2
document\binary\cmp\cmp_read_u16(input_ctx input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2025)

Источник: [cmp.h:478](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L478)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_u16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L478)


<a id="method-capi_1445d21b573fe3c2"></a>
## `cmp_read_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `i` | `@uint32_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_u32 ( cmp_ctx_t * ctx , uint32_t * i )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_u32`](../document.lm2#L1628):**

```lm2
document\binary\cmp\cmp_read_u32(input_ctx input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2040)

Источник: [cmp.h:479](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L479)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_u32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L479)


<a id="method-capi_f8486ef0446b8ffb"></a>
## `cmp_read_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `l` | `@uint64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_u64 ( cmp_ctx_t * ctx , uint64_t * l )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_u64`](../document.lm2#L1680):**

```lm2
document\binary\cmp\cmp_read_u64(input_ctx input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2055)

Источник: [cmp.h:480](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L480)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_u64](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L480)


<a id="method-capi_40373d7d56baa04c"></a>
## `cmp_read_u8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `c` | `@uint8_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_u8 ( cmp_ctx_t * ctx , uint8_t * c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_u8`](../document.lm2#L1730):**

```lm2
document\binary\cmp\cmp_read_u8(input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2010)

Источник: [cmp.h:477](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L477)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_u8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L477)


<a id="method-capi_92e1efb8f0fc47e9"></a>
## `cmp_read_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `c` | `@uint8_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_uchar ( cmp_ctx_t * ctx , uint8_t * c )
```

Считывает unsigned integer, которое помещается в unsigned char.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_uchar`](../document.lm2#L1737):**

```lm2
document\binary\cmp\cmp_read_uchar(input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2070)

Источник: [cmp.h:261](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L261) · [cmp.h:262](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L262)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_uchar](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L262)


<a id="method-capi_c857101430b93cef"></a>
## `cmp_read_ufix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `c` | `@uint8_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_ufix ( cmp_ctx_t * ctx , uint8_t * c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_ufix`](../document.lm2#L1743):**

```lm2
document\binary\cmp\cmp_read_ufix(input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2006)

Источник: [cmp.h:476](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L476)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_ufix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L476)


<a id="method-capi_c2464ea62f5b12dc"></a>
## `cmp_read_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `i` | `@uint32_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_uint ( cmp_ctx_t * ctx , uint32_t * i )
```

Считывает unsigned integer, которое помещается в unsigned int.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_uint`](../document.lm2#L1635):**

```lm2
document\binary\cmp\cmp_read_uint(input_ctx input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2131)

Источник: [cmp.h:267](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L267) · [cmp.h:268](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L268)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_uint](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L268)


<a id="method-capi_2392dc9b597689fa"></a>
## `cmp_read_uinteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `u` | `@uint64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_uinteger ( cmp_ctx_t * ctx , uint64_t * u )
```

Читает unsigned integer

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_uinteger`](../document.lm2#L1692):**

```lm2
document\binary\cmp\cmp_read_uinteger(input_ctx input_u)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2228)

Источник: [cmp.h:273](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L273) · [cmp.h:274](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L274)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_uinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L274)


<a id="method-capi_ce937626b4f2408a"></a>
## `cmp_read_ulong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `u` | `@uint64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_ulong ( cmp_ctx_t * ctx , uint64_t * u )
```

Считывает unsigned integer, которое помещается внутри unsigned длинного числа.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_ulong`](../document.lm2#L1699):**

```lm2
document\binary\cmp\cmp_read_ulong(input_ctx input_u)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2175)

Источник: [cmp.h:270](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L270) · [cmp.h:271](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L271)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_ulong](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L271)


<a id="method-capi_3565f87b8344c943"></a>
## `cmp_read_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `s` | `@uint16_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_ushort ( cmp_ctx_t * ctx , uint16_t * s )
```

Считывает unsigned integer, которое помещается внутри unsigned короткого числа.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_ushort`](../document.lm2#L1616):**

```lm2
document\binary\cmp\cmp_read_ushort(input_ctx input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2096)

Источник: [cmp.h:264](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L264) · [cmp.h:265](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L265)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_read_ushort](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L265)


<a id="method-capi_5b63fc542c28038f"></a>
## `cmp_skip_object`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `obj` | `@cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_skip_object ( cmp_ctx_t * ctx , cmp_object_t * obj )
```

Пропускает следующий object из серверной части. Если этот object является array или картой, эта function: - Если `obj` не `NULL`, заполните `obj` этим object - Установите для `ctx->error` значение `SKIP_DEPTH_LIMIT_EXCEEDED_ERROR` - Верните `false` В противном случае: - (Не трогайте `obj`) - Верните `true`

**Нативный результат:** `bool`.

**Форма вызова [`cmp_skip_object`](../document.lm2#L1191):**

```lm2
document\binary\cmp\cmp_skip_object(input_ctx input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2715)

Источник: [cmp.h:326](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L326) · [cmp.h:336](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L336)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_skip_object](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L336)


<a id="method-capi_493d9dc6212d2306"></a>
## `cmp_skip_object_flat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `obj` | `@cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_skip_object_flat ( cmp_ctx_t * ctx , cmp_object_t * obj )
```

Это похоже на `cmp_skip_object`, за исключением того, что он допускает плоские array и карты. Если при пропуске такого array или карты эта function встретит другой array/карту, она: - Если `obj` не `NULL`, заполните `obj` этим (вложенным) object - Установите для `ctx->error` значение `SKIP_DEPTH_LIMIT_EXCEEDED_ERROR` - Верните `false` В противном случае: - (Не трогайте `obj`) - Возврат `true`

предупреждение: это может привести к тому, что ваше приложение потратит неограниченное количество времени на чтение вложенных structure данных.  Если вы полностью не доверяете источнику данных, вам следует использовать `cmp_skip_object`.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_skip_object_flat`](../document.lm2#L1201):**

```lm2
document\binary\cmp\cmp_skip_object_flat(input_ctx input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2773)

Источник: [cmp.h:338](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L338) · [cmp.h:353](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L353)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_skip_object_flat](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L353)


<a id="method-capi_9526864fafb9fcc2"></a>
## `cmp_skip_object_limit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `obj` | `@cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `limit` | `uint32_t` | Предельная глубина вложенности при пропуске объекта MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_skip_object_limit ( cmp_ctx_t * ctx , cmp_object_t * obj , uint32_t limit ) __attribute__ ( ( deprecated ) )
```

предупреждение: этот FUNCTION IS  устарел AND WILL BE REMOVED IN A FUTURE RELEASE

Без allocation невозможно отслеживать depth при переходе между elements.
Например, array `[ [] [] [] [] [] [] [] [] [] [] ]` должен допускать пропуск
через `cmp_skip_object_limit(&cmp, &obj, 2)`. Но без отслеживания depth между
elements невозможно сбрасывать его после спуска в каждый element.

Работает подобно `cmp_skip_object`, но допускает до `limit` уровней вложенности.
Например, чтобы пропустить array, содержащий map, вызовите
`cmp_skip_object_limit(ctx, &obj, 2)`. Вызов `cmp_skip_object(ctx, &obj)`
действует подобно `cmp_skip_object_limit(ctx, &obj, 0)`.

`limit` задаёт depth, а не breadth. Для array, содержащего два array по 3 strings,
вызывается `cmp_skip_object_limit(ctx, &obj, 2)`. Для array, содержащего
4 arrays по 1 string, вызывается тот же `cmp_skip_object_limit(ctx, &obj, 2)`.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_skip_object_limit`](../document.lm2#L1216):**

```lm2
document\binary\cmp\cmp_skip_object_limit(input_ctx input_obj input_limit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2941)

Источник: [cmp.h:365](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L365) · [cmp.h:386](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L386)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_skip_object_limit](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L386)


<a id="method-capi_0db799b62e5aa7c1"></a>
## `cmp_skip_object_no_limit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_skip_object_no_limit ( cmp_ctx_t * ctx )
```

Это похоже на `cmp_skip_object`, за исключением того, что он постоянно пропускает вложенные structure данных.

предупреждение: это может привести к тому, что ваше приложение потратит неограниченное количество времени на чтение вложенных structure данных.  Если вы полностью не доверяете источнику данных, вам следует использовать `cmp_skip_object`.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_skip_object_no_limit`](../document.lm2#L2190):**

```lm2
document\binary\cmp\cmp_skip_object_no_limit(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:2864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2864)

Источник: [cmp.h:355](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L355) · [cmp.h:363](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L363)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_skip_object_no_limit](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L363)


<a id="method-capi_09dcba533d2ecf6b"></a>
## `cmp_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * cmp_strerror ( cmp_ctx_t * ctx )
```

Возвращает строковое описание ошибки context CMP.

**Нативный результат:** `const char *`.

**Форма вызова [`cmp_strerror`](../document.lm2#L2174):**

```lm2
document\binary\cmp\cmp_strerror(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-807)

Источник: [cmp.h:147](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L147) · [cmp.h:148](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L148)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_strerror](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L148)


<a id="method-capi_481dd9eb7c705fb6"></a>
## `cmp_version`

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint32_t`.

```c
uint32_t cmp_version ( void )
```

Возвращает версию CMP.

**Нативный результат:** `uint32_t`.

**Форма вызова [`cmp_version`](../document.lm2#L2163):**

```lm2
document\binary\cmp\cmp_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [cmp.c:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-799)

Источник: [cmp.h:141](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L141) · [cmp.h:142](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L142)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_version](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L142)


<a id="method-capi_798f82f9d92ebb39"></a>
## `cmp_write_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint32_t` | Число элементов в заголовке массива MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_array ( cmp_ctx_t * ctx , uint32_t size )
```

Записывает array на серверную часть.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_array`](../document.lm2#L1808):**

```lm2
document\binary\cmp\cmp_write_array(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1292)

Источник: [cmp.h:220](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L220) · [cmp.h:221](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L221)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_array](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L221)


<a id="method-capi_aa08e38259e058c3"></a>
## `cmp_write_array16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint16_t` | Число элементов в заголовке массива MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_array16 ( cmp_ctx_t * ctx , uint16_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_array16`](../document.lm2#L1766):**

```lm2
document\binary\cmp\cmp_write_array16(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1266)

Источник: [cmp.h:439](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L439)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_array16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L439)


<a id="method-capi_c7c04a6f37dcd583"></a>
## `cmp_write_array32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint32_t` | Число элементов в заголовке массива MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_array32 ( cmp_ctx_t * ctx , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_array32`](../document.lm2#L1814):**

```lm2
document\binary\cmp\cmp_write_array32(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1279)

Источник: [cmp.h:440](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L440)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_array32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L440)


<a id="method-capi_f7319ee4b9eb8076"></a>
## `cmp_write_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const_void_ptr` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_bin ( cmp_ctx_t * ctx , const void * data , uint32_t size )
```

Записывает двоичные данные на серверную часть

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_bin`](../document.lm2#L799):**

```lm2
document\binary\cmp\cmp_write_bin(input_ctx input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1249)

Источник: [cmp.h:211](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L211) · [cmp.h:212](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L212)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bin](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L212)


<a id="method-capi_cd257871b9acd186"></a>
## `cmp_write_bin16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const_void_ptr` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint16_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_bin16 ( cmp_ctx_t * ctx , const void * data , uint16_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_bin16`](../document.lm2#L784):**

```lm2
document\binary\cmp\cmp_write_bin16(input_ctx input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1199)

Источник: [cmp.h:434](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L434)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bin16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L434)


<a id="method-capi_d69dafc0201525dd"></a>
## `cmp_write_bin16_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint16_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_bin16_marker ( cmp_ctx_t * ctx , uint16_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_bin16_marker`](../document.lm2#L1772):**

```lm2
document\binary\cmp\cmp_write_bin16_marker(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1186)

Источник: [cmp.h:433](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L433)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bin16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L433)


<a id="method-capi_cab43d4d75b94f6b"></a>
## `cmp_write_bin32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const_void_ptr` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_bin32 ( cmp_ctx_t * ctx , const void * data , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_bin32`](../document.lm2#L806):**

```lm2
document\binary\cmp\cmp_write_bin32(input_ctx input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1226)

Источник: [cmp.h:436](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L436)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bin32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L436)


<a id="method-capi_529e6dbe75ce9b71"></a>
## `cmp_write_bin32_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_bin32_marker ( cmp_ctx_t * ctx , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_bin32_marker`](../document.lm2#L1820):**

```lm2
document\binary\cmp\cmp_write_bin32_marker(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1213)

Источник: [cmp.h:435](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L435)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bin32_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L435)


<a id="method-capi_ddb1239a2dd62fc1"></a>
## `cmp_write_bin8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const_void_ptr` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint8_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_bin8 ( cmp_ctx_t * ctx , const void * data , uint8_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_bin8`](../document.lm2#L820):**

```lm2
document\binary\cmp\cmp_write_bin8(input_ctx input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1172)

Источник: [cmp.h:432](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L432)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bin8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L432)


<a id="method-capi_c450b79a4cd29f78"></a>
## `cmp_write_bin8_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint8_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_bin8_marker ( cmp_ctx_t * ctx , uint8_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_bin8_marker`](../document.lm2#L1936):**

```lm2
document\binary\cmp\cmp_write_bin8_marker(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1161)

Источник: [cmp.h:431](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L431)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bin8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L431)


<a id="method-capi_47d19190a37e840b"></a>
## `cmp_write_bin_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_bin_marker ( cmp_ctx_t * ctx , uint32_t size )
```

Записывает маркер двоичных данных на серверную часть. Это полезно, если вы записываете данные порциями, а не по одному.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_bin_marker`](../document.lm2#L1828):**

```lm2
document\binary\cmp\cmp_write_bin_marker(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1240)

Источник: [cmp.h:214](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L214) · [cmp.h:218](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L218)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bin_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L218)


<a id="method-capi_b784a2e284b05fc3"></a>
## `cmp_write_bool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `b` | `native_bool` | Значение для записи в MessagePack: логическое значение. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_bool ( cmp_ctx_t * ctx , bool b )
```

Записывает boolean значение в серверную часть

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_bool`](../document.lm2#L1121):**

```lm2
document\binary\cmp\cmp_write_bool(input_ctx input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1006)

Источник: [cmp.h:173](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L173) · [cmp.h:174](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L174)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bool](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L174)


<a id="method-capi_28824b8a4487b1d1"></a>
## `cmp_write_decimal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `d` | `double` | Значение для записи в MessagePack: число с плавающей точкой. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_decimal ( cmp_ctx_t * ctx , double d )
```

Записывает значение с плавающей запятой (одинарной точности или точности double) на серверную часть.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_decimal`](../document.lm2#L833):**

```lm2
document\binary\cmp\cmp_write_decimal(input_ctx input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-983)

Источник: [cmp.h:156](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L156) · [cmp.h:161](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L161)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_decimal](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L161)


<a id="method-capi_bcd5e61b1a8445df"></a>
## `cmp_write_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `d` | `double` | Значение для записи в MessagePack: число с плавающей точкой. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_double ( cmp_ctx_t * ctx , double d )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_double`](../document.lm2#L839):**

```lm2
document\binary\cmp\cmp_write_double(input_ctx input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-964)

Источник: [cmp.h:419](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L419)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_double](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L419)


<a id="method-capi_3831e1bf4c984107"></a>
## `cmp_write_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |
| `data` | `const_void_ptr` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_ext ( cmp_ctx_t * ctx , int8_t type , uint32_t size , const void * data )
```

Записывает расширенный type в бэкэнд

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_ext`](../document.lm2#L1070):**

```lm2
document\binary\cmp\cmp_write_ext(input_ctx input_type input_size input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1558)

Источник: [cmp.h:226](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L226) · [cmp.h:227](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L227)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ext](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L227)


<a id="method-capi_7e9e698e49a5f143"></a>
## `cmp_write_ext16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `size` | `uint16_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |
| `data` | `const_void_ptr` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_ext16 ( cmp_ctx_t * ctx , int8_t type , uint16_t size , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_ext16`](../document.lm2#L1030):**

```lm2
document\binary\cmp\cmp_write_ext16(input_ctx input_type input_size input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1499)

Источник: [cmp.h:461](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L461)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ext16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L461)


<a id="method-capi_c06d5d9cbbb366bf"></a>
## `cmp_write_ext16_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `size` | `uint16_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_ext16_marker ( cmp_ctx_t * ctx , int8_t type , uint16_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_ext16_marker`](../document.lm2#L1014):**

```lm2
document\binary\cmp\cmp_write_ext16_marker(input_ctx input_type input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1481)

Источник: [cmp.h:460](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L460)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ext16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L460)


<a id="method-capi_616527daebee7c3d"></a>
## `cmp_write_ext32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |
| `data` | `const_void_ptr` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_ext32 ( cmp_ctx_t * ctx , int8_t type , uint32_t size , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_ext32`](../document.lm2#L1078):**

```lm2
document\binary\cmp\cmp_write_ext32(input_ctx input_type input_size input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1528)

Источник: [cmp.h:464](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L464)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ext32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L464)


<a id="method-capi_b0ab43f7200f8dfb"></a>
## `cmp_write_ext32_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_ext32_marker ( cmp_ctx_t * ctx , int8_t type , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_ext32_marker`](../document.lm2#L1044):**

```lm2
document\binary\cmp\cmp_write_ext32_marker(input_ctx input_type input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1510)

Источник: [cmp.h:463](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L463)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ext32_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L463)


<a id="method-capi_6bae142263d72eed"></a>
## `cmp_write_ext8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `size` | `uint8_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |
| `data` | `const_void_ptr` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_ext8 ( cmp_ctx_t * ctx , int8_t type , uint8_t size , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_ext8`](../document.lm2#L1108):**

```lm2
document\binary\cmp\cmp_write_ext8(input_ctx input_type input_size input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1470)

Источник: [cmp.h:458](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L458)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ext8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L458)


<a id="method-capi_2e618ed425a6381b"></a>
## `cmp_write_ext8_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `size` | `uint8_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_ext8_marker ( cmp_ctx_t * ctx , int8_t type , uint8_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_ext8_marker`](../document.lm2#L1092):**

```lm2
document\binary\cmp\cmp_write_ext8_marker(input_ctx input_type input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1454)

Источник: [cmp.h:457](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L457)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ext8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L457)


<a id="method-capi_abf4f14fe8d5eb9b"></a>
## `cmp_write_ext_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_ext_marker ( cmp_ctx_t * ctx , int8_t type , uint32_t size )
```

Записывает маркер расширенного type в серверную часть. Это полезно, если вы хотите записывать данные type порциями, а не по одному.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_ext_marker`](../document.lm2#L1053):**

```lm2
document\binary\cmp\cmp_write_ext_marker(input_ctx input_type input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1539)

Источник: [cmp.h:230](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L230) · [cmp.h:234](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L234)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ext_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L234)


<a id="method-capi_a983a6e7bdc377da"></a>
## `cmp_write_false`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_false ( cmp_ctx_t * ctx )
```

Записывает false на серверную часть

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_false`](../document.lm2#L2196):**

```lm2
document\binary\cmp\cmp_write_false(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1002)

Источник: [cmp.h:170](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L170) · [cmp.h:171](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L171)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_false](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L171)


<a id="method-capi_5591b46df7cfe23f"></a>
## `cmp_write_fixarray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint8_t` | Число элементов в заголовке массива MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixarray ( cmp_ctx_t * ctx , uint8_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixarray`](../document.lm2#L1942):**

```lm2
document\binary\cmp\cmp_write_fixarray(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1258)

Источник: [cmp.h:438](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L438)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixarray](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L438)


<a id="method-capi_8a2bfaef832b60d8"></a>
## `cmp_write_fixext1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `data` | `const_void_ptr` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixext1 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixext1`](../document.lm2#L972):**

```lm2
document\binary\cmp\cmp_write_fixext1(input_ctx input_type input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1355)

Источник: [cmp.h:447](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L447)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixext1](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L447)


<a id="method-capi_b1b62887f7b19663"></a>
## `cmp_write_fixext16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `data` | `const_void_ptr` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixext16 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixext16`](../document.lm2#L979):**

```lm2
document\binary\cmp\cmp_write_fixext16(input_ctx input_type input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1443)

Источник: [cmp.h:455](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L455)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixext16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L455)


<a id="method-capi_b4e503628c013b0a"></a>
## `cmp_write_fixext16_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixext16_marker ( cmp_ctx_t * ctx , int8_t type )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixext16_marker`](../document.lm2#L934):**

```lm2
document\binary\cmp\cmp_write_fixext16_marker(input_ctx input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1432)

Источник: [cmp.h:454](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L454)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixext16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L454)


<a id="method-capi_ba41197947096747"></a>
## `cmp_write_fixext1_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixext1_marker ( cmp_ctx_t * ctx , int8_t type )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixext1_marker`](../document.lm2#L940):**

```lm2
document\binary\cmp\cmp_write_fixext1_marker(input_ctx input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1344)

Источник: [cmp.h:446](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L446)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixext1_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L446)


<a id="method-capi_2a800ce247d9cbdc"></a>
## `cmp_write_fixext2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `data` | `const_void_ptr` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixext2 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixext2`](../document.lm2#L986):**

```lm2
document\binary\cmp\cmp_write_fixext2(input_ctx input_type input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1377)

Источник: [cmp.h:449](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L449)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixext2](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L449)


<a id="method-capi_7af59ec3d236ee05"></a>
## `cmp_write_fixext2_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixext2_marker ( cmp_ctx_t * ctx , int8_t type )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixext2_marker`](../document.lm2#L946):**

```lm2
document\binary\cmp\cmp_write_fixext2_marker(input_ctx input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1366)

Источник: [cmp.h:448](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L448)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixext2_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L448)


<a id="method-capi_bbaa73d8af176a04"></a>
## `cmp_write_fixext4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `data` | `const_void_ptr` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixext4 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixext4`](../document.lm2#L993):**

```lm2
document\binary\cmp\cmp_write_fixext4(input_ctx input_type input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1399)

Источник: [cmp.h:451](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L451)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixext4](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L451)


<a id="method-capi_f799e18d25c89f2f"></a>
## `cmp_write_fixext4_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixext4_marker ( cmp_ctx_t * ctx , int8_t type )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixext4_marker`](../document.lm2#L952):**

```lm2
document\binary\cmp\cmp_write_fixext4_marker(input_ctx input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1388)

Источник: [cmp.h:450](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L450)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixext4_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L450)


<a id="method-capi_d4609ac2e34c47af"></a>
## `cmp_write_fixext8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `data` | `const_void_ptr` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixext8 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixext8`](../document.lm2#L1000):**

```lm2
document\binary\cmp\cmp_write_fixext8(input_ctx input_type input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1421)

Источник: [cmp.h:453](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L453)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixext8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L453)


<a id="method-capi_1a28b87a4ad856e7"></a>
## `cmp_write_fixext8_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixext8_marker ( cmp_ctx_t * ctx , int8_t type )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixext8_marker`](../document.lm2#L958):**

```lm2
document\binary\cmp\cmp_write_fixext8_marker(input_ctx input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1410)

Источник: [cmp.h:452](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L452)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixext8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L452)


<a id="method-capi_36a44cbd4e0e9502"></a>
## `cmp_write_fixmap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint8_t` | Число пар ключ/значение в заголовке map MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixmap ( cmp_ctx_t * ctx , uint8_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixmap`](../document.lm2#L1948):**

```lm2
document\binary\cmp\cmp_write_fixmap(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1301)

Источник: [cmp.h:442](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L442)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixmap](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L442)


<a id="method-capi_4d65966295a18e77"></a>
## `cmp_write_fixstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const_char_ptr` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint8_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixstr ( cmp_ctx_t * ctx , const char * data , uint8_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixstr`](../document.lm2#L763):**

```lm2
document\binary\cmp\cmp_write_fixstr(input_ctx input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1028)

Источник: [cmp.h:423](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L423)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixstr](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L423)


<a id="method-capi_cee901a9b04e0b15"></a>
## `cmp_write_fixstr_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint8_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixstr_marker ( cmp_ctx_t * ctx , uint8_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixstr_marker`](../document.lm2#L1954):**

```lm2
document\binary\cmp\cmp_write_fixstr_marker(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1020)

Источник: [cmp.h:422](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L422)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixstr_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L422)


<a id="method-capi_03a5dad719bd7c3b"></a>
## `cmp_write_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `f` | `float` | Значение для записи в MessagePack: число с плавающей точкой. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_float ( cmp_ctx_t * ctx , float f )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_float`](../document.lm2#L851):**

```lm2
document\binary\cmp\cmp_write_float(input_ctx input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-941)

Источник: [cmp.h:418](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L418)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_float](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L418)


<a id="method-capi_c92bc0c0b3b53402"></a>
## `cmp_write_integer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `d` | `int64_t` | Значение для записи в MessagePack: целое число. Значение сериализуется через writer контекста. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_integer ( cmp_ctx_t * ctx , int64_t d )
```

Записывает integer со знаком в серверную часть

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_integer`](../document.lm2#L888):**

```lm2
document\binary\cmp\cmp_write_integer(input_ctx input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-874)

Источник: [cmp.h:150](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L150) · [cmp.h:151](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L151)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_integer](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L151)


<a id="method-capi_587d1535266d2638"></a>
## `cmp_write_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint32_t` | Число пар ключ/значение в заголовке map MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_map ( cmp_ctx_t * ctx , uint32_t size )
```

Записывает карту в бэкэнд.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_map`](../document.lm2#L1835):**

```lm2
document\binary\cmp\cmp_write_map(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1335)

Источник: [cmp.h:223](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L223) · [cmp.h:224](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L224)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_map](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L224)


<a id="method-capi_24493c349a6ed228"></a>
## `cmp_write_map16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint16_t` | Число пар ключ/значение в заголовке map MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_map16 ( cmp_ctx_t * ctx , uint16_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_map16`](../document.lm2#L1778):**

```lm2
document\binary\cmp\cmp_write_map16(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1309)

Источник: [cmp.h:443](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L443)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_map16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L443)


<a id="method-capi_dd7be8ae41042fa6"></a>
## `cmp_write_map32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint32_t` | Число пар ключ/значение в заголовке map MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_map32 ( cmp_ctx_t * ctx , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_map32`](../document.lm2#L1841):**

```lm2
document\binary\cmp\cmp_write_map32(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1322)

Источник: [cmp.h:444](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L444)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_map32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L444)


<a id="method-capi_d96adb997b6fc456"></a>
## `cmp_write_nfix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `c` | `int8_t` | Значение для записи в MessagePack: целое число. Значение сериализуется через writer контекста. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_nfix ( cmp_ctx_t * ctx , int8_t c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_nfix`](../document.lm2#L911):**

```lm2
document\binary\cmp\cmp_write_nfix(input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-822)

Источник: [cmp.h:403](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L403)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_nfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L403)


<a id="method-capi_8a6b8dfd0594c33f"></a>
## `cmp_write_nil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_nil ( cmp_ctx_t * ctx )
```

Записывает NULL на серверную часть.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_nil`](../document.lm2#L2202):**

```lm2
document\binary\cmp\cmp_write_nil(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-994)

Источник: [cmp.h:164](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L164) · [cmp.h:165](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L165)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_nil](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L165)


<a id="method-capi_d9ddecef8467c90d"></a>
## `cmp_write_object`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_object ( cmp_ctx_t * ctx , const cmp_object_t * obj )
```

Записывает object в бэкэнд

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_object`](../document.lm2#L1229):**

```lm2
document\binary\cmp\cmp_write_object(input_ctx input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1577)

Источник: [cmp.h:236](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L236) · [cmp.h:237](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L237)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_object](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L237)


<a id="method-capi_48b11c380099c404"></a>
## `cmp_write_object_v4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `obj` | `@const_cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_object_v4 ( cmp_ctx_t * ctx , const cmp_object_t * obj )
```

Записывает object на серверную часть. Это позволяет избежать использования маркера STR8, который не поддерживается MessagePack v4, версией, реализованной многими другими библиотеками MessagePack.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_object_v4`](../document.lm2#L1237):**

```lm2
document\binary\cmp\cmp_write_object_v4(input_ctx input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1671)

Источник: [cmp.h:239](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L239) · [cmp.h:244](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L244)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_object_v4](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L244)


<a id="method-capi_eedd40dad7a83583"></a>
## `cmp_write_pfix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `c` | `uint8_t` | Значение для записи в MessagePack: целое число. Значение сериализуется через writer контекста. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_pfix ( cmp_ctx_t * ctx , uint8_t c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_pfix`](../document.lm2#L1913):**

```lm2
document\binary\cmp\cmp_write_pfix(input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-814)

Источник: [cmp.h:402](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L402)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_pfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L402)


<a id="method-capi_1fbec8cea52790c4"></a>
## `cmp_write_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `s` | `int16_t` | Значение для записи в MessagePack: целое число. Значение сериализуется через writer контекста. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_s16 ( cmp_ctx_t * ctx , int16_t s )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_s16`](../document.lm2#L863):**

```lm2
document\binary\cmp\cmp_write_s16(input_ctx input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-847)

Источник: [cmp.h:407](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L407)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_s16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L407)


<a id="method-capi_25953c1b0b0d750b"></a>
## `cmp_write_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `i` | `int32_t` | Значение для записи в MessagePack: целое число. Значение сериализуется через writer контекста. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_s32 ( cmp_ctx_t * ctx , int32_t i )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_s32`](../document.lm2#L875):**

```lm2
document\binary\cmp\cmp_write_s32(input_ctx input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-856)

Источник: [cmp.h:408](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L408)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_s32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L408)


<a id="method-capi_3d24718fc35f3030"></a>
## `cmp_write_s64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `l` | `int64_t` | Значение для записи в MessagePack: целое число. Значение сериализуется через writer контекста. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_s64 ( cmp_ctx_t * ctx , int64_t l )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_s64`](../document.lm2#L899):**

```lm2
document\binary\cmp\cmp_write_s64(input_ctx input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-865)

Источник: [cmp.h:409](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L409)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_s64](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L409)


<a id="method-capi_50867ca57f36e0f1"></a>
## `cmp_write_s8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `c` | `int8_t` | Значение для записи в MessagePack: целое число. Значение сериализуется через writer контекста. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_s8 ( cmp_ctx_t * ctx , int8_t c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_s8`](../document.lm2#L917):**

```lm2
document\binary\cmp\cmp_write_s8(input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-840)

Источник: [cmp.h:406](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L406)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_s8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L406)


<a id="method-capi_c8ff0112bfdd724f"></a>
## `cmp_write_sfix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `c` | `int8_t` | Значение для записи в MessagePack: целое число. Значение сериализуется через writer контекста. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_sfix ( cmp_ctx_t * ctx , int8_t c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_sfix`](../document.lm2#L923):**

```lm2
document\binary\cmp\cmp_write_sfix(input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-830)

Источник: [cmp.h:405](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L405)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_sfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L405)


<a id="method-capi_d98cbbd83f8b4c6f"></a>
## `cmp_write_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const_char_ptr` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str ( cmp_ctx_t * ctx , const char * data , uint32_t size )
```

Записывает string в серверную часть; согласно спецификации MessagePack, это должно быть закодировано с использованием UTF-8, , но CMP оставляет эту работу программисту.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str`](../document.lm2#L732):**

```lm2
document\binary\cmp\cmp_write_str(input_ctx input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1141)

Источник: [cmp.h:182](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L182) · [cmp.h:186](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L186)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_str](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L186)


<a id="method-capi_82f40d3ba4b38e2a"></a>
## `cmp_write_str16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const_char_ptr` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint16_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str16 ( cmp_ctx_t * ctx , const char * data , uint16_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str16`](../document.lm2#L716):**

```lm2
document\binary\cmp\cmp_write_str16(input_ctx input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1080)

Источник: [cmp.h:427](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L427)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_str16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L427)


<a id="method-capi_9345929c8d49aee0"></a>
## `cmp_write_str16_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint16_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str16_marker ( cmp_ctx_t * ctx , uint16_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str16_marker`](../document.lm2#L1784):**

```lm2
document\binary\cmp\cmp_write_str16_marker(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1067)

Источник: [cmp.h:426](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L426)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_str16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L426)


<a id="method-capi_3313000eb1c39f14"></a>
## `cmp_write_str32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const_char_ptr` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str32 ( cmp_ctx_t * ctx , const char * data , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str32`](../document.lm2#L739):**

```lm2
document\binary\cmp\cmp_write_str32(input_ctx input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1107)

Источник: [cmp.h:429](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L429)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_str32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L429)


<a id="method-capi_9b05a96305eddb4b"></a>
## `cmp_write_str32_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str32_marker ( cmp_ctx_t * ctx , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str32_marker`](../document.lm2#L1847):**

```lm2
document\binary\cmp\cmp_write_str32_marker(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1094)

Источник: [cmp.h:428](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L428)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_str32_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L428)


<a id="method-capi_c63e11c28651fd46"></a>
## `cmp_write_str8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const_char_ptr` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint8_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str8 ( cmp_ctx_t * ctx , const char * data , uint8_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str8`](../document.lm2#L770):**

```lm2
document\binary\cmp\cmp_write_str8(input_ctx input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1053)

Источник: [cmp.h:425](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L425)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_str8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L425)


<a id="method-capi_8096cbc1ca38e988"></a>
## `cmp_write_str8_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint8_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str8_marker ( cmp_ctx_t * ctx , uint8_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str8_marker`](../document.lm2#L1960):**

```lm2
document\binary\cmp\cmp_write_str8_marker(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1042)

Источник: [cmp.h:424](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L424)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_str8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L424)


<a id="method-capi_43010949c1792447"></a>
## `cmp_write_str_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str_marker ( cmp_ctx_t * ctx , uint32_t size )
```

Записывает строковый маркер в серверную часть. Это полезно, если вы записываете данные порциями, а не по одному.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str_marker`](../document.lm2#L1855):**

```lm2
document\binary\cmp\cmp_write_str_marker(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1121)

Источник: [cmp.h:196](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L196) · [cmp.h:200](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L200)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_str_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L200)


<a id="method-capi_1eeba44b5b193d99"></a>
## `cmp_write_str_marker_v4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str_marker_v4 ( cmp_ctx_t * ctx , uint32_t size )
```

Записывает строковый маркер в серверную часть. Это полезно, если вы записываете данные порциями, а не по одному. Это позволяет избежать использования маркера STR8, который не поддерживается MessagePack v4, версией, реализованной многими другими библиотеками MessagePack. В этом случае не предполагается никакого кодирования, но это не имеет значения.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str_marker_v4`](../document.lm2#L1864):**

```lm2
document\binary\cmp\cmp_write_str_marker_v4(input_ctx input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1132)

Источник: [cmp.h:202](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L202) · [cmp.h:209](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L209)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_str_marker_v4](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L209)


<a id="method-capi_49aca786596f7d3c"></a>
## `cmp_write_str_v4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const_char_ptr` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str_v4 ( cmp_ctx_t * ctx , const char * data , uint32_t size )
```

Записывает string в серверную часть. Это позволяет избежать использования маркера STR8, который не поддерживается MessagePack v4, версией, реализованной многими другими библиотеками MessagePack. В этом случае не предполагается никакого кодирования, но это не имеет значения.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str_v4`](../document.lm2#L749):**

```lm2
document\binary\cmp\cmp_write_str_v4(input_ctx input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1152)

Источник: [cmp.h:188](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L188) · [cmp.h:194](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L194)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_str_v4](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L194)


<a id="method-capi_b8a09e70b3398efd"></a>
## `cmp_write_true`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_true ( cmp_ctx_t * ctx )
```

Пишет правду на серверную часть

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_true`](../document.lm2#L2208):**

```lm2
document\binary\cmp\cmp_write_true(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-998)

Источник: [cmp.h:167](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L167) · [cmp.h:168](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L168)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_true](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L168)


<a id="method-capi_58d3858325613e12"></a>
## `cmp_write_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `s` | `uint16_t` | Значение для записи в MessagePack: целое число. Значение сериализуется через writer контекста. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_u16 ( cmp_ctx_t * ctx , uint16_t s )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_u16`](../document.lm2#L1755):**

```lm2
document\binary\cmp\cmp_write_u16(input_ctx input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-900)

Источник: [cmp.h:413](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L413)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_u16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L413)


<a id="method-capi_21fdd4ba2f3b4552"></a>
## `cmp_write_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `i` | `uint32_t` | Значение для записи в MessagePack: целое число. Значение сериализуется через writer контекста. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_u32 ( cmp_ctx_t * ctx , uint32_t i )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_u32`](../document.lm2#L1796):**

```lm2
document\binary\cmp\cmp_write_u32(input_ctx input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-909)

Источник: [cmp.h:414](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L414)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_u32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L414)


<a id="method-capi_043abc8fada47c4b"></a>
## `cmp_write_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `l` | `uint64_t` | Значение для записи в MessagePack: целое число. Значение сериализуется через writer контекста. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_u64 ( cmp_ctx_t * ctx , uint64_t l )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_u64`](../document.lm2#L1876):**

```lm2
document\binary\cmp\cmp_write_u64(input_ctx input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-918)

Источник: [cmp.h:415](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L415)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_u64](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L415)


<a id="method-capi_cb8543a1759378ee"></a>
## `cmp_write_u8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `c` | `uint8_t` | Значение для записи в MessagePack: целое число. Значение сериализуется через writer контекста. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_u8 ( cmp_ctx_t * ctx , uint8_t c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_u8`](../document.lm2#L1919):**

```lm2
document\binary\cmp\cmp_write_u8(input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-893)

Источник: [cmp.h:412](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L412)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_u8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L412)


<a id="method-capi_ddda511c45fb181c"></a>
## `cmp_write_u8_as_bool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `b` | `uint8_t` | Значение для записи в MessagePack: логическое значение. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_u8_as_bool ( cmp_ctx_t * ctx , uint8_t b )
```

Записывает unsigned значение char на серверную часть как boolean значение. Это полезно, если вы используете в своем приложении другой boolean type.

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_u8_as_bool`](../document.lm2#L1902):**

```lm2
document\binary\cmp\cmp_write_u8_as_bool(input_ctx input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1013)

Источник: [cmp.h:176](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L176) · [cmp.h:180](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L180)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_u8_as_bool](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L180)


<a id="method-capi_2ac5310d4e9e3df0"></a>
## `cmp_write_ufix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `c` | `uint8_t` | Значение для записи в MessagePack: целое число. Значение сериализуется через writer контекста. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_ufix ( cmp_ctx_t * ctx , uint8_t c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_ufix`](../document.lm2#L1925):**

```lm2
document\binary\cmp\cmp_write_ufix(input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-889)

Источник: [cmp.h:411](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L411)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ufix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L411)


<a id="method-capi_5ad8b72c153de5cf"></a>
## `cmp_write_uinteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `u` | `uint64_t` | Значение для записи в MessagePack: целое число. Значение сериализуется через writer контекста. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_uinteger ( cmp_ctx_t * ctx , uint64_t u )
```

Записывает integer без знака на серверную часть

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_uinteger`](../document.lm2#L1888):**

```lm2
document\binary\cmp\cmp_write_uinteger(input_ctx input_u)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmp.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-927)

Источник: [cmp.h:153](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L153) · [cmp.h:154](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L154)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_uinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L154)
