# text_hash_extra:libunibreak — справка по методам

Закреплённая версия исходников: `8.0`. Лицензия: Zlib AND Unicode-3.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_b48deb2d01ed6ab5"></a>
## `init_graphemebreak`

### Аргументы

Без аргументов.

```c
void init_graphemebreak ( void )
```

Инициализирует внутренние компоненты wordbreak. В настоящее время он ничего не делает, но может это сделать в будущем.

**Нативный результат:** `void`.

**Форма вызова [`init_graphemebreak`](../text.lm2#L11245):**

```lm2
text\unicode\libunibreak\init_graphemebreak()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [graphemebreak.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-77)

Источник: [graphemebreak.c:73](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.c#L73) · [graphemebreak.h:61](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.h#L61)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Графема](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B5%D0%BC%D0%B0) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak](https://github.com/adah1972/libunibreak)


<a id="method-capi_d24606064a58768e"></a>
## `init_linebreak`

### Аргументы

Без аргументов.

```c
void init_linebreak ( void )
```

Ничего не делает. Это сохранено для двоичной совместимости.

**Нативный результат:** `void`.

**Форма вызова [`init_linebreak`](../text.lm2#L11251):**

```lm2
text\unicode\libunibreak\init_linebreak()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [linebreak.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-548)

Источник: [linebreak.c:545](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L545) · [linebreak.h:65](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L65)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: init_linebreak](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L65)


<a id="method-capi_4de5968266451706"></a>
## `init_wordbreak`

### Аргументы

Без аргументов.

```c
void init_wordbreak ( void )
```

Инициализирует внутренние компоненты wordbreak. В настоящее время он ничего не делает, но может это сделать в будущем.

**Нативный результат:** `void`.

