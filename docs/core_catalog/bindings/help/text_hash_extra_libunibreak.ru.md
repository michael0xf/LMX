# text_hash_extra:libunibreak — справка по методам

Закреплённая версия исходников: `8.0`. Лицензия: Zlib AND Unicode-3.0.

<a id="example"></a>
## Пример на LMX · `is_line_breakable`

Разрешён ли перенос строки между буквами a и b? Передадим их коды Unicode 97 и 98. Пустой указатель языка задаёт общие правила.

```lm2
BetweenLetters:
    const: @char: language
    return: int
    run:
        text\unicode\libunibreak\utf32_t: left := 97
        text\unicode\libunibreak\utf32_t: right := 98
        return: text\unicode\libunibreak\is_line_breakable(left right language)
```

Код 2 запрещает перенос. При обычной вёрстке эти буквы останутся на одной строке.

[`is_line_breakable`](#method-capi_2478e5bc67112c89)

## Практические примеры

- [Найти границы видимых символов](#scenario-more_data_unibreak_graphemes)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_b48deb2d01ed6ab5"></a>
## `init_graphemebreak`

Инициализирует внутренние компоненты wordbreak. В настоящее время он ничего не делает, но может это сделать в будущем.

### Аргументы

Без аргументов.

```c
void init_graphemebreak ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`init_graphemebreak`](../text.lm2#L11249):**

```lm2
text\unicode\libunibreak\init_graphemebreak()
```

**Реализация C:** [graphemebreak.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-77)

Источник: [graphemebreak.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-73) · [graphemebreak.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.h&lang=ru#line-61) · [Адаптер LMX: text.lm2:11244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11244)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Графема](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B5%D0%BC%D0%B0) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak](https://github.com/adah1972/libunibreak)


<a id="method-capi_d24606064a58768e"></a>
## `init_linebreak`

Ничего не делает. Это сохранено для двоичной совместимости.

### Аргументы

Без аргументов.

```c
void init_linebreak ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`init_linebreak`](../text.lm2#L11255):**

```lm2
text\unicode\libunibreak\init_linebreak()
```

**Реализация C:** [linebreak.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-548)

Источник: [linebreak.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-545) · [linebreak.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-65) · [Адаптер LMX: text.lm2:11244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11244)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: linebreak.h:65 (libunibreak: init_linebreak)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-65) · [Адаптер LMX: text.lm2:11244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11244)


<a id="method-capi_4de5968266451706"></a>
## `init_wordbreak`

Инициализирует внутренние компоненты wordbreak. В настоящее время он ничего не делает, но может это сделать в будущем.

### Аргументы

Без аргументов.

```c
void init_wordbreak ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`init_wordbreak`](../text.lm2#L11261):**

```lm2
text\unicode\libunibreak\init_wordbreak()
```

**Реализация C:** [wordbreak.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-63)

Источник: [wordbreak.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-59) · [wordbreak.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=ru#line-64) · [Адаптер LMX: text.lm2:11244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11244)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: wordbreak.h:64 (libunibreak: init_wordbreak)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=ru#line-64) · [Адаптер LMX: text.lm2:11244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11244)


<a id="method-capi_2478e5bc67112c89"></a>
## `is_line_breakable`

Сообщает, может ли произойти разрыв строки между двумя символами Юникода. Это function-оболочка, предоставляющая простой интерфейс. Вообще говоря, вместо этого лучше использовать #set_linebreaks_utf32, поскольку сложные случаи совмещения знаков, пробелов и т. д. не могут быть корректно обработаны.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `char1` | `utf32_t` | первый символ Юникода |
| `char2` | `utf32_t` | второй символ Юникода |
| `lang` | `const: @char` | язык ввода |

**Тип результата LMX:** `int`.

```c
int is_line_breakable ( utf32_t char1 , utf32_t char2 , const char * lang )
```

**Результат:** один из #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK,
#LINEBREAK_NOBREAK или #LINEBREAK_INSIDEACHAR

**Форма вызова [`is_line_breakable`](../text.lm2#L11240):**

```lm2
text\unicode\libunibreak\is_line_breakable(input_char1 input_char2 input_lang)
```

**Реализация C:** [linebreak.c:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1656)

Источник: [linebreak.c:1643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1643) · [linebreak.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-76) · [Адаптер LMX: text.lm2:11228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11228)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: linebreak.h:76 (libunibreak: is_line_breakable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-76) · [Адаптер LMX: text.lm2:11228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11228)


<a id="method-capi_bb669dd7d9c42054"></a>
## `set_graphemebreaks_utf16`

Устанавливает информацию о разрыве графемы для входной string UTF-16 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @utf16_t` | [in] ввод UTF-16 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const: @char` | [in] язык ввода (зарезервирован для использования в будущем) |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #GRAPHEMEBREAK_BREAK или #GRAPHEMEBREAK_NOBREAK. Первый элемент выходного array предназначен для разрыва после первого символа, pointer должен указывать на array, содержащий как минимум столько элементов, сколько символов в string. |

```c
void set_graphemebreaks_utf16 ( const utf16_t * s , size_t len , const char * lang , char * brks )
```

**Нативный результат:** `void`.

**Форма вызова [`set_graphemebreaks_utf16`](../text.lm2#L11094):**

```lm2
text\unicode\libunibreak\set_graphemebreaks_utf16(input_s input_len input_lang input_brks)
```

**Реализация C:** [graphemebreak.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-348)

Источник: [graphemebreak.c:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-335) · [graphemebreak.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.h&lang=ru#line-64) · [Адаптер LMX: text.lm2:11081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11081)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Графема](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B5%D0%BC%D0%B0) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak](https://github.com/adah1972/libunibreak)


<a id="method-capi_984d1a666f433106"></a>
## `set_graphemebreaks_utf32`

Устанавливает информацию о разрыве графемы для входной string UTF-32 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @utf32_t` | [in] ввод UTF-32 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const: @char` | [in] язык ввода (зарезервирован для использования в будущем) |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #GRAPHEMEBREAK_BREAK или #GRAPHEMEBREAK_NOBREAK. Первый элемент выходного array предназначен для разрыва после первого символа, pointer должен указывать на array, содержащий как минимум столько элементов, сколько символов в string. |

```c
void set_graphemebreaks_utf32 ( const utf32_t * s , size_t len , const char * lang , char * brks )
```

**Нативный результат:** `void`.

**Форма вызова [`set_graphemebreaks_utf32`](../text.lm2#L11132):**

```lm2
text\unicode\libunibreak\set_graphemebreaks_utf32(input_s input_len input_lang input_brks)
```

**Реализация C:** [graphemebreak.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-369)

Источник: [graphemebreak.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-356) · [graphemebreak.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.h&lang=ru#line-66) · [Адаптер LMX: text.lm2:11119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11119)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Графема](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B5%D0%BC%D0%B0) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak](https://github.com/adah1972/libunibreak)


<a id="method-capi_b891eef88b9d3255"></a>
## `set_graphemebreaks_utf8`

Устанавливает информацию о разрыве графемы для входной string UTF-8 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @utf8_t` | [in] ввод UTF-8 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const: @char` | [in] язык ввода (зарезервирован для использования в будущем) |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #GRAPHEMEBREAK_BREAK или #GRAPHEMEBREAK_NOBREAK. Первый элемент выходного array предназначен для разрыва после первого символа, pointer должен указывать на array, содержащий как минимум столько элементов, сколько символов в string. |

```c
void set_graphemebreaks_utf8 ( const utf8_t * s , size_t len , const char * lang , char * brks )
```

**Нативный результат:** `void`.

**Форма вызова [`set_graphemebreaks_utf8`](../text.lm2#L11188):**

```lm2
text\unicode\libunibreak\set_graphemebreaks_utf8(input_s input_len input_lang input_brks)
```

**Реализация C:** [graphemebreak.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-327)

Источник: [graphemebreak.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-314) · [graphemebreak.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.h&lang=ru#line-62) · [Адаптер LMX: text.lm2:11175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11175)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Графема](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B5%D0%BC%D0%B0) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak](https://github.com/adah1972/libunibreak)

<a id="scenario-more_data_unibreak_graphemes"></a>
**Найти границы видимых символов**

Буква a с отдельным комбинируемым ударением занимает три байта UTF-8, но образует один видимый символ — графемный кластер. Добавим букву b и найдём границы таких кластеров.

```lm3
include: "../bindings/text.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/text_hash_extra_libunibreak.lm2"

UnibreakGraphemes:
    return: int
    run:
        [4]uint8_t: characters := ['a', 0xcc, 0x81, 'b']
        [4]char: marks
        text\unicode\init_graphemebreak()
        text\unicode\set_graphemebreaks_utf8(@characters[0], 4, 0, @marks[0])
        Standard\assert(marks[0] = UnibreakNative\GRAPHEMEBREAK_NOBREAK() && marks[1] = UnibreakNative\GRAPHEMEBREAK_INSIDEACHAR())
        Standard\assert(marks[2] = UnibreakNative\GRAPHEMEBREAK_BREAK() && marks[3] = UnibreakNative\GRAPHEMEBREAK_BREAK())
        Standard\puts("4 UTF-8 bytes: 2 grapheme clusters")
        return: 0
```

Граница появляется после ударения и после b; внутри двухбайтового ударения отмечается продолжение символа. Получаем два кластера, не разрывая букву и её ударение.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_unibreak_graphemes.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_unibreak_graphemes.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_f06785d5966c5853"></a>
## `set_linebreaks_utf16`

Устанавливает информацию о разрыве строки для входной строки UTF-16 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @utf16_t` | [in] ввод UTF-16 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const: @char` | [in] язык ввода |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK или #LINEBREAK_INSIDEACHAR |

```c
void set_linebreaks_utf16 ( const utf16_t * s , size_t len , const char * lang , char * brks )
```

**Нативный результат:** `void`.

**Форма вызова [`set_linebreaks_utf16`](../text.lm2#L11104):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf16(input_s input_len input_lang input_brks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: #set_linebreaks для примечания о `lang.`.

</details>

**Реализация C:** [linebreak.c:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1589)

Источник: [linebreak.c:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1578) · [linebreak.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-68) · [Адаптер LMX: text.lm2:11081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11081)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: linebreak.h:68 (libunibreak: set_linebreaks_utf16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-68) · [Адаптер LMX: text.lm2:11081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11081)


<a id="method-capi_f8eac6bcfe9283d7"></a>
## `set_linebreaks_utf16_per_code_point`

Устанавливает информацию о разрыве строки для входной строки UTF-16 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @utf16_t` | [in] ввод UTF-16 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const: @char` | [in] язык ввода |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK |

**Тип результата LMX:** `size_t`.

```c
size_t set_linebreaks_utf16_per_code_point ( const utf16_t * s , size_t len , const char * lang , char * brks )
```

**Результат:** Количество заполненных записей в brks. Это равно количеству кодовых точек в исходной string.

**Форма вызова [`set_linebreaks_utf16_per_code_point`](../text.lm2#L11077):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf16_per_code_point(input_s input_len input_lang input_brks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: #set_linebreaks для примечания о `lang.`.

</details>

**Реализация C:** [linebreak.c:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1612)

Источник: [linebreak.c:1599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1599) · [linebreak.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-74) · [Адаптер LMX: text.lm2:11063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11063)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: linebreak.h:74 (libunibreak: set_linebreaks_utf16_per_code_point)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-74) · [Адаптер LMX: text.lm2:11063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11063)


<a id="method-capi_064a12979df5095d"></a>
## `set_linebreaks_utf32`

Устанавливает информацию о разрыве строки для входной строки UTF-32 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @utf32_t` | [in] ввод UTF-32 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const: @char` | [in] язык ввода |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK или #LINEBREAK_INSIDEACHAR |

```c
void set_linebreaks_utf32 ( const utf32_t * s , size_t len , const char * lang , char * brks )
```

**Нативный результат:** `void`.

**Форма вызова [`set_linebreaks_utf32`](../text.lm2#L11142):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf32(input_s input_len input_lang input_brks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: #set_linebreaks для примечания о `lang.`.

</details>

**Реализация C:** [linebreak.c:1633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1633)

Источник: [linebreak.c:1622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1622) · [linebreak.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-70) · [Адаптер LMX: text.lm2:11119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11119)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: linebreak.h:70 (libunibreak: set_linebreaks_utf32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-70) · [Адаптер LMX: text.lm2:11119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11119)


<a id="method-capi_ca52386c878ed1f0"></a>
## `set_linebreaks_utf8`

Устанавливает информацию о разрыве строки для входной строки UTF-8 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @utf8_t` | [in] ввод UTF-8 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const: @char` | [in] язык ввода |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK или #LINEBREAK_INSIDEACHAR |

```c
void set_linebreaks_utf8 ( const utf8_t * s , size_t len , const char * lang , char * brks )
```

**Нативный результат:** `void`.

**Форма вызова [`set_linebreaks_utf8`](../text.lm2#L11198):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf8(input_s input_len input_lang input_brks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: #set_linebreaks для примечания о `lang.`.

</details>

**Реализация C:** [linebreak.c:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1545)

Источник: [linebreak.c:1534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1534) · [linebreak.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-66) · [Адаптер LMX: text.lm2:11175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11175)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: linebreak.h:66 (libunibreak: set_linebreaks_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-66) · [Адаптер LMX: text.lm2:11175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11175)


<a id="method-capi_db82fc500e67e2c2"></a>
## `set_linebreaks_utf8_per_code_point`

Устанавливает информацию о разрыве строки для входной строки UTF-8 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @utf8_t` | [in] ввод UTF-8 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const: @char` | [in] язык ввода |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK |

**Тип результата LMX:** `size_t`.

```c
size_t set_linebreaks_utf8_per_code_point ( const utf8_t * s , size_t len , const char * lang , char * brks )
```

**Результат:** Количество заполненных записей в brks. Это равно количеству кодовых точек в исходной string.

**Форма вызова [`set_linebreaks_utf8_per_code_point`](../text.lm2#L11171):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf8_per_code_point(input_s input_len input_lang input_brks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: #set_linebreaks для примечания о `lang.`.

</details>

**Реализация C:** [linebreak.c:1568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1568)

Источник: [linebreak.c:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1555) · [linebreak.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-72) · [Адаптер LMX: text.lm2:11157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11157)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: linebreak.h:72 (libunibreak: set_linebreaks_utf8_per_code_point)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-72) · [Адаптер LMX: text.lm2:11157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11157)


<a id="method-capi_cb2d23e092c29375"></a>
## `set_wordbreaks_utf16`

Устанавливает информацию о разбиении на слова для входной string UTF-16 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @utf16_t` | [in] ввод UTF-16 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const: @char` | [in] язык ввода (зарезервирован для использования в будущем) |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #WORDBREAK_BREAK, #WORDBREAK_NOBREAK или #WORDBREAK_INSIDEACHAR |

```c
void set_wordbreaks_utf16 ( const utf16_t * s , size_t len , const char * lang , char * brks )
```

**Нативный результат:** `void`.

**Форма вызова [`set_wordbreaks_utf16`](../text.lm2#L11114):**

```lm2
text\unicode\libunibreak\set_wordbreaks_utf16(input_s input_len input_lang input_brks)
```

**Реализация C:** [wordbreak.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-497)

Источник: [wordbreak.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-487) · [wordbreak.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=ru#line-67) · [Адаптер LMX: text.lm2:11081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11081)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: wordbreak.h:67 (libunibreak: set_wordbreaks_utf16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=ru#line-67) · [Адаптер LMX: text.lm2:11081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11081)


<a id="method-capi_7f28fbd1caf64b93"></a>
## `set_wordbreaks_utf32`

Устанавливает информацию о разбиении на слова для входной string UTF-32 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @utf32_t` | [in] ввод UTF-32 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const: @char` | [in] язык ввода (зарезервирован для использования в будущем) |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #WORDBREAK_BREAK, #WORDBREAK_NOBREAK или #WORDBREAK_INSIDEACHAR |

```c
void set_wordbreaks_utf32 ( const utf32_t * s , size_t len , const char * lang , char * brks )
```

**Нативный результат:** `void`.

**Форма вызова [`set_wordbreaks_utf32`](../text.lm2#L11152):**

```lm2
text\unicode\libunibreak\set_wordbreaks_utf32(input_s input_len input_lang input_brks)
```

**Реализация C:** [wordbreak.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-517)

Источник: [wordbreak.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-507) · [wordbreak.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=ru#line-69) · [Адаптер LMX: text.lm2:11119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11119)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: wordbreak.h:69 (libunibreak: set_wordbreaks_utf32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=ru#line-69) · [Адаптер LMX: text.lm2:11119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11119)


<a id="method-capi_970608ec0995ecb6"></a>
## `set_wordbreaks_utf8`

Устанавливает информацию о разбиении на слова для входной string UTF-8 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @utf8_t` | [in] ввод UTF-8 string |
| `len` | `size_t` | [in] длина входа |
| `lang` | `const: @char` | [in] язык ввода (зарезервирован для использования в будущем) |
| `brks` | `@char` | [out] pointer на выходные данные прерывания, содержащие #WORDBREAK_BREAK, #WORDBREAK_NOBREAK или #WORDBREAK_INSIDEACHAR |

```c
void set_wordbreaks_utf8 ( const utf8_t * s , size_t len , const char * lang , char * brks )
```

**Нативный результат:** `void`.

**Форма вызова [`set_wordbreaks_utf8`](../text.lm2#L11208):**

```lm2
text\unicode\libunibreak\set_wordbreaks_utf8(input_s input_len input_lang input_brks)
```

**Реализация C:** [wordbreak.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-477)

Источник: [wordbreak.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-467) · [wordbreak.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=ru#line-65) · [Адаптер LMX: text.lm2:11175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11175)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: wordbreak.h:65 (libunibreak: set_wordbreaks_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=ru#line-65) · [Адаптер LMX: text.lm2:11175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11175)


<a id="method-capi_1e391efbb488d9ac"></a>
## `ub_bsearch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `utf32_t` | Кодовая точка Unicode, для которой ищется диапазон свойств. † |
| `ptr` | `const: @` | Отсортированная таблица записей свойств, начинающихся с включительных начальной и конечной кодовых точек. † |
| `count` | `size_t` | Число записей диапазонов в таблице свойств. † |
| `size` | `size_t` | Шаг в байтах от одной записи свойств к следующей. † |

**Тип результата LMX:** `const: @`.

```c
inline const void * ub_bsearch ( utf32_t ch , const void * ptr , size_t count , size_t size )
```

**Нативный результат:** `const void *`.

**Форма вызова [`ub_bsearch`](../text.lm2#L11223):**

```lm2
text\unicode\libunibreak\ub_bsearch(input_ch input_ptr input_count input_size)
```

**Реализация в заголовке:** [unibreakdef.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-65) · [Адаптер LMX: text.lm2:11213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11213)

Источник: [unibreakdef.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-65) · [Адаптер LMX: text.lm2:11213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11213)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: unibreakdef.h:65 (libunibreak: ub_bsearch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-65) · [Адаптер LMX: text.lm2:11213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11213)


<a id="method-capi_2853df539df9a409"></a>
## `ub_get_next_char_utf16`

Получает следующий символ Юникода в последовательности UTF-16 . index будет увеличен до следующего полного символа, если только конец string не будет достигнут в середине суррогатной пары UTF-16 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `const: @` | [in] ввод UTF-16 string |
| `len` | `size_t` | [in] длина string в словах |
| `ip` | `@size_t` | [in,out] pointer на index |

**Тип результата LMX:** `utf32_t`.

```c
utf32_t ub_get_next_char_utf16 ( const void * sv , size_t len , size_t * ip )
```

**Результат:** символ Юникода, начинающийся с index; или
#EOS, если обнаружен конец ввода

**Форма вызова [`ub_get_next_char_utf16`](../text.lm2#L11040):**

```lm2
text\unicode\libunibreak\ub_get_next_char_utf16(input_sv input_len input_ip)
```

**Реализация C:** [unibreakdef.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-119)

Источник: [unibreakdef.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-108) · [unibreakdef.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-62) · [Адаптер LMX: text.lm2:11028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11028)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: unibreakdef.h:62 (libunibreak: ub_get_next_char_utf16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-62) · [Адаптер LMX: text.lm2:11028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11028)


<a id="method-capi_72611734c5fad56d"></a>
## `ub_get_next_char_utf32`

Получает следующий символ Юникода в последовательности UTF-32 . index будет повышен до следующего символа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `const: @` | [in] ввод UTF-32 string |
| `len` | `size_t` | [in] длина string в dwords |
| `ip` | `@size_t` | [in,out] pointer на index |

**Тип результата LMX:** `utf32_t`.

```c
utf32_t ub_get_next_char_utf32 ( const void * sv , size_t len , size_t * ip )
```

**Результат:** символ Юникода, начинающийся с index; или
#EOS, если обнаружен конец ввода

**Форма вызова [`ub_get_next_char_utf32`](../text.lm2#L11049):**

```lm2
text\unicode\libunibreak\ub_get_next_char_utf32(input_sv input_len input_ip)
```

**Реализация C:** [unibreakdef.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-161)

Источник: [unibreakdef.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-151) · [unibreakdef.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-63) · [Адаптер LMX: text.lm2:11028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11028)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: unibreakdef.h:63 (libunibreak: ub_get_next_char_utf32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-63) · [Адаптер LMX: text.lm2:11028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11028)


<a id="method-capi_32e149b3ccd1c48f"></a>
## `ub_get_next_char_utf8`

Прототип function

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `const: @` | [in] ввод UTF-8 string |
| `len` | `size_t` | [in] длина string в byte |
| `ip` | `@size_t` | [in,out] pointer на index |

**Тип результата LMX:** `utf32_t`.

```c
utf32_t ub_get_next_char_utf8 ( const void * sv , size_t len , size_t * ip )
```

**Результат:** символ Юникода, начинающийся с index; или
#EOS, если обнаружен конец ввода

**Форма вызова [`ub_get_next_char_utf8`](../text.lm2#L11058):**

```lm2
text\unicode\libunibreak\ub_get_next_char_utf8(input_sv input_len input_ip)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Получает следующий символ Юникода в последовательности UTF-8 .  index будет увеличен до следующего полного символа, если только конец string не будет достигнут в середине последовательности UTF-8 .

</details>

**Реализация C:** [unibreakdef.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-50)

Источник: [unibreakdef.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-39) · [unibreakdef.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-60) · [Адаптер LMX: text.lm2:11028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11028) · [unibreakdef.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-61) · [Адаптер LMX: text.lm2:11028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11028)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: unibreakdef.h:61 (libunibreak: ub_get_next_char_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-61) · [Адаптер LMX: text.lm2:11028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11028)
