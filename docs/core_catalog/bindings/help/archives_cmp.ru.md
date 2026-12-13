# archives:cmp — справка по методам

Закреплённая версия исходников: `v20`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `cmp_mp_version`

Собеседник использует пятую редакцию формата MessagePack. Проверим редакцию, с которой работает CMP.

```lm2
MessagePackRevision:
    return: uint32_t
    run:
        return: document\binary\cmp\cmp_mp_version()
```

Функция возвращает 5. Это номер спецификации формата, у самой библиотеки своя нумерация выпусков.

[`cmp_mp_version`](#method-capi_08f8746b69de6589)

## Практические примеры

- [Записать и прочитать массив MessagePack](#scenario-more_data_cmp_messagepack)

## Примеры вызовов

[`cmp_object_is_long`](#worked-capi_46221a274e9be8e1) · [`cmp_write_bool`](#worked-capi_b784a2e284b05fc3) · [`cmp_write_integer`](#worked-capi_c92bc0c0b3b53402) · [`cmp_write_map`](#worked-capi_587d1535266d2638)

[`cmp_write_nil`](#worked-capi_8a6b8dfd0594c33f)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_3fede6602bf80f33"></a>
## `cmp_init`

Инициализирует context CMP.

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

**Нативный результат:** `void`.

**Форма вызова [`cmp_init`](../document.lm2#L1187):**

```lm2
document\binary\cmp\cmp_init(input_ctx input_buf input_read input_skip input_write)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если вы не собираетесь читать, `read` может быть NULL, но вызов function `*read*` приведет к сбою; чека нет.

`skip` может быть NULL, и в этом случае function пропуска будут использовать `read`.

Если вы не собираетесь писать, `write` может быть NULL, но вызов function `*write*` приведет к сбою; чека нет.

</details>

**Реализация C:** [cmp.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-789)

Источник: [cmp.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-126) · [Адаптер LMX: document.lm2:1173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1173) · [cmp.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:1173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1173)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:137 (cmp: cmp_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:1173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1173)


<a id="method-capi_08f8746b69de6589"></a>
## `cmp_mp_version`

Возвращает версию MessagePack, используемую CMP.

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint32_t`.

```c
uint32_t cmp_mp_version ( void )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`cmp_mp_version`](../document.lm2#L2338):**

```lm2
document\binary\cmp\cmp_mp_version()
```

**Реализация C:** [cmp.c:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-803)

Источник: [cmp.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:2332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2332) · [cmp.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:2332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2332)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:145 (cmp: cmp_mp_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:2332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2332)


<a id="method-capi_a349d6df85ff3434"></a>
## `cmp_object_as_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `size` | `@uint32_t` | Место для записи числа элементов из заголовка массива MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_array ( const cmp_object_t * obj , uint32_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_array`](../document.lm2#L2277):**

```lm2
document\binary\cmp\cmp_object_as_array(input_obj input_size)
```

**Реализация C:** [cmp.c:3467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3467)

Источник: [cmp.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-546) · [Адаптер LMX: document.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2270)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:546 (cmp: cmp_object_as_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-546) · [Адаптер LMX: document.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2270)


<a id="method-capi_3f4e9f8a777e8c8f"></a>
## `cmp_object_as_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `size` | `@uint32_t` | Место для записи длины данных в байтах из заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_bin ( const cmp_object_t * obj , uint32_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_bin`](../document.lm2#L2283):**

```lm2
document\binary\cmp\cmp_object_as_bin(input_obj input_size)
```

**Реализация C:** [cmp.c:3455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3455)

Источник: [cmp.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-545) · [Адаптер LMX: document.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2270)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:545 (cmp: cmp_object_as_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-545) · [Адаптер LMX: document.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2270)


<a id="method-capi_20e4b5ec0be71f3b"></a>
## `cmp_object_as_bool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `b` | `@native_bool` | Место для записи декодированного значения MessagePack: логическое значение. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_bool ( const cmp_object_t * obj , bool * b )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_bool`](../document.lm2#L2240):**

```lm2
document\binary\cmp\cmp_object_as_bool(input_obj input_b)
```

**Реализация C:** [cmp.c:3429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3429)

Источник: [cmp.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-543) · [Адаптер LMX: document.lm2:2233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2233)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:543 (cmp: cmp_object_as_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-543) · [Адаптер LMX: document.lm2:2233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2233)


<a id="method-capi_b55fc75e15ec4e10"></a>
## `cmp_object_as_char`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `c` | `@int8_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_char ( const cmp_object_t * obj , int8_t * c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_char`](../document.lm2#L2214):**

```lm2
document\binary\cmp\cmp_object_as_char(input_obj input_c)
```

**Реализация C:** [cmp.c:3223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3223)

Источник: [cmp.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-531) · [Адаптер LMX: document.lm2:2206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2206)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:531 (cmp: cmp_object_as_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-531) · [Адаптер LMX: document.lm2:2206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2206)


<a id="method-capi_f663c09d77551222"></a>
## `cmp_object_as_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `d` | `@double` | Место для записи декодированного значения MessagePack: число с плавающей точкой. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_double ( const cmp_object_t * obj , double * d )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_double`](../document.lm2#L2143):**

```lm2
document\binary\cmp\cmp_object_as_double(input_obj input_d)
```

**Реализация C:** [cmp.c:3419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3419)

Источник: [cmp.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-542) · [Адаптер LMX: document.lm2:2136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2136)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:542 (cmp: cmp_object_as_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-542) · [Адаптер LMX: document.lm2:2136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2136)


<a id="method-capi_099616cade140962"></a>
## `cmp_object_as_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `type` | `@int8_t` | Место для записи знаковой метки типа расширения MessagePack. † |
| `size` | `@uint32_t` | Место для записи длины данных в байтах из заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_ext ( const cmp_object_t * obj , int8_t * type , uint32_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_ext`](../document.lm2#L2228):**

```lm2
document\binary\cmp\cmp_object_as_ext(input_obj input_type input_size)
```

**Реализация C:** [cmp.c:3491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3491)

Источник: [cmp.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-548) · [Адаптер LMX: document.lm2:2219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2219)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:548 (cmp: cmp_object_as_ext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-548) · [Адаптер LMX: document.lm2:2219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2219)


<a id="method-capi_6b360e7e2776082f"></a>
## `cmp_object_as_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `f` | `@float` | Место для записи декодированного значения MessagePack: число с плавающей точкой. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_float ( const cmp_object_t * obj , float * f )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_float`](../document.lm2#L2155):**

```lm2
document\binary\cmp\cmp_object_as_float(input_obj input_f)
```

**Реализация C:** [cmp.c:3410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3410)

Источник: [cmp.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:2148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2148)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:541 (cmp: cmp_object_as_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:2148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2148)


<a id="method-capi_d80f076aa2057ba9"></a>
## `cmp_object_as_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `i` | `@int32_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_int ( const cmp_object_t * obj , int32_t * i )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_int`](../document.lm2#L2181):**

```lm2
document\binary\cmp\cmp_object_as_int(input_obj input_i)
```

**Реализация C:** [cmp.c:3269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3269)

Источник: [cmp.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-533) · [Адаптер LMX: document.lm2:2173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2173)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:533 (cmp: cmp_object_as_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-533) · [Адаптер LMX: document.lm2:2173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2173)


<a id="method-capi_0fc31368ad0faa54"></a>
## `cmp_object_as_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `d` | `@int64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_long ( const cmp_object_t * obj , int64_t * d )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_long`](../document.lm2#L2194):**

```lm2
document\binary\cmp\cmp_object_as_long(input_obj input_d)
```

**Реализация C:** [cmp.c:3301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3301)

Источник: [cmp.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-534) · [Адаптер LMX: document.lm2:2186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2186)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:534 (cmp: cmp_object_as_long)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-534) · [Адаптер LMX: document.lm2:2186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2186)


<a id="method-capi_1b573a2e8fa7660f"></a>
## `cmp_object_as_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `size` | `@uint32_t` | Место для записи числа пар ключ/значение из заголовка map MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_map ( const cmp_object_t * obj , uint32_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_map`](../document.lm2#L2289):**

```lm2
document\binary\cmp\cmp_object_as_map(input_obj input_size)
```

**Реализация C:** [cmp.c:3479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3479)

Источник: [cmp.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-547) · [Адаптер LMX: document.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2270)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:547 (cmp: cmp_object_as_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-547) · [Адаптер LMX: document.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2270)


<a id="method-capi_d654b1afb8f02b91"></a>
## `cmp_object_as_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `s` | `@int16_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_short ( const cmp_object_t * obj , int16_t * s )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_short`](../document.lm2#L2168):**

```lm2
document\binary\cmp\cmp_object_as_short(input_obj input_s)
```

**Реализация C:** [cmp.c:3243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3243)

Источник: [cmp.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-532) · [Адаптер LMX: document.lm2:2160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2160)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:532 (cmp: cmp_object_as_short)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-532) · [Адаптер LMX: document.lm2:2160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2160)


<a id="method-capi_442eb744dfa1c7d2"></a>
## `cmp_object_as_sinteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `d` | `@int64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_sinteger ( const cmp_object_t * obj , int64_t * d )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_sinteger`](../document.lm2#L2201):**

```lm2
document\binary\cmp\cmp_object_as_sinteger(input_obj input_d)
```

**Реализация C:** [cmp.c:3339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3339)

Источник: [cmp.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-535) · [Адаптер LMX: document.lm2:2186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2186)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:535 (cmp: cmp_object_as_sinteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-535) · [Адаптер LMX: document.lm2:2186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2186)


<a id="method-capi_fa39518565586329"></a>
## `cmp_object_as_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `size` | `@uint32_t` | Место для записи длины данных в байтах из заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_str ( const cmp_object_t * obj , uint32_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_str`](../document.lm2#L2295):**

```lm2
document\binary\cmp\cmp_object_as_str(input_obj input_size)
```

**Реализация C:** [cmp.c:3442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3442)

Источник: [cmp.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-544) · [Адаптер LMX: document.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2270)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:544 (cmp: cmp_object_as_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-544) · [Адаптер LMX: document.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2270)


<a id="method-capi_3007fc834a02c3ff"></a>
## `cmp_object_as_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `c` | `@uint8_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_uchar ( const cmp_object_t * obj , uint8_t * c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_uchar`](../document.lm2#L2328):**

```lm2
document\binary\cmp\cmp_object_as_uchar(input_obj input_c)
```

**Реализация C:** [cmp.c:3343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3343)

Источник: [cmp.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:2320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2320)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:536 (cmp: cmp_object_as_uchar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:2320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2320)


<a id="method-capi_883053314cf11aa8"></a>
## `cmp_object_as_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `i` | `@uint32_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_uint ( const cmp_object_t * obj , uint32_t * i )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_uint`](../document.lm2#L2266):**

```lm2
document\binary\cmp\cmp_object_as_uint(input_obj input_i)
```

**Реализация C:** [cmp.c:3368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3368)

Источник: [cmp.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-538) · [Адаптер LMX: document.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2258)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:538 (cmp: cmp_object_as_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-538) · [Адаптер LMX: document.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2258)


<a id="method-capi_fdcd079d931ab1d3"></a>
## `cmp_object_as_uinteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `u` | `@uint64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_uinteger ( const cmp_object_t * obj , uint64_t * u )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_uinteger`](../document.lm2#L2308):**

```lm2
document\binary\cmp\cmp_object_as_uinteger(input_obj input_u)
```

**Реализация C:** [cmp.c:3405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3405)

Источник: [cmp.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-540) · [Адаптер LMX: document.lm2:2300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2300)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:540 (cmp: cmp_object_as_uinteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-540) · [Адаптер LMX: document.lm2:2300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2300)


<a id="method-capi_6d6babbc95cdf40b"></a>
## `cmp_object_as_ulong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `u` | `@uint64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_ulong ( const cmp_object_t * obj , uint64_t * u )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_ulong`](../document.lm2#L2315):**

```lm2
document\binary\cmp\cmp_object_as_ulong(input_obj input_u)
```

**Реализация C:** [cmp.c:3385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3385)

Источник: [cmp.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-539) · [Адаптер LMX: document.lm2:2300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2300)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:539 (cmp: cmp_object_as_ulong)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-539) · [Адаптер LMX: document.lm2:2300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2300)


<a id="method-capi_6a6599d19c1ae86e"></a>
## `cmp_object_as_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `s` | `@uint16_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_as_ushort ( const cmp_object_t * obj , uint16_t * s )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_as_ushort`](../document.lm2#L2253):**

```lm2
document\binary\cmp\cmp_object_as_ushort(input_obj input_s)
```

**Реализация C:** [cmp.c:3354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3354)

Источник: [cmp.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-537) · [Адаптер LMX: document.lm2:2245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2245)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:537 (cmp: cmp_object_as_ushort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-537) · [Адаптер LMX: document.lm2:2245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2245)


<a id="method-capi_91b77528e98c2eed"></a>
## `cmp_object_is_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_array ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_array`](../document.lm2#L2405):**

```lm2
document\binary\cmp\cmp_object_is_array(input_obj)
```

**Реализация C:** [cmp.c:3185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3185)

Источник: [cmp.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-527) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:527 (cmp: cmp_object_is_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-527) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_f72b4aa6c9a1cfce"></a>
## `cmp_object_is_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_bin ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_bin`](../document.lm2#L2410):**

```lm2
document\binary\cmp\cmp_object_is_bin(input_obj)
```

**Реализация C:** [cmp.c:3174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3174)

Источник: [cmp.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-526) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:526 (cmp: cmp_object_is_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-526) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_00fbcc382aa185d3"></a>
## `cmp_object_is_bool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_bool ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_bool`](../document.lm2#L2415):**

```lm2
document\binary\cmp\cmp_object_is_bool(input_obj)
```

**Реализация C:** [cmp.c:3155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3155)

Источник: [cmp.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:524 (cmp: cmp_object_is_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_ad8d08967e7cc141"></a>
## `cmp_object_is_char`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_char ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_char`](../document.lm2#L2420):**

```lm2
document\binary\cmp\cmp_object_is_char(input_obj)
```

**Реализация C:** [cmp.c:3033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3033)

Источник: [cmp.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-511) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:511 (cmp: cmp_object_is_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-511) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_56eefb40807336ef"></a>
## `cmp_object_is_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_double ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_double`](../document.lm2#L2425):**

```lm2
document\binary\cmp\cmp_object_is_double(input_obj)
```

**Реализация C:** [cmp.c:3141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3141)

Источник: [cmp.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-522) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:522 (cmp: cmp_object_is_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-522) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_01aefe347850432f"></a>
## `cmp_object_is_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_ext ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_ext`](../document.lm2#L2430):**

```lm2
document\binary\cmp\cmp_object_is_ext(input_obj)
```

**Реализация C:** [cmp.c:3207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3207)

Источник: [cmp.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-529) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:529 (cmp: cmp_object_is_ext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-529) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_92faedb4bd201a55"></a>
## `cmp_object_is_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_float ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_float`](../document.lm2#L2435):**

```lm2
document\binary\cmp\cmp_object_is_float(input_obj)
```

**Реализация C:** [cmp.c:3134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3134)

Источник: [cmp.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-521) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:521 (cmp: cmp_object_is_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-521) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_17b1de9630b7c7c5"></a>
## `cmp_object_is_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_int ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_int`](../document.lm2#L2440):**

```lm2
document\binary\cmp\cmp_object_is_int(input_obj)
```

**Реализация C:** [cmp.c:3054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3054)

Источник: [cmp.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-513) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:513 (cmp: cmp_object_is_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-513) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_46221a274e9be8e1"></a>
## `cmp_object_is_long`

Проверьте тег type уже декодированного object MessagePack. Предикат принимает integer кодировки со знаком NEGATIVE_FIXNUM, SINT8, SINT16, SINT32  и SINT64. Он не считывает byte из stream и не преобразует сохраненное значение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | pointer на инициализированный cmp_object_t, тег type которого проверяется. object не изменен. |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_long ( const cmp_object_t * obj )
```

**Результат:** true для пяти кодировок целых чисел со знаком, перечисленных выше; false для всех остальных тегов type, включая unsigned кодировки.

**Пример использования C:**

```c
cmp_object_t object = {0};
object.type = CMP_TYPE_SINT32;
object.as.s32 = 42;
bool is_signed = cmp_object_is_long(&object); /* true */
```

Перед чтением заполните все используемые поля объекта.

**Форма вызова [`cmp_object_is_long`](../document.lm2#L2451):**

```lm2
document\binary\cmp\cmp_object_is_long(input_obj)
```

<a id="worked-capi_46221a274e9be8e1"></a>
**Пример на LMX · `cmp_object_is_long`**

Сохраним ответ `cmp_object_is_long` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := document\binary\cmp\cmp_object_is_long(obj)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [cmp.c:3066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3066)

Источник: [cmp.c:3066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3066) · [cmp.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-514) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:514 (cmp: cmp_object_is_long)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-514) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_21d879cc75dcaa27"></a>
## `cmp_object_is_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_map ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_map`](../document.lm2#L2456):**

```lm2
document\binary\cmp\cmp_object_is_map(input_obj)
```

**Реализация C:** [cmp.c:3196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3196)

Источник: [cmp.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:528 (cmp: cmp_object_is_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_6a53fb22002fd686"></a>
## `cmp_object_is_nil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_nil ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_nil`](../document.lm2#L2461):**

```lm2
document\binary\cmp\cmp_object_is_nil(input_obj)
```

**Реализация C:** [cmp.c:3148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3148)

Источник: [cmp.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-523) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:523 (cmp: cmp_object_is_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-523) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_b1f5869b26b1c635"></a>
## `cmp_object_is_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_short ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_short`](../document.lm2#L2466):**

```lm2
document\binary\cmp\cmp_object_is_short(input_obj)
```

**Реализация C:** [cmp.c:3043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3043)

Источник: [cmp.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-512) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:512 (cmp: cmp_object_is_short)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-512) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_41246de74ca34323"></a>
## `cmp_object_is_sinteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_sinteger ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_sinteger`](../document.lm2#L2471):**

```lm2
document\binary\cmp\cmp_object_is_sinteger(input_obj)
```

**Реализация C:** [cmp.c:3079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3079)

Источник: [cmp.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-515) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:515 (cmp: cmp_object_is_sinteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-515) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_1ac5dff37f26a81e"></a>
## `cmp_object_is_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_str ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_str`](../document.lm2#L2476):**

```lm2
document\binary\cmp\cmp_object_is_str(input_obj)
```

**Реализация C:** [cmp.c:3162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3162)

Источник: [cmp.h:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-525) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:525 (cmp: cmp_object_is_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-525) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_7bba487c44e95017"></a>
## `cmp_object_is_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_uchar ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_uchar`](../document.lm2#L2481):**

```lm2
document\binary\cmp\cmp_object_is_uchar(input_obj)
```

**Реализация C:** [cmp.c:3083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3083)

Источник: [cmp.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-516) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:516 (cmp: cmp_object_is_uchar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-516) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_b0b69161659ae720"></a>
## `cmp_object_is_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_uint ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_uint`](../document.lm2#L2486):**

```lm2
document\binary\cmp\cmp_object_is_uint(input_obj)
```

**Реализация C:** [cmp.c:3105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3105)

Источник: [cmp.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-518) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:518 (cmp: cmp_object_is_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-518) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_a63029ee591e75fe"></a>
## `cmp_object_is_uinteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_uinteger ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_uinteger`](../document.lm2#L2491):**

```lm2
document\binary\cmp\cmp_object_is_uinteger(input_obj)
```

**Реализация C:** [cmp.c:3130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3130)

Источник: [cmp.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:520 (cmp: cmp_object_is_uinteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_ff0157105cb8d1d3"></a>
## `cmp_object_is_ulong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_ulong ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_ulong`](../document.lm2#L2496):**

```lm2
document\binary\cmp\cmp_object_is_ulong(input_obj)
```

**Реализация C:** [cmp.c:3117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3117)

Источник: [cmp.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-519) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:519 (cmp: cmp_object_is_ulong)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-519) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_d1e4a15e0b84f446"></a>
## `cmp_object_is_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_is_ushort ( const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_is_ushort`](../document.lm2#L2501):**

```lm2
document\binary\cmp\cmp_object_is_ushort(input_obj)
```

**Реализация C:** [cmp.c:3093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3093)

Источник: [cmp.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-517) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:517 (cmp: cmp_object_is_ushort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-517) · [Адаптер LMX: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)


<a id="method-capi_e546ee344773b4e7"></a>
## `cmp_object_to_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `data` | `@` | Буфер для строки, бинарных данных или расширения MessagePack, читаемых через ctx. † |
| `buf_size` | `uint32_t` | Вместимость data в байтах; при извлечении строки нужно место для завершающего нулевого байта. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_to_bin ( cmp_ctx_t * ctx , const cmp_object_t * obj , void * data , uint32_t buf_size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_to_bin`](../document.lm2#L1312):**

```lm2
document\binary\cmp\cmp_object_to_bin(input_ctx input_obj input_data input_buf_size)
```

**Реализация C:** [cmp.c:3536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3536)

Источник: [cmp.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-551) · [Адаптер LMX: document.lm2:1300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1300)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:551 (cmp: cmp_object_to_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-551) · [Адаптер LMX: document.lm2:1300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1300)


<a id="method-capi_052002edec359ef7"></a>
## `cmp_object_to_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |
| `data` | `@char` | Буфер для строки, бинарных данных или расширения MessagePack, читаемых через ctx. † |
| `buf_size` | `uint32_t` | Вместимость data в байтах; при извлечении строки нужно место для завершающего нулевого байта. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_object_to_str ( cmp_ctx_t * ctx , const cmp_object_t * obj , char * data , uint32_t buf_size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_object_to_str`](../document.lm2#L1329):**

```lm2
document\binary\cmp\cmp_object_to_str(input_ctx input_obj input_data input_buf_size)
```

**Реализация C:** [cmp.c:3509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3509)

Источник: [cmp.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-550) · [Адаптер LMX: document.lm2:1317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1317)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:550 (cmp: cmp_object_to_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-550) · [Адаптер LMX: document.lm2:1317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1317)


<a id="method-capi_22f8817c61e3d3ba"></a>
## `cmp_read_array`

Считывает array из бэкэнда

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `@uint32_t` | Место для записи числа элементов из заголовка массива MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_array ( cmp_ctx_t * ctx , uint32_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_array`](../document.lm2#L1764):**

```lm2
document\binary\cmp\cmp_read_array(input_ctx input_size)
```

**Реализация C:** [cmp.c:2416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2416)

Источник: [cmp.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-311) · [Адаптер LMX: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755) · [cmp.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:312 (cmp: cmp_read_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755)


<a id="method-capi_7220f2a38690864d"></a>
## `cmp_read_bin`

Считывает упакованные двоичные данные с серверной части.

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

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_bin`](../document.lm2#L1204):**

```lm2
document\binary\cmp\cmp_read_bin(input_ctx input_data input_size)
```

**Реализация C:** [cmp.c:2396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2396)

Источник: [cmp.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-308) · [Адаптер LMX: document.lm2:1192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1192) · [cmp.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-309) · [Адаптер LMX: document.lm2:1192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1192)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:309 (cmp: cmp_read_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-309) · [Адаптер LMX: document.lm2:1192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1192)


<a id="method-capi_84ad69c964891e61"></a>
## `cmp_read_bin_size`

Считывает размер упакованных двоичных данных с серверной части.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `@uint32_t` | Место для записи длины данных в байтах из заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_bin_size ( cmp_ctx_t * ctx , uint32_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_bin_size`](../document.lm2#L1772):**

```lm2
document\binary\cmp\cmp_read_bin_size(input_ctx input_size)
```

**Реализация C:** [cmp.c:2378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2378)

Источник: [cmp.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-305) · [Адаптер LMX: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755) · [cmp.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:306 (cmp: cmp_read_bin_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755)


<a id="method-capi_84d40b2abdd0f6e5"></a>
## `cmp_read_bool`

Считывает boolean значение из бэкэнда

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `b` | `@native_bool` | Место для записи декодированного значения MessagePack: логическое значение. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_bool ( cmp_ctx_t * ctx , bool * b )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_bool`](../document.lm2#L1705):**

```lm2
document\binary\cmp\cmp_read_bool(input_ctx input_b)
```

**Реализация C:** [cmp.c:2298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2298)

Источник: [cmp.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-287) · [Адаптер LMX: document.lm2:1696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1696) · [cmp.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:1696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1696)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:288 (cmp: cmp_read_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:1696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1696)


<a id="method-capi_83de7996539440de"></a>
## `cmp_read_bool_as_u8`

Считывает boolean значение как unsigned char из серверной части; это полезно, если ваше приложение использует другой boolean type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `b` | `@uint8_t` | Место для записи декодированного значения MessagePack: логическое значение. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_bool_as_u8 ( cmp_ctx_t * ctx , uint8_t * b )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_bool_as_u8`](../document.lm2#L1840):**

```lm2
document\binary\cmp\cmp_read_bool_as_u8(input_ctx input_b)
```

**Реализация C:** [cmp.c:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2317)

Источник: [cmp.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-290) · [Адаптер LMX: document.lm2:1830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1830) · [cmp.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:1830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1830)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:294 (cmp: cmp_read_bool_as_u8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:1830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1830)


<a id="method-capi_10dc3be6cc15a17a"></a>
## `cmp_read_char`

Считывает integer со знаком, которое помещается в число char со знаком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `c` | `@int8_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_char ( cmp_ctx_t * ctx , int8_t * c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_char`](../document.lm2#L1461):**

```lm2
document\binary\cmp\cmp_read_char(input_ctx input_c)
```

**Реализация C:** [cmp.c:1862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1862)

Источник: [cmp.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451) · [cmp.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:247 (cmp: cmp_read_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451)


<a id="method-capi_cd203e526f8457d0"></a>
## `cmp_read_decimal`

Считывает значение с плавающей запятой (одинарной или с точностью double) из серверной части.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `d` | `@double` | Место для записи декодированного значения MessagePack: число с плавающей точкой. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_decimal ( cmp_ctx_t * ctx , double * d )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_decimal`](../document.lm2#L1343):**

```lm2
document\binary\cmp\cmp_read_decimal(input_ctx input_d)
```

**Реализация C:** [cmp.c:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2265)

Источник: [cmp.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-276) · [Адаптер LMX: document.lm2:1334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1334) · [cmp.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-281) · [Адаптер LMX: document.lm2:1334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1334)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:281 (cmp: cmp_read_decimal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-281) · [Адаптер LMX: document.lm2:1334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1334)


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

**Форма вызова [`cmp_read_double`](../document.lm2#L1350):**

```lm2
document\binary\cmp\cmp_read_double(input_ctx input_d)
```

**Реализация C:** [cmp.c:2249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2249)

Источник: [cmp.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-484) · [Адаптер LMX: document.lm2:1334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1334)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:484 (cmp: cmp_read_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-484) · [Адаптер LMX: document.lm2:1334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1334)


<a id="method-capi_8a0537806914a32c"></a>
## `cmp_read_ext`

Считывает расширенный type из серверной части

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

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_ext`](../document.lm2#L1648):**

```lm2
document\binary\cmp\cmp_read_ext(input_ctx input_type input_size input_data)
```

**Реализация C:** [cmp.c:2690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2690)

Источник: [cmp.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-320) · [Адаптер LMX: document.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1634) · [cmp.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-321) · [Адаптер LMX: document.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1634)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:321 (cmp: cmp_read_ext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-321) · [Адаптер LMX: document.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1634)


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

**Форма вызова [`cmp_read_ext16`](../document.lm2#L1605):**

```lm2
document\binary\cmp\cmp_read_ext16(input_ctx input_type input_size input_data)
```

**Реализация C:** [cmp.c:2627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2627)

Источник: [cmp.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-501) · [Адаптер LMX: document.lm2:1592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1592)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:501 (cmp: cmp_read_ext16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-501) · [Адаптер LMX: document.lm2:1592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1592)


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

**Форма вызова [`cmp_read_ext16_marker`](../document.lm2#L1587):**

```lm2
document\binary\cmp\cmp_read_ext16_marker(input_ctx input_type input_size)
```

**Реализация C:** [cmp.c:2610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2610)

Источник: [cmp.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-500) · [Адаптер LMX: document.lm2:1577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1577)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:500 (cmp: cmp_read_ext16_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-500) · [Адаптер LMX: document.lm2:1577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1577)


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

**Форма вызова [`cmp_read_ext32`](../document.lm2#L1658):**

```lm2
document\binary\cmp\cmp_read_ext32(input_ctx input_type input_size input_data)
```

**Реализация C:** [cmp.c:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2655)

Источник: [cmp.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-503) · [Адаптер LMX: document.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1634)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:503 (cmp: cmp_read_ext32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-503) · [Адаптер LMX: document.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1634)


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

**Форма вызова [`cmp_read_ext32_marker`](../document.lm2#L1620):**

```lm2
document\binary\cmp\cmp_read_ext32_marker(input_ctx input_type input_size)
```

**Реализация C:** [cmp.c:2638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2638)

Источник: [cmp.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-502) · [Адаптер LMX: document.lm2:1610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1610)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:502 (cmp: cmp_read_ext32_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-502) · [Адаптер LMX: document.lm2:1610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1610)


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

**Форма вызова [`cmp_read_ext8`](../document.lm2#L1691):**

```lm2
document\binary\cmp\cmp_read_ext8(input_ctx input_type input_size input_data)
```

**Реализация C:** [cmp.c:2599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2599)

Источник: [cmp.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:1678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1678)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:499 (cmp: cmp_read_ext8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:1678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1678)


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

**Форма вызова [`cmp_read_ext8_marker`](../document.lm2#L1673):**

```lm2
document\binary\cmp\cmp_read_ext8_marker(input_ctx input_type input_size)
```

**Реализация C:** [cmp.c:2582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2582)

Источник: [cmp.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-498) · [Адаптер LMX: document.lm2:1663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1663)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:498 (cmp: cmp_read_ext8_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-498) · [Адаптер LMX: document.lm2:1663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1663)


<a id="method-capi_fef7bf9cb72772a6"></a>
## `cmp_read_ext_marker`

Считывает маркер расширенного type из серверной части.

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

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_ext_marker`](../document.lm2#L1629):**

```lm2
document\binary\cmp\cmp_read_ext_marker(input_ctx input_type input_size)
```

**Реализация C:** [cmp.c:2666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2666)

Источник: [cmp.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-317) · [Адаптер LMX: document.lm2:1610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1610) · [cmp.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:1610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1610)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:318 (cmp: cmp_read_ext_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:1610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1610)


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

**Форма вызова [`cmp_read_fixext1`](../document.lm2#L1540):**

```lm2
document\binary\cmp\cmp_read_fixext1(input_ctx input_type input_data)
```

**Реализация C:** [cmp.c:2467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2467)

Источник: [cmp.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:488 (cmp: cmp_read_fixext1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)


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

**Форма вызова [`cmp_read_fixext16`](../document.lm2#L1548):**

```lm2
document\binary\cmp\cmp_read_fixext16(input_ctx input_type input_data)
```

**Реализация C:** [cmp.c:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2571)

Источник: [cmp.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:496 (cmp: cmp_read_fixext16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)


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

**Форма вызова [`cmp_read_fixext16_marker`](../document.lm2#L1497):**

```lm2
document\binary\cmp\cmp_read_fixext16_marker(input_ctx input_type)
```

**Реализация C:** [cmp.c:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2556)

Источник: [cmp.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-495) · [Адаптер LMX: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:495 (cmp: cmp_read_fixext16_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-495) · [Адаптер LMX: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)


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

**Форма вызова [`cmp_read_fixext1_marker`](../document.lm2#L1504):**

```lm2
document\binary\cmp\cmp_read_fixext1_marker(input_ctx input_type)
```

**Реализация C:** [cmp.c:2452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2452)

Источник: [cmp.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-487) · [Адаптер LMX: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:487 (cmp: cmp_read_fixext1_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-487) · [Адаптер LMX: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)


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

**Форма вызова [`cmp_read_fixext2`](../document.lm2#L1556):**

```lm2
document\binary\cmp\cmp_read_fixext2(input_ctx input_type input_data)
```

**Реализация C:** [cmp.c:2493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2493)

Источник: [cmp.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-490) · [Адаптер LMX: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:490 (cmp: cmp_read_fixext2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-490) · [Адаптер LMX: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)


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

**Форма вызова [`cmp_read_fixext2_marker`](../document.lm2#L1511):**

```lm2
document\binary\cmp\cmp_read_fixext2_marker(input_ctx input_type)
```

**Реализация C:** [cmp.c:2478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2478)

Источник: [cmp.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-489) · [Адаптер LMX: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:489 (cmp: cmp_read_fixext2_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-489) · [Адаптер LMX: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)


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

**Форма вызова [`cmp_read_fixext4`](../document.lm2#L1564):**

```lm2
document\binary\cmp\cmp_read_fixext4(input_ctx input_type input_data)
```

**Реализация C:** [cmp.c:2519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2519)

Источник: [cmp.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-492) · [Адаптер LMX: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:492 (cmp: cmp_read_fixext4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-492) · [Адаптер LMX: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)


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

**Форма вызова [`cmp_read_fixext4_marker`](../document.lm2#L1518):**

```lm2
document\binary\cmp\cmp_read_fixext4_marker(input_ctx input_type)
```

**Реализация C:** [cmp.c:2504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2504)

Источник: [cmp.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-491) · [Адаптер LMX: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:491 (cmp: cmp_read_fixext4_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-491) · [Адаптер LMX: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)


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

**Форма вызова [`cmp_read_fixext8`](../document.lm2#L1572):**

```lm2
document\binary\cmp\cmp_read_fixext8(input_ctx input_type input_data)
```

**Реализация C:** [cmp.c:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2545)

Источник: [cmp.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-494) · [Адаптер LMX: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:494 (cmp: cmp_read_fixext8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-494) · [Адаптер LMX: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)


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

**Форма вызова [`cmp_read_fixext8_marker`](../document.lm2#L1525):**

```lm2
document\binary\cmp\cmp_read_fixext8_marker(input_ctx input_type)
```

**Реализация C:** [cmp.c:2530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2530)

Источник: [cmp.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-493) · [Адаптер LMX: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:493 (cmp: cmp_read_fixext8_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-493) · [Адаптер LMX: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)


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

**Форма вызова [`cmp_read_float`](../document.lm2#L1363):**

```lm2
document\binary\cmp\cmp_read_float(input_ctx input_f)
```

**Реализация C:** [cmp.c:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2233)

Источник: [cmp.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-483) · [Адаптер LMX: document.lm2:1355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1355)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:483 (cmp: cmp_read_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-483) · [Адаптер LMX: document.lm2:1355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1355)


<a id="method-capi_3514fd0c28e1008c"></a>
## `cmp_read_int`

Считывает integer со знаком, которое помещается в число int со знаком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `i` | `@int32_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_int ( cmp_ctx_t * ctx , int32_t * i )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_int`](../document.lm2#L1401):**

```lm2
document\binary\cmp\cmp_read_int(input_ctx input_i)
```

**Реализация C:** [cmp.c:1920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1920)

Источник: [cmp.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:1391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1391) · [cmp.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-253) · [Адаптер LMX: document.lm2:1391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1391)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:253 (cmp: cmp_read_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-253) · [Адаптер LMX: document.lm2:1391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1391)


<a id="method-capi_1b54c8c3fd10a8d6"></a>
## `cmp_read_integer`

Читает integer со знаком

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `d` | `@int64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_integer ( cmp_ctx_t * ctx , int64_t * d )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_integer`](../document.lm2#L1424):**

```lm2
document\binary\cmp\cmp_read_integer(input_ctx input_d)
```

**Реализация C:** [cmp.c:2002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2002)

Источник: [cmp.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-258) · [Адаптер LMX: document.lm2:1414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1414) · [cmp.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-259) · [Адаптер LMX: document.lm2:1414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1414)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:259 (cmp: cmp_read_integer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-259) · [Адаптер LMX: document.lm2:1414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1414)


<a id="method-capi_66826444ede93677"></a>
## `cmp_read_long`

Считывает integer со знаком, которое помещается внутри длинного числа со знаком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `d` | `@int64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_long ( cmp_ctx_t * ctx , int64_t * d )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_long`](../document.lm2#L1433):**

```lm2
document\binary\cmp\cmp_read_long(input_ctx input_d)
```

**Реализация C:** [cmp.c:1958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1958)

Источник: [cmp.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-255) · [Адаптер LMX: document.lm2:1414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1414) · [cmp.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:1414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1414)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:256 (cmp: cmp_read_long)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:1414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1414)


<a id="method-capi_2240241f04c0eaf3"></a>
## `cmp_read_map`

Считывает карту из бэкэнда

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `@uint32_t` | Место для записи числа пар ключ/значение из заголовка map MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_map ( cmp_ctx_t * ctx , uint32_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_map`](../document.lm2#L1780):**

```lm2
document\binary\cmp\cmp_read_map(input_ctx input_size)
```

**Реализация C:** [cmp.c:2434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2434)

Источник: [cmp.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755) · [cmp.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:315 (cmp: cmp_read_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755)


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

**Форма вызова [`cmp_read_nfix`](../document.lm2#L1469):**

```lm2
document\binary\cmp\cmp_read_nfix(input_ctx input_c)
```

**Реализация C:** [cmp.c:1770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1770)

Источник: [cmp.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-468) · [Адаптер LMX: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:468 (cmp: cmp_read_nfix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-468) · [Адаптер LMX: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451)


<a id="method-capi_3a911def11096667"></a>
## `cmp_read_nil`

"Reads" (больше похоже на "skips") значение NULL из серверной части.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_nil ( cmp_ctx_t * ctx )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_nil`](../document.lm2#L2367):**

```lm2
document\binary\cmp\cmp_read_nil(input_ctx)
```

**Реализация C:** [cmp.c:2285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2285)

Источник: [cmp.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-284) · [Адаптер LMX: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360) · [cmp.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:285 (cmp: cmp_read_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360)


<a id="method-capi_a9b0ed096c10b257"></a>
## `cmp_read_object`

Считывает object из бэкэнда

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `obj` | `@cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_object ( cmp_ctx_t * ctx , cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_object`](../document.lm2#L1235):**

```lm2
document\binary\cmp\cmp_read_object(input_ctx input_obj)
```

**Реализация C:** [cmp.c:2701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2701)

Источник: [cmp.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-323) · [Адаптер LMX: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226) · [cmp.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-324) · [Адаптер LMX: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:324 (cmp: cmp_read_object)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-324) · [Адаптер LMX: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226)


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

**Форма вызова [`cmp_read_pfix`](../document.lm2#L1853):**

```lm2
document\binary\cmp\cmp_read_pfix(input_ctx input_c)
```

**Реализация C:** [cmp.c:1755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1755)

Источник: [cmp.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:467 (cmp: cmp_read_pfix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844)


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

**Форма вызова [`cmp_read_s16`](../document.lm2#L1377):**

```lm2
document\binary\cmp\cmp_read_s16(input_ctx input_s)
```

**Реализация C:** [cmp.c:1817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1817)

Источник: [cmp.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-472) · [Адаптер LMX: document.lm2:1368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1368)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:472 (cmp: cmp_read_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-472) · [Адаптер LMX: document.lm2:1368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1368)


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

**Форма вызова [`cmp_read_s32`](../document.lm2#L1409):**

```lm2
document\binary\cmp\cmp_read_s32(input_ctx input_i)
```

**Реализация C:** [cmp.c:1832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1832)

Источник: [cmp.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-473) · [Адаптер LMX: document.lm2:1391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1391)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:473 (cmp: cmp_read_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-473) · [Адаптер LMX: document.lm2:1391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1391)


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

**Форма вызова [`cmp_read_s64`](../document.lm2#L1446):**

```lm2
document\binary\cmp\cmp_read_s64(input_ctx input_l)
```

**Реализация C:** [cmp.c:1847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1847)

Источник: [cmp.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-474) · [Адаптер LMX: document.lm2:1437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1437)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:474 (cmp: cmp_read_s64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-474) · [Адаптер LMX: document.lm2:1437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1437)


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

**Форма вызова [`cmp_read_s8`](../document.lm2#L1477):**

```lm2
document\binary\cmp\cmp_read_s8(input_ctx input_c)
```

**Реализация C:** [cmp.c:1802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1802)

Источник: [cmp.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-471) · [Адаптер LMX: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:471 (cmp: cmp_read_s8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-471) · [Адаптер LMX: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451)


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

**Форма вызова [`cmp_read_sfix`](../document.lm2#L1485):**

```lm2
document\binary\cmp\cmp_read_sfix(input_ctx input_c)
```

**Реализация C:** [cmp.c:1785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1785)

Источник: [cmp.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:470 (cmp: cmp_read_sfix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451)


<a id="method-capi_d523b9e2044b9340"></a>
## `cmp_read_short`

Считывает integer со знаком, которое помещается внутри короткого числа со знаком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `s` | `@int16_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_short ( cmp_ctx_t * ctx , int16_t * s )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_short`](../document.lm2#L1386):**

```lm2
document\binary\cmp\cmp_read_short(input_ctx input_s)
```

**Реализация C:** [cmp.c:1888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1888)

Источник: [cmp.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:1368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1368) · [cmp.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:1368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1368)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:250 (cmp: cmp_read_short)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:1368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1368)


<a id="method-capi_504de11b9f9bc047"></a>
## `cmp_read_str`

Считывает string из серверной части; согласно спецификации, данные string должны быть закодированы с помощью UTF-8,.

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

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_str`](../document.lm2#L1221):**

```lm2
document\binary\cmp\cmp_read_str(input_ctx input_data input_size)
```

**Реализация C:** [cmp.c:2355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2355)

Источник: [cmp.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:1209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1209) · [cmp.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-303) · [Адаптер LMX: document.lm2:1209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1209)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:303 (cmp: cmp_read_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-303) · [Адаптер LMX: document.lm2:1209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1209)


<a id="method-capi_9bb4d90b6f6703fd"></a>
## `cmp_read_str_size`

Считывает размер string из серверной части

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `@uint32_t` | Место для записи длины данных в байтах из заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_str_size ( cmp_ctx_t * ctx , uint32_t * size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_str_size`](../document.lm2#L1788):**

```lm2
document\binary\cmp\cmp_read_str_size(input_ctx input_size)
```

**Реализация C:** [cmp.c:2336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2336)

Источник: [cmp.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755) · [cmp.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-297) · [Адаптер LMX: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:297 (cmp: cmp_read_str_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-297) · [Адаптер LMX: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755)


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

**Форма вызова [`cmp_read_u16`](../document.lm2#L1719):**

```lm2
document\binary\cmp\cmp_read_u16(input_ctx input_s)
```

**Реализация C:** [cmp.c:2025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2025)

Источник: [cmp.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-478) · [Адаптер LMX: document.lm2:1710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1710)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:478 (cmp: cmp_read_u16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-478) · [Адаптер LMX: document.lm2:1710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1710)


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

**Форма вызова [`cmp_read_u32`](../document.lm2#L1742):**

```lm2
document\binary\cmp\cmp_read_u32(input_ctx input_i)
```

**Реализация C:** [cmp.c:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2040)

Источник: [cmp.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1733)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:479 (cmp: cmp_read_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1733)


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

**Форма вызова [`cmp_read_u64`](../document.lm2#L1802):**

```lm2
document\binary\cmp\cmp_read_u64(input_ctx input_l)
```

**Реализация C:** [cmp.c:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2055)

Источник: [cmp.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-480) · [Адаптер LMX: document.lm2:1793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1793)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:480 (cmp: cmp_read_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-480) · [Адаптер LMX: document.lm2:1793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1793)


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

**Форма вызова [`cmp_read_u8`](../document.lm2#L1861):**

```lm2
document\binary\cmp\cmp_read_u8(input_ctx input_c)
```

**Реализация C:** [cmp.c:2010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2010)

Источник: [cmp.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-477) · [Адаптер LMX: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:477 (cmp: cmp_read_u8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-477) · [Адаптер LMX: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844)


<a id="method-capi_92e1efb8f0fc47e9"></a>
## `cmp_read_uchar`

Считывает unsigned integer, которое помещается в unsigned char.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `c` | `@uint8_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_uchar ( cmp_ctx_t * ctx , uint8_t * c )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_uchar`](../document.lm2#L1870):**

```lm2
document\binary\cmp\cmp_read_uchar(input_ctx input_c)
```

**Реализация C:** [cmp.c:2070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2070)

Источник: [cmp.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-261) · [Адаптер LMX: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844) · [cmp.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:262 (cmp: cmp_read_uchar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844)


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

**Форма вызова [`cmp_read_ufix`](../document.lm2#L1878):**

```lm2
document\binary\cmp\cmp_read_ufix(input_ctx input_c)
```

**Реализация C:** [cmp.c:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2006)

Источник: [cmp.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-476) · [Адаптер LMX: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:476 (cmp: cmp_read_ufix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-476) · [Адаптер LMX: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844)


<a id="method-capi_c2464ea62f5b12dc"></a>
## `cmp_read_uint`

Считывает unsigned integer, которое помещается в unsigned int.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `i` | `@uint32_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_uint ( cmp_ctx_t * ctx , uint32_t * i )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_uint`](../document.lm2#L1751):**

```lm2
document\binary\cmp\cmp_read_uint(input_ctx input_i)
```

**Реализация C:** [cmp.c:2131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2131)

Источник: [cmp.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1733) · [cmp.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-268) · [Адаптер LMX: document.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1733)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:268 (cmp: cmp_read_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-268) · [Адаптер LMX: document.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1733)


<a id="method-capi_2392dc9b597689fa"></a>
## `cmp_read_uinteger`

Читает unsigned integer

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `u` | `@uint64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_uinteger ( cmp_ctx_t * ctx , uint64_t * u )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_uinteger`](../document.lm2#L1816):**

```lm2
document\binary\cmp\cmp_read_uinteger(input_ctx input_u)
```

**Реализация C:** [cmp.c:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2228)

Источник: [cmp.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-273) · [Адаптер LMX: document.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1806) · [cmp.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1806)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:274 (cmp: cmp_read_uinteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1806)


<a id="method-capi_ce937626b4f2408a"></a>
## `cmp_read_ulong`

Считывает unsigned integer, которое помещается внутри unsigned длинного числа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `u` | `@uint64_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_ulong ( cmp_ctx_t * ctx , uint64_t * u )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_ulong`](../document.lm2#L1825):**

```lm2
document\binary\cmp\cmp_read_ulong(input_ctx input_u)
```

**Реализация C:** [cmp.c:2175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2175)

Источник: [cmp.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-270) · [Адаптер LMX: document.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1806) · [cmp.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1806)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:271 (cmp: cmp_read_ulong)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1806)


<a id="method-capi_3565f87b8344c943"></a>
## `cmp_read_ushort`

Считывает unsigned integer, которое помещается внутри unsigned короткого числа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `s` | `@uint16_t` | Место для записи декодированного значения MessagePack: целое число. Присваивается после успешной проверки типа и диапазона. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_read_ushort ( cmp_ctx_t * ctx , uint16_t * s )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_read_ushort`](../document.lm2#L1728):**

```lm2
document\binary\cmp\cmp_read_ushort(input_ctx input_s)
```

**Реализация C:** [cmp.c:2096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2096)

Источник: [cmp.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-264) · [Адаптер LMX: document.lm2:1710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1710) · [cmp.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:1710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1710)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:265 (cmp: cmp_read_ushort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:1710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1710)


<a id="method-capi_5b63fc542c28038f"></a>
## `cmp_skip_object`

Пропускает следующий object из серверной части. Если этот object является array или картой, эта function: - Если `obj` не `NULL`, заполните `obj` этим object - Установите для `ctx->error` значение `SKIP_DEPTH_LIMIT_EXCEEDED_ERROR` - Верните `false` В противном случае: - (Не трогайте `obj`) - Верните `true`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `obj` | `@cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_skip_object ( cmp_ctx_t * ctx , cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_skip_object`](../document.lm2#L1245):**

```lm2
document\binary\cmp\cmp_skip_object(input_ctx input_obj)
```

**Реализация C:** [cmp.c:2715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2715)

Источник: [cmp.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-326) · [Адаптер LMX: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226) · [cmp.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-336) · [Адаптер LMX: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:336 (cmp: cmp_skip_object)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-336) · [Адаптер LMX: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226)


<a id="method-capi_493d9dc6212d2306"></a>
## `cmp_skip_object_flat`

Это похоже на `cmp_skip_object`, за исключением того, что он допускает плоские array и карты. Если при пропуске такого array или карты эта function встретит другой array/карту, она: - Если `obj` не `NULL`, заполните `obj` этим (вложенным) object - Установите для `ctx->error` значение `SKIP_DEPTH_LIMIT_EXCEEDED_ERROR` - Верните `false` В противном случае: - (Не трогайте `obj`) - Возврат `true`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `obj` | `@cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_skip_object_flat ( cmp_ctx_t * ctx , cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_skip_object_flat`](../document.lm2#L1256):**

```lm2
document\binary\cmp\cmp_skip_object_flat(input_ctx input_obj)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предупреждение: это может привести к тому, что ваше приложение потратит неограниченное количество времени на чтение вложенных structure данных.  Если вы полностью не доверяете источнику данных, вам следует использовать `cmp_skip_object`.

</details>

**Реализация C:** [cmp.c:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2773)

Источник: [cmp.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-338) · [Адаптер LMX: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226) · [cmp.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-353) · [Адаптер LMX: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:353 (cmp: cmp_skip_object_flat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-353) · [Адаптер LMX: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226)


<a id="method-capi_9526864fafb9fcc2"></a>
## `cmp_skip_object_limit`

предупреждение: этот FUNCTION IS  устарел AND WILL BE REMOVED IN A FUTURE RELEASE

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

**Нативный результат:** `bool`.

**Форма вызова [`cmp_skip_object_limit`](../document.lm2#L1272):**

```lm2
document\binary\cmp\cmp_skip_object_limit(input_ctx input_obj input_limit)
```

<details>
<summary>Подробности из документации библиотеки</summary>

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

</details>

**Реализация C:** [cmp.c:2941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2941)

Источник: [cmp.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-365) · [Адаптер LMX: document.lm2:1261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1261) · [cmp.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-386) · [Адаптер LMX: document.lm2:1261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1261)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:386 (cmp: cmp_skip_object_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-386) · [Адаптер LMX: document.lm2:1261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1261)


<a id="method-capi_0db799b62e5aa7c1"></a>
## `cmp_skip_object_no_limit`

Это похоже на `cmp_skip_object`, за исключением того, что он постоянно пропускает вложенные structure данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_skip_object_no_limit ( cmp_ctx_t * ctx )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_skip_object_no_limit`](../document.lm2#L2374):**

```lm2
document\binary\cmp\cmp_skip_object_no_limit(input_ctx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предупреждение: это может привести к тому, что ваше приложение потратит неограниченное количество времени на чтение вложенных structure данных.  Если вы полностью не доверяете источнику данных, вам следует использовать `cmp_skip_object`.

</details>

**Реализация C:** [cmp.c:2864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2864)

Источник: [cmp.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360) · [cmp.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-363) · [Адаптер LMX: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:363 (cmp: cmp_skip_object_no_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-363) · [Адаптер LMX: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360)


<a id="method-capi_09dcba533d2ecf6b"></a>
## `cmp_strerror`

Возвращает строковое описание ошибки context CMP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |

**Тип результата LMX:** `const: @char`.

```c
const char * cmp_strerror ( cmp_ctx_t * ctx )
```

**Нативный результат:** `const char *`.

**Форма вызова [`cmp_strerror`](../document.lm2#L2356):**

```lm2
document\binary\cmp\cmp_strerror(input_ctx)
```

**Реализация C:** [cmp.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-807)

Источник: [cmp.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:2349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2349) · [cmp.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:2349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2349)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:148 (cmp: cmp_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:2349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2349)


<a id="method-capi_481dd9eb7c705fb6"></a>
## `cmp_version`

Возвращает версию CMP.

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint32_t`.

```c
uint32_t cmp_version ( void )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`cmp_version`](../document.lm2#L2344):**

```lm2
document\binary\cmp\cmp_version()
```

**Реализация C:** [cmp.c:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-799)

Источник: [cmp.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:2332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2332) · [cmp.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:2332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2332)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:142 (cmp: cmp_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:2332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2332)


<a id="method-capi_798f82f9d92ebb39"></a>
## `cmp_write_array`

Записывает array на серверную часть.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint32_t` | Число элементов в заголовке массива MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_array ( cmp_ctx_t * ctx , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_array`](../document.lm2#L1952):**

```lm2
document\binary\cmp\cmp_write_array(input_ctx input_size)
```

**Реализация C:** [cmp.c:1292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1292)

Источник: [cmp.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-220) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943) · [cmp.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:221 (cmp: cmp_write_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)

<a id="scenario-more_data_cmp_messagepack"></a>
**Записать и прочитать массив MessagePack**

Сохраним массив из целого -7 и строки ok в компактном формате MessagePack. Три небольших обработчика связывают cmp с обычным файловым потоком C.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/archives_cmp.lm2"

CmpMessagepack:
    return: int
    run:
        @Standard\File: file := Standard\tmpfile()
        document\binary\cmp\cmp_ctx_t: writer
        document\binary\cmp\cmp_ctx_t: reader
        uint32_t: count := 0
        uint32_t: capacity := 8
        int32_t: number := 0
        [8]char: text
        Standard\assert(file != 0)
        document\binary\cmp_init(@writer, file, CmpNative\readerCallback(), CmpNative\skipCallback(), CmpNative\writerCallback())
        Standard\assert(document\binary\cmp_write_array(@writer, 2))
        Standard\assert(document\binary\cmp_write_integer(@writer, -7))
        Standard\assert(document\binary\cmp_write_str(@writer, "ok", 2))
        Standard\rewind(file)
        document\binary\cmp_init(@reader, file, CmpNative\readerCallback(), CmpNative\skipCallback(), CmpNative\writerCallback())
        Standard\assert(document\binary\cmp_read_array(@reader, @count) && count = 2)
        Standard\assert(document\binary\cmp_read_int(@reader, @number) && number = -7)
        Standard\assert(document\binary\cmp_read_str(@reader, @text[0], @capacity) && capacity = 2 && Standard\strcmp(@text[0], "ok") = 0)
        Standard\assert(Standard\fclose(file) = 0)
        Standard\puts("MessagePack: [-7, ok]")
        return: 0
```

Повторное чтение проверяет длину массива, целое и строку. При чтении строки размер буфера передаётся на вход и заменяется фактической длиной без завершающего нуля.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cmp_messagepack.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cmp_messagepack.lm3&lang=ru&ref=main#line-1)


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

**Форма вызова [`cmp_write_array16`](../document.lm2#L1903):**

```lm2
document\binary\cmp\cmp_write_array16(input_ctx input_size)
```

**Реализация C:** [cmp.c:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1266)

Источник: [cmp.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-439) · [Адаптер LMX: document.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1895)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:439 (cmp: cmp_write_array16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-439) · [Адаптер LMX: document.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1895)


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

**Форма вызова [`cmp_write_array32`](../document.lm2#L1959):**

```lm2
document\binary\cmp\cmp_write_array32(input_ctx input_size)
```

**Реализация C:** [cmp.c:1279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1279)

Источник: [cmp.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-440) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:440 (cmp: cmp_write_array32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-440) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)


<a id="method-capi_f7319ee4b9eb8076"></a>
## `cmp_write_bin`

Записывает двоичные данные на серверную часть

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const: @` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_bin ( cmp_ctx_t * ctx , const void * data , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_bin`](../document.lm2#L805):**

```lm2
document\binary\cmp\cmp_write_bin(input_ctx input_data input_size)
```

**Реализация C:** [cmp.c:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1249)

Источник: [cmp.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-793) · [cmp.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-793)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:212 (cmp: cmp_write_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-793)


<a id="method-capi_cd257871b9acd186"></a>
## `cmp_write_bin16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const: @` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint16_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_bin16 ( cmp_ctx_t * ctx , const void * data , uint16_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_bin16`](../document.lm2#L788):**

```lm2
document\binary\cmp\cmp_write_bin16(input_ctx input_data input_size)
```

**Реализация C:** [cmp.c:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1199)

Источник: [cmp.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-434) · [Адаптер LMX: document.lm2:777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-777)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:434 (cmp: cmp_write_bin16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-434) · [Адаптер LMX: document.lm2:777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-777)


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

**Форма вызова [`cmp_write_bin16_marker`](../document.lm2#L1911):**

```lm2
document\binary\cmp\cmp_write_bin16_marker(input_ctx input_size)
```

**Реализация C:** [cmp.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1186)

Источник: [cmp.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1895)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:433 (cmp: cmp_write_bin16_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1895)


<a id="method-capi_cab43d4d75b94f6b"></a>
## `cmp_write_bin32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const: @` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_bin32 ( cmp_ctx_t * ctx , const void * data , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_bin32`](../document.lm2#L814):**

```lm2
document\binary\cmp\cmp_write_bin32(input_ctx input_data input_size)
```

**Реализация C:** [cmp.c:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1226)

Источник: [cmp.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-793)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:436 (cmp: cmp_write_bin32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-793)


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

**Форма вызова [`cmp_write_bin32_marker`](../document.lm2#L1967):**

```lm2
document\binary\cmp\cmp_write_bin32_marker(input_ctx input_size)
```

**Реализация C:** [cmp.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1213)

Источник: [cmp.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-435) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:435 (cmp: cmp_write_bin32_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-435) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)


<a id="method-capi_ddb1239a2dd62fc1"></a>
## `cmp_write_bin8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const: @` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint8_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_bin8 ( cmp_ctx_t * ctx , const void * data , uint8_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_bin8`](../document.lm2#L830):**

```lm2
document\binary\cmp\cmp_write_bin8(input_ctx input_data input_size)
```

**Реализация C:** [cmp.c:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1172)

Источник: [cmp.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-819)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:432 (cmp: cmp_write_bin8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-819)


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

**Форма вызова [`cmp_write_bin8_marker`](../document.lm2#L2101):**

```lm2
document\binary\cmp\cmp_write_bin8_marker(input_ctx input_size)
```

**Реализация C:** [cmp.c:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1161)

Источник: [cmp.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-431) · [Адаптер LMX: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2092)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:431 (cmp: cmp_write_bin8_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-431) · [Адаптер LMX: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2092)


<a id="method-capi_47d19190a37e840b"></a>
## `cmp_write_bin_marker`

Записывает маркер двоичных данных на серверную часть. Это полезно, если вы записываете данные порциями, а не по одному.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_bin_marker ( cmp_ctx_t * ctx , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_bin_marker`](../document.lm2#L1977):**

```lm2
document\binary\cmp\cmp_write_bin_marker(input_ctx input_size)
```

**Реализация C:** [cmp.c:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1240)

Источник: [cmp.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943) · [cmp.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:218 (cmp: cmp_write_bin_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)


<a id="method-capi_b784a2e284b05fc3"></a>
## `cmp_write_bool`

Записывает boolean значение в серверную часть

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `b` | `native_bool` | Значение для записи в MessagePack: логическое значение. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_bool ( cmp_ctx_t * ctx , bool b )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_bool`](../document.lm2#L1168):**

```lm2
document\binary\cmp\cmp_write_bool(input_ctx input_b)
```

<a id="worked-capi_b784a2e284b05fc3"></a>
**Пример на LMX · `cmp_write_bool`**

Сохраним ответ `cmp_write_bool` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := document\binary\cmp\cmp_write_bool(ctx b)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [cmp.c:1006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1006)

Источник: [cmp.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:1159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1159) · [cmp.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:1159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1159)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:174 (cmp: cmp_write_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:1159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1159)


<a id="method-capi_28824b8a4487b1d1"></a>
## `cmp_write_decimal`

Записывает значение с плавающей запятой (одинарной точности или точности double) на серверную часть.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `d` | `double` | Значение для записи в MessagePack: число с плавающей точкой. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_decimal ( cmp_ctx_t * ctx , double d )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_decimal`](../document.lm2#L844):**

```lm2
document\binary\cmp\cmp_write_decimal(input_ctx input_d)
```

**Реализация C:** [cmp.c:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-983)

Источник: [cmp.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-835) · [cmp.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-835)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:161 (cmp: cmp_write_decimal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-835)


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

**Форма вызова [`cmp_write_double`](../document.lm2#L851):**

```lm2
document\binary\cmp\cmp_write_double(input_ctx input_d)
```

**Реализация C:** [cmp.c:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-964)

Источник: [cmp.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-419) · [Адаптер LMX: document.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-835)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:419 (cmp: cmp_write_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-419) · [Адаптер LMX: document.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-835)


<a id="method-capi_3831e1bf4c984107"></a>
## `cmp_write_ext`

Записывает расширенный type в бэкэнд

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |
| `data` | `const: @` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_ext ( cmp_ctx_t * ctx , int8_t type , uint32_t size , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_ext`](../document.lm2#L1110):**

```lm2
document\binary\cmp\cmp_write_ext(input_ctx input_type input_size input_data)
```

**Реализация C:** [cmp.c:1558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1558)

Источник: [cmp.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-226) · [Адаптер LMX: document.lm2:1096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1096) · [cmp.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:1096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1096)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:227 (cmp: cmp_write_ext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:1096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1096)


<a id="method-capi_7e9e698e49a5f143"></a>
## `cmp_write_ext16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `size` | `uint16_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |
| `data` | `const: @` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_ext16 ( cmp_ctx_t * ctx , int8_t type , uint16_t size , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_ext16`](../document.lm2#L1064):**

```lm2
document\binary\cmp\cmp_write_ext16(input_ctx input_type input_size input_data)
```

**Реализация C:** [cmp.c:1499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1499)

Источник: [cmp.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-461) · [Адаптер LMX: document.lm2:1051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1051)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:461 (cmp: cmp_write_ext16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-461) · [Адаптер LMX: document.lm2:1051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1051)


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

**Форма вызова [`cmp_write_ext16_marker`](../document.lm2#L1046):**

```lm2
document\binary\cmp\cmp_write_ext16_marker(input_ctx input_type input_size)
```

**Реализация C:** [cmp.c:1481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1481)

Источник: [cmp.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-460) · [Адаптер LMX: document.lm2:1035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1035)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:460 (cmp: cmp_write_ext16_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-460) · [Адаптер LMX: document.lm2:1035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1035)


<a id="method-capi_616527daebee7c3d"></a>
## `cmp_write_ext32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |
| `data` | `const: @` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_ext32 ( cmp_ctx_t * ctx , int8_t type , uint32_t size , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_ext32`](../document.lm2#L1120):**

```lm2
document\binary\cmp\cmp_write_ext32(input_ctx input_type input_size input_data)
```

**Реализация C:** [cmp.c:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1528)

Источник: [cmp.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-464) · [Адаптер LMX: document.lm2:1096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1096)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:464 (cmp: cmp_write_ext32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-464) · [Адаптер LMX: document.lm2:1096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1096)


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

**Форма вызова [`cmp_write_ext32_marker`](../document.lm2#L1080):**

```lm2
document\binary\cmp\cmp_write_ext32_marker(input_ctx input_type input_size)
```

**Реализация C:** [cmp.c:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1510)

Источник: [cmp.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-463) · [Адаптер LMX: document.lm2:1069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1069)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:463 (cmp: cmp_write_ext32_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-463) · [Адаптер LMX: document.lm2:1069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1069)


<a id="method-capi_6bae142263d72eed"></a>
## `cmp_write_ext8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `size` | `uint8_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |
| `data` | `const: @` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_ext8 ( cmp_ctx_t * ctx , int8_t type , uint8_t size , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_ext8`](../document.lm2#L1154):**

```lm2
document\binary\cmp\cmp_write_ext8(input_ctx input_type input_size input_data)
```

**Реализация C:** [cmp.c:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1470)

Источник: [cmp.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-458) · [Адаптер LMX: document.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1141)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:458 (cmp: cmp_write_ext8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-458) · [Адаптер LMX: document.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1141)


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

**Форма вызова [`cmp_write_ext8_marker`](../document.lm2#L1136):**

```lm2
document\binary\cmp\cmp_write_ext8_marker(input_ctx input_type input_size)
```

**Реализация C:** [cmp.c:1454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1454)

Источник: [cmp.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-457) · [Адаптер LMX: document.lm2:1125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1125)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:457 (cmp: cmp_write_ext8_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-457) · [Адаптер LMX: document.lm2:1125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1125)


<a id="method-capi_abf4f14fe8d5eb9b"></a>
## `cmp_write_ext_marker`

Записывает маркер расширенного type в серверную часть. Это полезно, если вы хотите записывать данные type порциями, а не по одному.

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

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_ext_marker`](../document.lm2#L1091):**

```lm2
document\binary\cmp\cmp_write_ext_marker(input_ctx input_type input_size)
```

**Реализация C:** [cmp.c:1539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1539)

Источник: [cmp.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:1069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1069) · [cmp.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:1069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1069)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:234 (cmp: cmp_write_ext_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:1069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1069)


<a id="method-capi_a983a6e7bdc377da"></a>
## `cmp_write_false`

Записывает false на серверную часть

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_false ( cmp_ctx_t * ctx )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_false`](../document.lm2#L2381):**

```lm2
document\binary\cmp\cmp_write_false(input_ctx)
```

**Реализация C:** [cmp.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1002)

Источник: [cmp.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360) · [cmp.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:171 (cmp: cmp_write_false)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360)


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

**Форма вызова [`cmp_write_fixarray`](../document.lm2#L2108):**

```lm2
document\binary\cmp\cmp_write_fixarray(input_ctx input_size)
```

**Реализация C:** [cmp.c:1258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1258)

Источник: [cmp.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-438) · [Адаптер LMX: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2092)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:438 (cmp: cmp_write_fixarray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-438) · [Адаптер LMX: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2092)


<a id="method-capi_8a2bfaef832b60d8"></a>
## `cmp_write_fixext1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `data` | `const: @` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixext1 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixext1`](../document.lm2#L998):**

```lm2
document\binary\cmp\cmp_write_fixext1(input_ctx input_type input_data)
```

**Реализация C:** [cmp.c:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1355)

Источник: [cmp.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-447) · [Адаптер LMX: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-988)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:447 (cmp: cmp_write_fixext1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-447) · [Адаптер LMX: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-988)


<a id="method-capi_b1b62887f7b19663"></a>
## `cmp_write_fixext16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `data` | `const: @` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixext16 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixext16`](../document.lm2#L1006):**

```lm2
document\binary\cmp\cmp_write_fixext16(input_ctx input_type input_data)
```

**Реализация C:** [cmp.c:1443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1443)

Источник: [cmp.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-455) · [Адаптер LMX: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-988)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:455 (cmp: cmp_write_fixext16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-455) · [Адаптер LMX: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-988)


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

**Форма вызова [`cmp_write_fixext16_marker`](../document.lm2#L955):**

```lm2
document\binary\cmp\cmp_write_fixext16_marker(input_ctx input_type)
```

**Реализация C:** [cmp.c:1432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1432)

Источник: [cmp.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-454) · [Адаптер LMX: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-947)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:454 (cmp: cmp_write_fixext16_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-454) · [Адаптер LMX: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-947)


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

**Форма вызова [`cmp_write_fixext1_marker`](../document.lm2#L962):**

```lm2
document\binary\cmp\cmp_write_fixext1_marker(input_ctx input_type)
```

**Реализация C:** [cmp.c:1344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1344)

Источник: [cmp.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-446) · [Адаптер LMX: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-947)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:446 (cmp: cmp_write_fixext1_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-446) · [Адаптер LMX: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-947)


<a id="method-capi_2a800ce247d9cbdc"></a>
## `cmp_write_fixext2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `data` | `const: @` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixext2 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixext2`](../document.lm2#L1014):**

```lm2
document\binary\cmp\cmp_write_fixext2(input_ctx input_type input_data)
```

**Реализация C:** [cmp.c:1377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1377)

Источник: [cmp.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-449) · [Адаптер LMX: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-988)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:449 (cmp: cmp_write_fixext2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-449) · [Адаптер LMX: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-988)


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

**Форма вызова [`cmp_write_fixext2_marker`](../document.lm2#L969):**

```lm2
document\binary\cmp\cmp_write_fixext2_marker(input_ctx input_type)
```

**Реализация C:** [cmp.c:1366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1366)

Источник: [cmp.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-448) · [Адаптер LMX: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-947)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:448 (cmp: cmp_write_fixext2_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-448) · [Адаптер LMX: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-947)


<a id="method-capi_bbaa73d8af176a04"></a>
## `cmp_write_fixext4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `data` | `const: @` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixext4 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixext4`](../document.lm2#L1022):**

```lm2
document\binary\cmp\cmp_write_fixext4(input_ctx input_type input_data)
```

**Реализация C:** [cmp.c:1399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1399)

Источник: [cmp.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-451) · [Адаптер LMX: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-988)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:451 (cmp: cmp_write_fixext4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-451) · [Адаптер LMX: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-988)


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

**Форма вызова [`cmp_write_fixext4_marker`](../document.lm2#L976):**

```lm2
document\binary\cmp\cmp_write_fixext4_marker(input_ctx input_type)
```

**Реализация C:** [cmp.c:1388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1388)

Источник: [cmp.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-450) · [Адаптер LMX: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-947)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:450 (cmp: cmp_write_fixext4_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-450) · [Адаптер LMX: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-947)


<a id="method-capi_d4609ac2e34c47af"></a>
## `cmp_write_fixext8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `type` | `int8_t` | Знаковая метка типа расширения MessagePack для заголовка. † |
| `data` | `const: @` | Байты данных для сериализации после заголовка MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_fixext8 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_fixext8`](../document.lm2#L1030):**

```lm2
document\binary\cmp\cmp_write_fixext8(input_ctx input_type input_data)
```

**Реализация C:** [cmp.c:1421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1421)

Источник: [cmp.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-453) · [Адаптер LMX: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-988)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:453 (cmp: cmp_write_fixext8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-453) · [Адаптер LMX: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-988)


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

**Форма вызова [`cmp_write_fixext8_marker`](../document.lm2#L983):**

```lm2
document\binary\cmp\cmp_write_fixext8_marker(input_ctx input_type)
```

**Реализация C:** [cmp.c:1410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1410)

Источник: [cmp.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-947)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:452 (cmp: cmp_write_fixext8_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-947)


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

**Форма вызова [`cmp_write_fixmap`](../document.lm2#L2115):**

```lm2
document\binary\cmp\cmp_write_fixmap(input_ctx input_size)
```

**Реализация C:** [cmp.c:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1301)

Источник: [cmp.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-442) · [Адаптер LMX: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2092)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:442 (cmp: cmp_write_fixmap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-442) · [Адаптер LMX: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2092)


<a id="method-capi_4d65966295a18e77"></a>
## `cmp_write_fixstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const: @char` | Байты данных для сериализации после заголовка MessagePack. † |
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

**Реализация C:** [cmp.c:1028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1028)

Источник: [cmp.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-423) · [Адаптер LMX: document.lm2:752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-752)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:423 (cmp: cmp_write_fixstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-423) · [Адаптер LMX: document.lm2:752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-752)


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

**Форма вызова [`cmp_write_fixstr_marker`](../document.lm2#L2123):**

```lm2
document\binary\cmp\cmp_write_fixstr_marker(input_ctx input_size)
```

**Реализация C:** [cmp.c:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1020)

Источник: [cmp.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-422) · [Адаптер LMX: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2092)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:422 (cmp: cmp_write_fixstr_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-422) · [Адаптер LMX: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2092)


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

**Форма вызова [`cmp_write_float`](../document.lm2#L864):**

```lm2
document\binary\cmp\cmp_write_float(input_ctx input_f)
```

**Реализация C:** [cmp.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-941)

Источник: [cmp.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-856)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:418 (cmp: cmp_write_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-856)


<a id="method-capi_c92bc0c0b3b53402"></a>
## `cmp_write_integer`

Записывает integer со знаком в серверную часть

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `d` | `int64_t` | Значение для записи в MessagePack: целое число. Значение сериализуется через writer контекста. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_integer ( cmp_ctx_t * ctx , int64_t d )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_integer`](../document.lm2#L904):**

```lm2
document\binary\cmp\cmp_write_integer(input_ctx input_d)
```

<a id="worked-capi_c92bc0c0b3b53402"></a>
**Пример на LMX · `cmp_write_integer`**

Сохраним ответ `cmp_write_integer` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := document\binary\cmp\cmp_write_integer(ctx d)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [cmp.c:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-874)

Источник: [cmp.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-895) · [cmp.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-895)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:151 (cmp: cmp_write_integer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-895)


<a id="method-capi_587d1535266d2638"></a>
## `cmp_write_map`

Записывает карту в бэкэнд.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint32_t` | Число пар ключ/значение в заголовке map MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_map ( cmp_ctx_t * ctx , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_map`](../document.lm2#L1985):**

```lm2
document\binary\cmp\cmp_write_map(input_ctx input_size)
```

<a id="worked-capi_587d1535266d2638"></a>
**Пример на LMX · `cmp_write_map`**

Сохраним ответ `cmp_write_map` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := document\binary\cmp\cmp_write_map(ctx size)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [cmp.c:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1335)

Источник: [cmp.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943) · [cmp.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:224 (cmp: cmp_write_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)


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

**Форма вызова [`cmp_write_map16`](../document.lm2#L1918):**

```lm2
document\binary\cmp\cmp_write_map16(input_ctx input_size)
```

**Реализация C:** [cmp.c:1309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1309)

Источник: [cmp.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1895)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:443 (cmp: cmp_write_map16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1895)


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

**Форма вызова [`cmp_write_map32`](../document.lm2#L1992):**

```lm2
document\binary\cmp\cmp_write_map32(input_ctx input_size)
```

**Реализация C:** [cmp.c:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1322)

Источник: [cmp.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-444) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:444 (cmp: cmp_write_map32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-444) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)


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

**Форма вызова [`cmp_write_nfix`](../document.lm2#L929):**

```lm2
document\binary\cmp\cmp_write_nfix(input_ctx input_c)
```

**Реализация C:** [cmp.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-822)

Источник: [cmp.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-403) · [Адаптер LMX: document.lm2:921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-921)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:403 (cmp: cmp_write_nfix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-403) · [Адаптер LMX: document.lm2:921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-921)


<a id="method-capi_8a6b8dfd0594c33f"></a>
## `cmp_write_nil`

Записывает NULL на серверную часть.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_nil ( cmp_ctx_t * ctx )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_nil`](../document.lm2#L2388):**

```lm2
document\binary\cmp\cmp_write_nil(input_ctx)
```

<a id="worked-capi_8a6b8dfd0594c33f"></a>
**Пример на LMX · `cmp_write_nil`**

Сохраним ответ `cmp_write_nil` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := document\binary\cmp\cmp_write_nil(ctx)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [cmp.c:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-994)

Источник: [cmp.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-164) · [Адаптер LMX: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360) · [cmp.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:165 (cmp: cmp_write_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360)


<a id="method-capi_d9ddecef8467c90d"></a>
## `cmp_write_object`

Записывает object в бэкэнд

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_object ( cmp_ctx_t * ctx , const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_object`](../document.lm2#L1286):**

```lm2
document\binary\cmp\cmp_write_object(input_ctx input_obj)
```

**Реализация C:** [cmp.c:1577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1577)

Источник: [cmp.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-236) · [Адаптер LMX: document.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1277) · [cmp.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1277)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:237 (cmp: cmp_write_object)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1277)


<a id="method-capi_48b11c380099c404"></a>
## `cmp_write_object_v4`

Записывает object на серверную часть. Это позволяет избежать использования маркера STR8, который не поддерживается MessagePack v4, версией, реализованной многими другими библиотеками MessagePack.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `obj` | `const: @cmp_object_t` | Декодированный объект MessagePack: тип, скалярное значение либо длина контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_object_v4 ( cmp_ctx_t * ctx , const cmp_object_t * obj )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_object_v4`](../document.lm2#L1295):**

```lm2
document\binary\cmp\cmp_write_object_v4(input_ctx input_obj)
```

**Реализация C:** [cmp.c:1671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1671)

Источник: [cmp.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-239) · [Адаптер LMX: document.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1277) · [cmp.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1277)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:244 (cmp: cmp_write_object_v4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1277)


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

**Форма вызова [`cmp_write_pfix`](../document.lm2#L2074):**

```lm2
document\binary\cmp\cmp_write_pfix(input_ctx input_c)
```

**Реализация C:** [cmp.c:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-814)

Источник: [cmp.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-402) · [Адаптер LMX: document.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2066)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:402 (cmp: cmp_write_pfix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-402) · [Адаптер LMX: document.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2066)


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

**Форма вызова [`cmp_write_s16`](../document.lm2#L877):**

```lm2
document\binary\cmp\cmp_write_s16(input_ctx input_s)
```

**Реализация C:** [cmp.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-847)

Источник: [cmp.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-407) · [Адаптер LMX: document.lm2:869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-869)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:407 (cmp: cmp_write_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-407) · [Адаптер LMX: document.lm2:869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-869)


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

**Форма вызова [`cmp_write_s32`](../document.lm2#L890):**

```lm2
document\binary\cmp\cmp_write_s32(input_ctx input_i)
```

**Реализация C:** [cmp.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-856)

Источник: [cmp.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-408) · [Адаптер LMX: document.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-882)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:408 (cmp: cmp_write_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-408) · [Адаптер LMX: document.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-882)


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

**Форма вызова [`cmp_write_s64`](../document.lm2#L916):**

```lm2
document\binary\cmp\cmp_write_s64(input_ctx input_l)
```

**Реализация C:** [cmp.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-865)

Источник: [cmp.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-409) · [Адаптер LMX: document.lm2:908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-908)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:409 (cmp: cmp_write_s64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-409) · [Адаптер LMX: document.lm2:908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-908)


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

**Форма вызова [`cmp_write_s8`](../document.lm2#L936):**

```lm2
document\binary\cmp\cmp_write_s8(input_ctx input_c)
```

**Реализация C:** [cmp.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-840)

Источник: [cmp.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-406) · [Адаптер LMX: document.lm2:921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-921)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:406 (cmp: cmp_write_s8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-406) · [Адаптер LMX: document.lm2:921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-921)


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

**Форма вызова [`cmp_write_sfix`](../document.lm2#L943):**

```lm2
document\binary\cmp\cmp_write_sfix(input_ctx input_c)
```

**Реализация C:** [cmp.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-830)

Источник: [cmp.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-921)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:405 (cmp: cmp_write_sfix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-921)


<a id="method-capi_d98cbbd83f8b4c6f"></a>
## `cmp_write_str`

Записывает string в серверную часть; согласно спецификации MessagePack, это должно быть закодировано с использованием UTF-8, , но CMP оставляет эту работу программисту.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const: @char` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str ( cmp_ctx_t * ctx , const char * data , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str`](../document.lm2#L726):**

```lm2
document\binary\cmp\cmp_write_str(input_ctx input_data input_size)
```

**Реализация C:** [cmp.c:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1141)

Источник: [cmp.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-713) · [cmp.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-713)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:186 (cmp: cmp_write_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-713)


<a id="method-capi_82f40d3ba4b38e2a"></a>
## `cmp_write_str16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const: @char` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint16_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str16 ( cmp_ctx_t * ctx , const char * data , uint16_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str16`](../document.lm2#L708):**

```lm2
document\binary\cmp\cmp_write_str16(input_ctx input_data input_size)
```

**Реализация C:** [cmp.c:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1080)

Источник: [cmp.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-427) · [Адаптер LMX: document.lm2:697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-697)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:427 (cmp: cmp_write_str16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-427) · [Адаптер LMX: document.lm2:697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-697)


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

**Форма вызова [`cmp_write_str16_marker`](../document.lm2#L1926):**

```lm2
document\binary\cmp\cmp_write_str16_marker(input_ctx input_size)
```

**Реализация C:** [cmp.c:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1067)

Источник: [cmp.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-426) · [Адаптер LMX: document.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1895)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:426 (cmp: cmp_write_str16_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-426) · [Адаптер LMX: document.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1895)


<a id="method-capi_3313000eb1c39f14"></a>
## `cmp_write_str32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const: @char` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str32 ( cmp_ctx_t * ctx , const char * data , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str32`](../document.lm2#L735):**

```lm2
document\binary\cmp\cmp_write_str32(input_ctx input_data input_size)
```

**Реализация C:** [cmp.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1107)

Источник: [cmp.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-429) · [Адаптер LMX: document.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-713)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:429 (cmp: cmp_write_str32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-429) · [Адаптер LMX: document.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-713)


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

**Форма вызова [`cmp_write_str32_marker`](../document.lm2#L2000):**

```lm2
document\binary\cmp\cmp_write_str32_marker(input_ctx input_size)
```

**Реализация C:** [cmp.c:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1094)

Источник: [cmp.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-428) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:428 (cmp: cmp_write_str32_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-428) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)


<a id="method-capi_c63e11c28651fd46"></a>
## `cmp_write_str8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const: @char` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint8_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str8 ( cmp_ctx_t * ctx , const char * data , uint8_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str8`](../document.lm2#L772):**

```lm2
document\binary\cmp\cmp_write_str8(input_ctx input_data input_size)
```

**Реализация C:** [cmp.c:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1053)

Источник: [cmp.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-425) · [Адаптер LMX: document.lm2:752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-752)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:425 (cmp: cmp_write_str8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-425) · [Адаптер LMX: document.lm2:752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-752)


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

**Форма вызова [`cmp_write_str8_marker`](../document.lm2#L2131):**

```lm2
document\binary\cmp\cmp_write_str8_marker(input_ctx input_size)
```

**Реализация C:** [cmp.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1042)

Источник: [cmp.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-424) · [Адаптер LMX: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2092)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:424 (cmp: cmp_write_str8_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-424) · [Адаптер LMX: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2092)


<a id="method-capi_43010949c1792447"></a>
## `cmp_write_str_marker`

Записывает строковый маркер в серверную часть. Это полезно, если вы записываете данные порциями, а не по одному.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str_marker ( cmp_ctx_t * ctx , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str_marker`](../document.lm2#L2010):**

```lm2
document\binary\cmp\cmp_write_str_marker(input_ctx input_size)
```

**Реализация C:** [cmp.c:1121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1121)

Источник: [cmp.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943) · [cmp.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:200 (cmp: cmp_write_str_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)


<a id="method-capi_1eeba44b5b193d99"></a>
## `cmp_write_str_marker_v4`

Записывает строковый маркер в серверную часть. Это полезно, если вы записываете данные порциями, а не по одному. Это позволяет избежать использования маркера STR8, который не поддерживается MessagePack v4, версией, реализованной многими другими библиотеками MessagePack. В этом случае не предполагается никакого кодирования, но это не имеет значения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str_marker_v4 ( cmp_ctx_t * ctx , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str_marker_v4`](../document.lm2#L2021):**

```lm2
document\binary\cmp\cmp_write_str_marker_v4(input_ctx input_size)
```

**Реализация C:** [cmp.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1132)

Источник: [cmp.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943) · [cmp.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:209 (cmp: cmp_write_str_marker_v4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1943)


<a id="method-capi_49aca786596f7d3c"></a>
## `cmp_write_str_v4`

Записывает string в серверную часть. Это позволяет избежать использования маркера STR8, который не поддерживается MessagePack v4, версией, реализованной многими другими библиотеками MessagePack. В этом случае не предполагается никакого кодирования, но это не имеет значения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `data` | `const: @char` | Байты данных для сериализации после заголовка MessagePack. † |
| `size` | `uint32_t` | Длина данных в байтах для заголовка MessagePack; завершающий нуль строки не входит в длину. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_str_v4 ( cmp_ctx_t * ctx , const char * data , uint32_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_str_v4`](../document.lm2#L747):**

```lm2
document\binary\cmp\cmp_write_str_v4(input_ctx input_data input_size)
```

**Реализация C:** [cmp.c:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1152)

Источник: [cmp.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-713) · [cmp.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-713)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:194 (cmp: cmp_write_str_v4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-713)


<a id="method-capi_b8a09e70b3398efd"></a>
## `cmp_write_true`

Пишет правду на серверную часть

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_true ( cmp_ctx_t * ctx )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_true`](../document.lm2#L2395):**

```lm2
document\binary\cmp\cmp_write_true(input_ctx)
```

**Реализация C:** [cmp.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-998)

Источник: [cmp.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360) · [cmp.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:168 (cmp: cmp_write_true)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360)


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

**Форма вызова [`cmp_write_u16`](../document.lm2#L1891):**

```lm2
document\binary\cmp\cmp_write_u16(input_ctx input_s)
```

**Реализация C:** [cmp.c:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-900)

Источник: [cmp.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:1883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1883)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:413 (cmp: cmp_write_u16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:1883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1883)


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

**Форма вызова [`cmp_write_u32`](../document.lm2#L1939):**

```lm2
document\binary\cmp\cmp_write_u32(input_ctx input_i)
```

**Реализация C:** [cmp.c:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-909)

Источник: [cmp.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-414) · [Адаптер LMX: document.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1931)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:414 (cmp: cmp_write_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-414) · [Адаптер LMX: document.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1931)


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

**Форма вызова [`cmp_write_u64`](../document.lm2#L2034):**

```lm2
document\binary\cmp\cmp_write_u64(input_ctx input_l)
```

**Реализация C:** [cmp.c:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-918)

Источник: [cmp.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:2026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2026)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:415 (cmp: cmp_write_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:2026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2026)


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

**Форма вызова [`cmp_write_u8`](../document.lm2#L2081):**

```lm2
document\binary\cmp\cmp_write_u8(input_ctx input_c)
```

**Реализация C:** [cmp.c:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-893)

Источник: [cmp.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-412) · [Адаптер LMX: document.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2066)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:412 (cmp: cmp_write_u8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-412) · [Адаптер LMX: document.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2066)


<a id="method-capi_ddda511c45fb181c"></a>
## `cmp_write_u8_as_bool`

Записывает unsigned значение char на серверную часть как boolean значение. Это полезно, если вы используете в своем приложении другой boolean type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `b` | `uint8_t` | Значение для записи в MessagePack: логическое значение. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_u8_as_bool ( cmp_ctx_t * ctx , uint8_t b )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_u8_as_bool`](../document.lm2#L2062):**

```lm2
document\binary\cmp\cmp_write_u8_as_bool(input_ctx input_b)
```

**Реализация C:** [cmp.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1013)

Источник: [cmp.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:2052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2052) · [cmp.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:2052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2052)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:180 (cmp: cmp_write_u8_as_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:2052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2052)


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

**Форма вызова [`cmp_write_ufix`](../document.lm2#L2088):**

```lm2
document\binary\cmp\cmp_write_ufix(input_ctx input_c)
```

**Реализация C:** [cmp.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-889)

Источник: [cmp.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2066)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:411 (cmp: cmp_write_ufix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2066)


<a id="method-capi_5ad8b72c153de5cf"></a>
## `cmp_write_uinteger`

Записывает integer без знака на серверную часть

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | Контекст ввода-вывода MessagePack, связывающий декодер или кодер с чтением, записью и пользовательскими данными. † |
| `u` | `uint64_t` | Значение для записи в MessagePack: целое число. Значение сериализуется через writer контекста. † |

**Тип результата LMX:** `native_bool`.

```c
bool cmp_write_uinteger ( cmp_ctx_t * ctx , uint64_t u )
```

**Нативный результат:** `bool`.

**Форма вызова [`cmp_write_uinteger`](../document.lm2#L2047):**

```lm2
document\binary\cmp\cmp_write_uinteger(input_ctx input_u)
```

**Реализация C:** [cmp.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-927)

Источник: [cmp.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:2038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2038) · [cmp.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:2038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2038)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:154 (cmp: cmp_write_uinteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:2038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2038)