**Форма вызова [`init_wordbreak`](../text.lm2#L11257):**

```lm2
text\unicode\libunibreak\init_wordbreak()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [wordbreak.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-63)

Источник: [wordbreak.c:59](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.c#L59) · [wordbreak.h:64](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L64)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: init_wordbreak](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L64)


<a id="method-capi_2478e5bc67112c89"></a>
## `is_line_breakable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `char1` | `utf32_t` | первый символ Юникода |
| `char2` | `utf32_t` | второй символ Юникода |
| `lang` | `const_char_ptr` | язык ввода |

**Тип результата LMX:** `int`.

```c
int is_line_breakable ( utf32_t char1 , utf32_t char2 , const char * lang )
```

Сообщает, может ли произойти разрыв строки между двумя символами Юникода. Это function-оболочка, предоставляющая простой интерфейс. Вообще говоря, вместо этого лучше использовать #set_linebreaks_utf32, поскольку сложные случаи совмещения знаков, пробелов и т. д. не могут быть корректно обработаны.

**Результат:** один из #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK,
#LINEBREAK_NOBREAK или #LINEBREAK_INSIDEACHAR

**Форма вызова [`is_line_breakable`](../text.lm2#L11236):**

```lm2
text\unicode\libunibreak\is_line_breakable(input_char1 input_char2 input_lang)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [linebreak.c:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1656)

Источник: [linebreak.c:1643](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1643) · [linebreak.h:76](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L76)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: is_line_breakable](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L76)


<a id="method-capi_bb669dd7d9c42054"></a>
## `set_graphemebreaks_utf16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@const_utf16_t` | [in] ввод UTF-16 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const_char_ptr` | [in] язык ввода (зарезервирован для использования в будущем) |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #GRAPHEMEBREAK_BREAK или #GRAPHEMEBREAK_NOBREAK. Первый элемент выходного array предназначен для разрыва после первого символа, pointer должен указывать на array, содержащий как минимум столько элементов, сколько символов в string. |

```c
void set_graphemebreaks_utf16 ( const utf16_t * s , size_t len , const char * lang , char * brks )
```

Устанавливает информацию о разрыве графемы для входной string UTF-16 .

**Нативный результат:** `void`.

**Форма вызова [`set_graphemebreaks_utf16`](../text.lm2#L11088):**

```lm2
text\unicode\libunibreak\set_graphemebreaks_utf16(input_s input_len input_lang input_brks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [graphemebreak.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-348)

Источник: [graphemebreak.c:335](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.c#L335) · [graphemebreak.h:64](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.h#L64)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Графема](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B5%D0%BC%D0%B0) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak](https://github.com/adah1972/libunibreak)


<a id="method-capi_984d1a666f433106"></a>
## `set_graphemebreaks_utf32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@const_utf32_t` | [in] ввод UTF-32 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const_char_ptr` | [in] язык ввода (зарезервирован для использования в будущем) |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #GRAPHEMEBREAK_BREAK или #GRAPHEMEBREAK_NOBREAK. Первый элемент выходного array предназначен для разрыва после первого символа, pointer должен указывать на array, содержащий как минимум столько элементов, сколько символов в string. |

```c
void set_graphemebreaks_utf32 ( const utf32_t * s , size_t len , const char * lang , char * brks )
```

Устанавливает информацию о разрыве графемы для входной string UTF-32 .

**Нативный результат:** `void`.

**Форма вызова [`set_graphemebreaks_utf32`](../text.lm2#L11126):**

```lm2
text\unicode\libunibreak\set_graphemebreaks_utf32(input_s input_len input_lang input_brks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [graphemebreak.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-369)

Источник: [graphemebreak.c:356](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.c#L356) · [graphemebreak.h:66](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.h#L66)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Графема](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B5%D0%BC%D0%B0) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak](https://github.com/adah1972/libunibreak)


<a id="method-capi_b891eef88b9d3255"></a>
## `set_graphemebreaks_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@const_utf8_t` | [in] ввод UTF-8 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const_char_ptr` | [in] язык ввода (зарезервирован для использования в будущем) |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #GRAPHEMEBREAK_BREAK или #GRAPHEMEBREAK_NOBREAK. Первый элемент выходного array предназначен для разрыва после первого символа, pointer должен указывать на array, содержащий как минимум столько элементов, сколько символов в string. |

```c
void set_graphemebreaks_utf8 ( const utf8_t * s , size_t len , const char * lang , char * brks )
```

Устанавливает информацию о разрыве графемы для входной string UTF-8 .

**Нативный результат:** `void`.

**Форма вызова [`set_graphemebreaks_utf8`](../text.lm2#L11182):**

```lm2
text\unicode\libunibreak\set_graphemebreaks_utf8(input_s input_len input_lang input_brks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [graphemebreak.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-327)

Источник: [graphemebreak.c:314](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.c#L314) · [graphemebreak.h:62](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.h#L62)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Графема](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B5%D0%BC%D0%B0) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak](https://github.com/adah1972/libunibreak)


<a id="method-capi_f06785d5966c5853"></a>
## `set_linebreaks_utf16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@const_utf16_t` | [in] ввод UTF-16 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const_char_ptr` | [in] язык ввода |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK или #LINEBREAK_INSIDEACHAR |

```c
void set_linebreaks_utf16 ( const utf16_t * s , size_t len , const char * lang , char * brks )
```

Устанавливает информацию о разрыве строки для входной строки UTF-16 .

**Нативный результат:** `void`.

см.: #set_linebreaks для примечания о `lang.`.

**Форма вызова [`set_linebreaks_utf16`](../text.lm2#L11098):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf16(input_s input_len input_lang input_brks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [linebreak.c:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1589)

Источник: [linebreak.c:1578](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1578) · [linebreak.h:68](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L68)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: set_linebreaks_utf16](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L68)


<a id="method-capi_f8eac6bcfe9283d7"></a>
## `set_linebreaks_utf16_per_code_point`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@const_utf16_t` | [in] ввод UTF-16 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const_char_ptr` | [in] язык ввода |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK |

**Тип результата LMX:** `size_t`.

```c
size_t set_linebreaks_utf16_per_code_point ( const utf16_t * s , size_t len , const char * lang , char * brks )
```

Устанавливает информацию о разрыве строки для входной строки UTF-16 .

**Результат:** Количество заполненных записей в brks. Это равно количеству кодовых точек в исходной string.

см.: #set_linebreaks для примечания о `lang.`.

**Форма вызова [`set_linebreaks_utf16_per_code_point`](../text.lm2#L11071):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf16_per_code_point(input_s input_len input_lang input_brks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [linebreak.c:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1612)

Источник: [linebreak.c:1599](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1599) · [linebreak.h:74](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L74)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: set_linebreaks_utf16_per_code_point](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L74)


<a id="method-capi_064a12979df5095d"></a>
## `set_linebreaks_utf32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@const_utf32_t` | [in] ввод UTF-32 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const_char_ptr` | [in] язык ввода |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK или #LINEBREAK_INSIDEACHAR |

```c
void set_linebreaks_utf32 ( const utf32_t * s , size_t len , const char * lang , char * brks )
```

Устанавливает информацию о разрыве строки для входной строки UTF-32 .

**Нативный результат:** `void`.

см.: #set_linebreaks для примечания о `lang.`.

**Форма вызова [`set_linebreaks_utf32`](../text.lm2#L11136):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf32(input_s input_len input_lang input_brks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [linebreak.c:1633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1633)

Источник: [linebreak.c:1622](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1622) · [linebreak.h:70](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L70)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: set_linebreaks_utf32](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L70)


<a id="method-capi_ca52386c878ed1f0"></a>
## `set_linebreaks_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@const_utf8_t` | [in] ввод UTF-8 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const_char_ptr` | [in] язык ввода |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK или #LINEBREAK_INSIDEACHAR |

```c
void set_linebreaks_utf8 ( const utf8_t * s , size_t len , const char * lang , char * brks )
```

Устанавливает информацию о разрыве строки для входной строки UTF-8 .

**Нативный результат:** `void`.

см.: #set_linebreaks для примечания о `lang.`.

**Форма вызова [`set_linebreaks_utf8`](../text.lm2#L11192):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf8(input_s input_len input_lang input_brks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [linebreak.c:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1545)

Источник: [linebreak.c:1534](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1534) · [linebreak.h:66](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L66)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: set_linebreaks_utf8](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L66)


<a id="method-capi_db82fc500e67e2c2"></a>
## `set_linebreaks_utf8_per_code_point`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@const_utf8_t` | [in] ввод UTF-8 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const_char_ptr` | [in] язык ввода |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK |

**Тип результата LMX:** `size_t`.

```c
size_t set_linebreaks_utf8_per_code_point ( const utf8_t * s , size_t len , const char * lang , char * brks )
```

Устанавливает информацию о разрыве строки для входной строки UTF-8 .

**Результат:** Количество заполненных записей в brks. Это равно количеству кодовых точек в исходной string.

см.: #set_linebreaks для примечания о `lang.`.

**Форма вызова [`set_linebreaks_utf8_per_code_point`](../text.lm2#L11165):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf8_per_code_point(input_s input_len input_lang input_brks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [linebreak.c:1568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1568)

Источник: [linebreak.c:1555](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1555) · [linebreak.h:72](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L72)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: set_linebreaks_utf8_per_code_point](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L72)


<a id="method-capi_cb2d23e092c29375"></a>
## `set_wordbreaks_utf16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@const_utf16_t` | [in] ввод UTF-16 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const_char_ptr` | [in] язык ввода (зарезервирован для использования в будущем) |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #WORDBREAK_BREAK, #WORDBREAK_NOBREAK или #WORDBREAK_INSIDEACHAR |

```c
void set_wordbreaks_utf16 ( const utf16_t * s , size_t len , const char * lang , char * brks )
```

Устанавливает информацию о разбиении на слова для входной string UTF-16 .

**Нативный результат:** `void`.

**Форма вызова [`set_wordbreaks_utf16`](../text.lm2#L11108):**

```lm2
text\unicode\libunibreak\set_wordbreaks_utf16(input_s input_len input_lang input_brks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wordbreak.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-497)

Источник: [wordbreak.c:487](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.c#L487) · [wordbreak.h:67](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L67)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: set_wordbreaks_utf16](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L67)


<a id="method-capi_7f28fbd1caf64b93"></a>
## `set_wordbreaks_utf32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@const_utf32_t` | [in] ввод UTF-32 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const_char_ptr` | [in] язык ввода (зарезервирован для использования в будущем) |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #WORDBREAK_BREAK, #WORDBREAK_NOBREAK или #WORDBREAK_INSIDEACHAR |

```c
void set_wordbreaks_utf32 ( const utf32_t * s , size_t len , const char * lang , char * brks )
```

Устанавливает информацию о разбиении на слова для входной string UTF-32 .

**Нативный результат:** `void`.

**Форма вызова [`set_wordbreaks_utf32`](../text.lm2#L11146):**

```lm2
text\unicode\libunibreak\set_wordbreaks_utf32(input_s input_len input_lang input_brks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wordbreak.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-517)

Источник: [wordbreak.c:507](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.c#L507) · [wordbreak.h:69](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L69)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: set_wordbreaks_utf32](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L69)


<a id="method-capi_970608ec0995ecb6"></a>
## `set_wordbreaks_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@const_utf8_t` | [in] ввод UTF-8 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const_char_ptr` | [in] язык ввода (зарезервирован для использования в будущем) |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #WORDBREAK_BREAK, #WORDBREAK_NOBREAK или #WORDBREAK_INSIDEACHAR |

```c
void set_wordbreaks_utf8 ( const utf8_t * s , size_t len , const char * lang , char * brks )
```

Устанавливает информацию о разбиении на слова для входной string UTF-8 .

**Нативный результат:** `void`.

**Форма вызова [`set_wordbreaks_utf8`](../text.lm2#L11202):**

```lm2
text\unicode\libunibreak\set_wordbreaks_utf8(input_s input_len input_lang input_brks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wordbreak.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-477)

Источник: [wordbreak.c:467](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.c#L467) · [wordbreak.h:65](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L65)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: set_wordbreaks_utf8](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L65)


<a id="method-capi_1e391efbb488d9ac"></a>
## `ub_bsearch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `utf32_t` | Кодовая точка Unicode, для которой ищется диапазон свойств. † |
| `ptr` | `const_void_ptr` | Отсортированная таблица записей свойств, начинающихся с включительных начальной и конечной кодовых точек. † |
| `count` | `size_t` | Число записей диапазонов в таблице свойств. † |
| `size` | `size_t` | Шаг в байтах от одной записи свойств к следующей. † |

**Тип результата LMX:** `const_void_ptr`.

```c
inline const void * ub_bsearch ( utf32_t ch , const void * ptr , size_t count , size_t size )
```

**Нативный результат:** `const void *`.

**Форма вызова [`ub_bsearch`](../text.lm2#L11218):**

```lm2
text\unicode\libunibreak\ub_bsearch(input_ch input_ptr input_count input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [unibreakdef.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-65)

Источник: [unibreakdef.h:65](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L65)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: ub_bsearch](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L65)


<a id="method-capi_2853df539df9a409"></a>
## `ub_get_next_char_utf16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `const_void_ptr` | [in] ввод UTF-16 string |
| `len` | `size_t` | [in] длина string в словах |
| `ip` | `@size_t` | [in,out] pointer на index |

**Тип результата LMX:** `utf32_t`.

```c
utf32_t ub_get_next_char_utf16 ( const void * sv , size_t len , size_t * ip )
```

Получает следующий символ Юникода в последовательности UTF-16 . index будет увеличен до следующего полного символа, если только конец string не будет достигнут в середине суррогатной пары UTF-16 .

**Результат:** символ Юникода, начинающийся с index; или
#EOS, если обнаружен конец ввода

**Форма вызова [`ub_get_next_char_utf16`](../text.lm2#L11034):**

```lm2
text\unicode\libunibreak\ub_get_next_char_utf16(input_sv input_len input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unibreakdef.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-119)

Источник: [unibreakdef.c:108](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.c#L108) · [unibreakdef.h:62](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L62)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: ub_get_next_char_utf16](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L62)


<a id="method-capi_72611734c5fad56d"></a>
## `ub_get_next_char_utf32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `const_void_ptr` | [in] ввод UTF-32 string |
| `len` | `size_t` | [in] длина string в dwords |
| `ip` | `@size_t` | [in,out] pointer на index |

**Тип результата LMX:** `utf32_t`.

```c
utf32_t ub_get_next_char_utf32 ( const void * sv , size_t len , size_t * ip )
```

Получает следующий символ Юникода в последовательности UTF-32 . index будет повышен до следующего символа.

**Результат:** символ Юникода, начинающийся с index; или
#EOS, если обнаружен конец ввода

**Форма вызова [`ub_get_next_char_utf32`](../text.lm2#L11043):**

```lm2
text\unicode\libunibreak\ub_get_next_char_utf32(input_sv input_len input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unibreakdef.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-161)

Источник: [unibreakdef.c:151](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.c#L151) · [unibreakdef.h:63](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L63)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: ub_get_next_char_utf32](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L63)


<a id="method-capi_32e149b3ccd1c48f"></a>
## `ub_get_next_char_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `const_void_ptr` | [in] ввод UTF-8 string |
| `len` | `size_t` | [in] длина string в byte |
| `ip` | `@size_t` | [in,out] pointer на index |

**Тип результата LMX:** `utf32_t`.

```c
utf32_t ub_get_next_char_utf8 ( const void * sv , size_t len , size_t * ip )
```

Прототип function

Получает следующий символ Юникода в последовательности UTF-8 .  index будет увеличен до следующего полного символа, если только конец string не будет достигнут в середине последовательности UTF-8 .

**Результат:** символ Юникода, начинающийся с index; или
#EOS, если обнаружен конец ввода

**Форма вызова [`ub_get_next_char_utf8`](../text.lm2#L11052):**

```lm2
text\unicode\libunibreak\ub_get_next_char_utf8(input_sv input_len input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unibreakdef.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-50)

Источник: [unibreakdef.c:39](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.c#L39) · [unibreakdef.h:60](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L60) · [unibreakdef.h:61](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L61)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: ub_get_next_char_utf8](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L61)
