# netsurf_extra:libcss — справка по методам

Закреплённая версия исходников: `0.9.2`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `css_int_to_fixed`

Для расчёта размеров в CSS запишем число 2 в формате с десятью двоичными разрядами после запятой.

```lm2
FixedCssValue:
    return: document\css\libcss\css_fixed
    run:
        const: int: whole := 2
        return: document\css\libcss\css_int_to_fixed(whole)
```

Единица в таком представлении занимает 1024 шага. Двойка кодируется целым 2048.

[`css_int_to_fixed`](#method-capi_d727ee68b3b0352c)

## Практические примеры

- [Загрузить таблицу стилей и включить её в каскад](#scenario-more_data_css_stylesheet)

## Примеры вызовов

[`css_computed_visibility`](#worked-capi_98aec801991de0e3) · [`css_computed_width_px`](#worked-capi_e0caeb8b00940f70) · [`css_font_face_count_srcs`](#worked-capi_fd7a9b136d1567cb) · [`css_round_fixed`](#worked-capi_a6202453d30e45bb)

[`css_select_ctx_create`](#worked-capi_515eca50da17d0ac) · [`css_select_font_faces_results_destroy`](#worked-capi_a40eaf1db7860b35) · [`css_stylesheet_size`](#worked-capi_722bc72dad943bde)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_315cb96c839b6e83"></a>
## `css_add_fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `const: css_fixed` | Левый операнд с фиксированной точкой для сложения. † |
| `y` | `const: css_fixed` | Правый операнд с фиксированной точкой для сложения. † |

**Тип результата LMX:** `css_fixed`.

```c
static inline css_fixed css_add_fixed ( const css_fixed x , const css_fixed y )
```

**Нативный результат:** `css_fixed`.

**Форма вызова [`css_add_fixed`](../document.lm2#L24455):**

```lm2
document\css\libcss\css_add_fixed(input_x input_y)
```

**Реализация в заголовке:** [fpmath.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:24448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24448)

Источник: [fpmath.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:24448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24448)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_c9b9ba8bac8023fa"></a>
## `css_computed_align_content`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_align_content ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_align_content`](../document.lm2#L25831):**

```lm2
document\css\libcss\css_computed_align_content(input_style)
```

**Реализация C:** [computed.c:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1200)

Источник: [computed.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:496 (libcss: css_computed_align_content)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_a8fde3542ff7b2c5"></a>
## `css_computed_align_items`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_align_items ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_align_items`](../document.lm2#L25836):**

```lm2
document\css\libcss\css_computed_align_items(input_style)
```

**Реализация C:** [computed.c:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1205)

Источник: [computed.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:499 (libcss: css_computed_align_items)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_c6be7d348fd6cbec"></a>
## `css_computed_align_self`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_align_self ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_align_self`](../document.lm2#L25841):**

```lm2
document\css\libcss\css_computed_align_self(input_style)
```

**Реализация C:** [computed.c:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1210)

Источник: [computed.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-502) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:502 (libcss: css_computed_align_self)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-502) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_ff8701bf1d5f9499"></a>
## `css_computed_background_attachment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_background_attachment ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_background_attachment`](../document.lm2#L25846):**

```lm2
document\css\libcss\css_computed_background_attachment(input_style)
```

**Реализация C:** [computed.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-724)

Источник: [computed.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:262 (libcss: css_computed_background_attachment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_5f8197c9547d4fe0"></a>
## `css_computed_background_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `color` | `@css_color` | Принимает вычисленное значение цвета CSS-свойства «background-color». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_background_color ( const css_computed_style * style , css_color * color )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_background_color`](../document.lm2#L24877):**

```lm2
document\css\libcss\css_computed_background_color(input_style input_color)
```

**Реализация C:** [computed.c:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-688)

Источник: [computed.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-238) · [Адаптер LMX: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:238 (libcss: css_computed_background_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-238) · [Адаптер LMX: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)


<a id="method-capi_1d46a1f8f2615577"></a>
## `css_computed_background_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `url` | `@@lwc_string` | Принимает URL изображения, сохранённый в вычисленном свойстве CSS. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_background_image ( const css_computed_style * style , lwc_string * * url )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_background_image`](../document.lm2#L25388):**

```lm2
document\css\libcss\css_computed_background_image(input_style input_url)
```

**Реализация C:** [computed.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-448)

Источник: [computed.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:25381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25381)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:179 (libcss: css_computed_background_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:25381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25381)


<a id="method-capi_0c042d9d479727f9"></a>
## `css_computed_background_position`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `hlength` | `@css_fixed` | Принимает числовую величину горизонтальной составляющей вычисленного CSS-свойства «background-position»; единица измерения выдаётся отдельно. † |
| `hunit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «background-position». † |
| `vlength` | `@css_fixed` | Принимает числовую величину вертикальной составляющей вычисленного CSS-свойства «background-position»; единица измерения выдаётся отдельно. † |
| `vunit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «background-position». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_background_position ( const css_computed_style * style , css_fixed * hlength , css_unit * hunit , css_fixed * vlength , css_unit * vunit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_background_position`](../document.lm2#L25276):**

```lm2
document\css\libcss\css_computed_background_position(input_style input_hlength input_hunit input_vlength input_vunit)
```

**Реализация C:** [computed.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-965)

Источник: [computed.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-380) · [Адаптер LMX: document.lm2:25261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25261)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:380 (libcss: css_computed_background_position)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-380) · [Адаптер LMX: document.lm2:25261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25261)


<a id="method-capi_6f14260b77dd80e3"></a>
## `css_computed_background_repeat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_background_repeat ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_background_repeat`](../document.lm2#L25851):**

```lm2
document\css\libcss\css_computed_background_repeat(input_style)
```

**Реализация C:** [computed.c:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-882)

Источник: [computed.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-327) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:327 (libcss: css_computed_background_repeat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-327) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_b268fa4c85a36298"></a>
## `css_computed_border_bottom_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `color` | `@css_color` | Принимает вычисленное значение цвета CSS-свойства «border-bottom-color». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_border_bottom_color ( const css_computed_style * style , css_color * color )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_border_bottom_color`](../document.lm2#L24883):**

```lm2
document\css\libcss\css_computed_border_bottom_color(input_style input_color)
```

**Реализация C:** [computed.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-659)

Источник: [computed.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:219 (libcss: css_computed_border_bottom_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)


<a id="method-capi_ff7c95481ed2e994"></a>
## `css_computed_border_bottom_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_border_bottom_style ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_border_bottom_style`](../document.lm2#L25856):**

```lm2
document\css\libcss\css_computed_border_bottom_style(input_style)
```

**Реализация C:** [computed.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1123)

Источник: [computed.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-449) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:449 (libcss: css_computed_border_bottom_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-449) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_3d86e28379dbba51"></a>
## `css_computed_border_bottom_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «border-bottom-width»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «border-bottom-width». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_border_bottom_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_border_bottom_width`](../document.lm2#L24997):**

```lm2
document\css\libcss\css_computed_border_bottom_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-436)

Источник: [computed.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:171 (libcss: css_computed_border_bottom_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_f1ab169b2c491612"></a>
## `css_computed_border_collapse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_border_collapse ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_border_collapse`](../document.lm2#L25861):**

```lm2
document\css\libcss\css_computed_border_collapse(input_style)
```

**Реализация C:** [computed.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-729)

Источник: [computed.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:265 (libcss: css_computed_border_collapse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_bd9814eeea6c655a"></a>
## `css_computed_border_left_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `color` | `@css_color` | Принимает вычисленное значение цвета CSS-свойства «border-left-color». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_border_left_color ( const css_computed_style * style , css_color * color )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_border_left_color`](../document.lm2#L24889):**

```lm2
document\css\libcss\css_computed_border_left_color(input_style input_color)
```

**Реализация C:** [computed.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-665)

Источник: [computed.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:223 (libcss: css_computed_border_left_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)


<a id="method-capi_7c4b48a30bf906b8"></a>
## `css_computed_border_left_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_border_left_style ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_border_left_style`](../document.lm2#L25866):**

```lm2
document\css\libcss\css_computed_border_left_style(input_style)
```

**Реализация C:** [computed.c:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1128)

Источник: [computed.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:452 (libcss: css_computed_border_left_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_7686248e1008f84b"></a>
## `css_computed_border_left_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «border-left-width»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «border-left-width». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_border_left_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_border_left_width`](../document.lm2#L25005):**

```lm2
document\css\libcss\css_computed_border_left_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-442)

Источник: [computed.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:175 (libcss: css_computed_border_left_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_3de720b500d46295"></a>
## `css_computed_border_right_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `color` | `@css_color` | Принимает вычисленное значение цвета CSS-свойства «border-right-color». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_border_right_color ( const css_computed_style * style , css_color * color )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_border_right_color`](../document.lm2#L24895):**

```lm2
document\css\libcss\css_computed_border_right_color(input_style input_color)
```

**Реализация C:** [computed.c:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-653)

Источник: [computed.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:215 (libcss: css_computed_border_right_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)


<a id="method-capi_e5a624529e0d35da"></a>
## `css_computed_border_right_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_border_right_style ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_border_right_style`](../document.lm2#L25871):**

```lm2
document\css\libcss\css_computed_border_right_style(input_style)
```

**Реализация C:** [computed.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1118)

Источник: [computed.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-446) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:446 (libcss: css_computed_border_right_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-446) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_87179eb7351cd6b1"></a>
## `css_computed_border_right_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «border-right-width»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «border-right-width». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_border_right_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_border_right_width`](../document.lm2#L25013):**

```lm2
document\css\libcss\css_computed_border_right_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-430)

Источник: [computed.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:167 (libcss: css_computed_border_right_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_8614575738748f5b"></a>
## `css_computed_border_spacing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `hlength` | `@css_fixed` | Принимает числовую величину горизонтальной составляющей вычисленного CSS-свойства «border-spacing»; единица измерения выдаётся отдельно. † |
| `hunit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «border-spacing». † |
| `vlength` | `@css_fixed` | Принимает числовую величину вертикальной составляющей вычисленного CSS-свойства «border-spacing»; единица измерения выдаётся отдельно. † |
| `vunit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «border-spacing». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_border_spacing ( const css_computed_style * style , css_fixed * hlength , css_unit * hunit , css_fixed * vlength , css_unit * vunit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_border_spacing`](../document.lm2#L25287):**

```lm2
document\css\libcss\css_computed_border_spacing(input_style input_hlength input_hunit input_vlength input_vunit)
```

**Реализация C:** [computed.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-364)

Источник: [computed.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-126) · [Адаптер LMX: document.lm2:25261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25261)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:126 (libcss: css_computed_border_spacing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-126) · [Адаптер LMX: document.lm2:25261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25261)


<a id="method-capi_907c27bafcd5e22a"></a>
## `css_computed_border_top_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `color` | `@css_color` | Принимает вычисленное значение цвета CSS-свойства «border-top-color». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_border_top_color ( const css_computed_style * style , css_color * color )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_border_top_color`](../document.lm2#L24901):**

```lm2
document\css\libcss\css_computed_border_top_color(input_style input_color)
```

**Реализация C:** [computed.c:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-647)

Источник: [computed.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:211 (libcss: css_computed_border_top_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)


<a id="method-capi_fb978c63ada390a3"></a>
## `css_computed_border_top_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_border_top_style ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_border_top_style`](../document.lm2#L25876):**

```lm2
document\css\libcss\css_computed_border_top_style(input_style)
```

**Реализация C:** [computed.c:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1113)

Источник: [computed.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:443 (libcss: css_computed_border_top_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_d9c0a2fd9a8f56e2"></a>
## `css_computed_border_top_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «border-top-width»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «border-top-width». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_border_top_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_border_top_width`](../document.lm2#L25021):**

```lm2
document\css\libcss\css_computed_border_top_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-424)

Источник: [computed.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:163 (libcss: css_computed_border_top_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_4b8122c60dbd7531"></a>
## `css_computed_bottom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «bottom»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «bottom». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_bottom`](../document.lm2#L25028):**

```lm2
document\css\libcss\css_computed_bottom(input_style input_length input_unit)
```

**Реализация C:** [computed.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-560)

Источник: [computed.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:203 (libcss: css_computed_bottom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_3ba6ba5a12f344b9"></a>
## `css_computed_box_sizing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_box_sizing ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_box_sizing`](../document.lm2#L25881):**

```lm2
document\css\libcss\css_computed_box_sizing(input_style)
```

**Реализация C:** [computed.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-671)

Источник: [computed.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:227 (libcss: css_computed_box_sizing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_939a37f458ac393b"></a>
## `css_computed_break_after`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_break_after ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_break_after`](../document.lm2#L25886):**

```lm2
document\css\libcss\css_computed_break_after(input_style)
```

**Реализация C:** [computed.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-972)

Источник: [computed.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-385) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:385 (libcss: css_computed_break_after)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-385) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_e3a8cdddc8394cea"></a>
## `css_computed_break_before`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_break_before ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_break_before`](../document.lm2#L25891):**

```lm2
document\css\libcss\css_computed_break_before(input_style)
```

**Реализация C:** [computed.c:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-977)

Источник: [computed.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-388) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:388 (libcss: css_computed_break_before)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-388) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_b7198fe807ac25b6"></a>
## `css_computed_break_inside`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_break_inside ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_break_inside`](../document.lm2#L25896):**

```lm2
document\css\libcss\css_computed_break_inside(input_style)
```

**Реализация C:** [computed.c:982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-982)

Источник: [computed.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:391 (libcss: css_computed_break_inside)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_2626f68cec4561a0"></a>
## `css_computed_caption_side`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_caption_side ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_caption_side`](../document.lm2#L25901):**

```lm2
document\css\libcss\css_computed_caption_side(input_style)
```

**Реализация C:** [computed.c:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-734)

Источник: [computed.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-268) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:268 (libcss: css_computed_caption_side)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-268) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_bcdcad5b71b006f5"></a>
## `css_computed_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_clear ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_clear`](../document.lm2#L25906):**

```lm2
document\css\libcss\css_computed_clear(input_style)
```

**Реализация C:** [computed.c:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-887)

Источник: [computed.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-330) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:330 (libcss: css_computed_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-330) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_45910c35c48ad55a"></a>
## `css_computed_clip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `rect` | `@css_computed_clip_rect` | Принимает стороны прямоугольника отсечения, их единицы и признаки автоматических значений. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_clip ( const css_computed_style * style , css_computed_clip_rect * rect )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_clip`](../document.lm2#L24931):**

```lm2
document\css\libcss\css_computed_clip(input_style input_rect)
```

**Реализация C:** [computed.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-400)

Источник: [computed.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:24924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24924)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:147 (libcss: css_computed_clip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:24924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24924)


<a id="method-capi_077db7f2875e6d82"></a>
## `css_computed_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `color` | `@css_color` | Принимает вычисленное значение цвета CSS-свойства «color». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_color ( const css_computed_style * style , css_color * color )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_color`](../document.lm2#L24907):**

```lm2
document\css\libcss\css_computed_color(input_style input_color)
```

**Реализация C:** [computed.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-454)

Источник: [computed.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:183 (libcss: css_computed_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)


<a id="method-capi_555951df40efa7cf"></a>
## `css_computed_column_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `column_count` | `@int32_t` | Принимает числовое значение вычисленного CSS-свойства «column-count». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_column_count ( const css_computed_style * style , int32_t * column_count )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_column_count`](../document.lm2#L25299):**

```lm2
document\css\libcss\css_computed_column_count(input_style input_column_count)
```

**Реализация C:** [computed.c:987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-987)

Источник: [computed.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-394) · [Адаптер LMX: document.lm2:25292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25292)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:394 (libcss: css_computed_column_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-394) · [Адаптер LMX: document.lm2:25292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25292)


<a id="method-capi_7925b92ceb40ab97"></a>
## `css_computed_column_fill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_column_fill ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_column_fill`](../document.lm2#L25911):**

```lm2
document\css\libcss\css_computed_column_fill(input_style)
```

**Реализация C:** [computed.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-993)

Источник: [computed.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-398) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:398 (libcss: css_computed_column_fill)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-398) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_39044cf8c064c97d"></a>
## `css_computed_column_gap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «column-gap»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «column-gap». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_column_gap ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_column_gap`](../document.lm2#L25036):**

```lm2
document\css\libcss\css_computed_column_gap(input_style input_length input_unit)
```

**Реализация C:** [computed.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-998)

Источник: [computed.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-401) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:401 (libcss: css_computed_column_gap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-401) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_37b6a1339cb0672d"></a>
## `css_computed_column_rule_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `color` | `@css_color` | Принимает вычисленное значение цвета CSS-свойства «column-rule-color». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_column_rule_color ( const css_computed_style * style , css_color * color )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_column_rule_color`](../document.lm2#L24913):**

```lm2
document\css\libcss\css_computed_column_rule_color(input_style input_color)
```

**Реализация C:** [computed.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1010)

Источник: [computed.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:405 (libcss: css_computed_column_rule_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)


<a id="method-capi_cf069582bf9726bf"></a>
## `css_computed_column_rule_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_column_rule_style ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_column_rule_style`](../document.lm2#L25916):**

```lm2
document\css\libcss\css_computed_column_rule_style(input_style)
```

**Реализация C:** [computed.c:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1022)

Источник: [computed.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-409) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:409 (libcss: css_computed_column_rule_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-409) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_51bbe120cad17832"></a>
## `css_computed_column_rule_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «column-rule-width»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «column-rule-width». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_column_rule_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_column_rule_width`](../document.lm2#L25044):**

```lm2
document\css\libcss\css_computed_column_rule_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1027)

Источник: [computed.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-412) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:412 (libcss: css_computed_column_rule_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-412) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_929e9fa2233bf63e"></a>
## `css_computed_column_span`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_column_span ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_column_span`](../document.lm2#L25921):**

```lm2
document\css\libcss\css_computed_column_span(input_style)
```

**Реализация C:** [computed.c:1041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1041)

Источник: [computed.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-416) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:416 (libcss: css_computed_column_span)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-416) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_bd4f832aa4197d4c"></a>
## `css_computed_column_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «column-width»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «column-width». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_column_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_column_width`](../document.lm2#L25052):**

```lm2
document\css\libcss\css_computed_column_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1046)

Источник: [computed.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-419) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:419 (libcss: css_computed_column_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-419) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_a11fe91bde69df2b"></a>
## `css_computed_content`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `content` | `const: @@css_computed_content_item` | Принимает список элементов вычисленного генерируемого содержимого: строк, изображений и счётчиков. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_content ( const css_computed_style * style , const css_computed_content_item * * content )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_content`](../document.lm2#L25356):**

```lm2
document\css\libcss\css_computed_content(input_style input_content)
```

**Реализация C:** [computed.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-406)

Источник: [computed.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:25348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25348)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:151 (libcss: css_computed_content)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:25348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25348)


<a id="method-capi_3949bd2169abdc6a"></a>
## `css_computed_counter_increment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `counters` | `const: @@css_computed_counter` | Принимает имена счётчиков и числовые значения их изменения или сброса из вычисленного свойства CSS. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_counter_increment ( const css_computed_style * style , const css_computed_counter * * counters )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_counter_increment`](../document.lm2#L25369):**

```lm2
document\css\libcss\css_computed_counter_increment(input_style input_counters)
```

**Реализация C:** [computed.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-382)

Источник: [computed.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:25361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25361)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:135 (libcss: css_computed_counter_increment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:25361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25361)


<a id="method-capi_e473c445e6b32615"></a>
## `css_computed_counter_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `counters` | `const: @@css_computed_counter` | Принимает имена счётчиков и числовые значения их изменения или сброса из вычисленного свойства CSS. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_counter_reset ( const css_computed_style * style , const css_computed_counter * * counters )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_counter_reset`](../document.lm2#L25376):**

```lm2
document\css\libcss\css_computed_counter_reset(input_style input_counters)
```

**Реализация C:** [computed.c:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-388)

Источник: [computed.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:25361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25361)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:139 (libcss: css_computed_counter_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:25361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25361)


<a id="method-capi_1555b9cfa5e0d0bc"></a>
## `css_computed_cursor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `urls` | `@@@lwc_string` | Принимает список URL изображений курсора из вычисленного свойства CSS cursor. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_cursor ( const css_computed_style * style , lwc_string * * * urls )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_cursor`](../document.lm2#L25429):**

```lm2
document\css\libcss\css_computed_cursor(input_style input_urls)
```

**Реализация C:** [computed.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-394)

Источник: [computed.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:25422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25422)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:143 (libcss: css_computed_cursor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:25422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25422)


<a id="method-capi_f0c2dc39f3745dc3"></a>
## `css_computed_direction`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_direction ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_direction`](../document.lm2#L25926):**

```lm2
document\css\libcss\css_computed_direction(input_style)
```

**Реализация C:** [computed.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-739)

Источник: [computed.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:271 (libcss: css_computed_direction)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_f2e12e301a92e3fd"></a>
## `css_computed_display`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `root` | `native_bool` | Признак корневого элемента документа, влияющий на уточнение вычисленного display. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_display ( const css_computed_style * style , bool root )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_display`](../document.lm2#L24809):**

```lm2
document\css\libcss\css_computed_display(input_style input_root)
```

**Реализация C:** [computed.c:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1052)

Источник: [computed.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-427) · [Адаптер LMX: document.lm2:24802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24802)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:427 (libcss: css_computed_display)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-427) · [Адаптер LMX: document.lm2:24802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24802)


<a id="method-capi_2d28df76be62e36d"></a>
## `css_computed_display_static`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_display_static ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_display_static`](../document.lm2#L25931):**

```lm2
document\css\libcss\css_computed_display_static(input_style)
```

**Реализация C:** [computed.c:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1092)

Источник: [computed.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-430) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:430 (libcss: css_computed_display_static)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-430) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_b4efa8165fab9328"></a>
## `css_computed_empty_cells`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_empty_cells ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_empty_cells`](../document.lm2#L25936):**

```lm2
document\css\libcss\css_computed_empty_cells(input_style)
```

**Реализация C:** [computed.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-821)

Источник: [computed.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-307) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:307 (libcss: css_computed_empty_cells)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-307) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_706627dc2811a6e4"></a>
## `css_computed_fill_opacity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `fill_opacity` | `@css_fixed` | Принимает числовое значение вычисленного CSS-свойства «fill-opacity». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_fill_opacity ( const css_computed_style * style , css_fixed * fill_opacity )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_fill_opacity`](../document.lm2#L24943):**

```lm2
document\css\libcss\css_computed_fill_opacity(input_style input_fill_opacity)
```

**Реализация C:** [computed.c:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-937)

Источник: [computed.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-362) · [Адаптер LMX: document.lm2:24936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24936)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:362 (libcss: css_computed_fill_opacity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-362) · [Адаптер LMX: document.lm2:24936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24936)


<a id="method-capi_0a51c432d9732be4"></a>
## `css_computed_flex_basis`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «flex-basis»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «flex-basis». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_flex_basis ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_flex_basis`](../document.lm2#L25060):**

```lm2
document\css\libcss\css_computed_flex_basis(input_style input_length input_unit)
```

**Реализация C:** [computed.c:1215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1215)

Источник: [computed.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-505) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:505 (libcss: css_computed_flex_basis)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-505) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_ec9c11a060b2f9f7"></a>
## `css_computed_flex_direction`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_flex_direction ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_flex_direction`](../document.lm2#L25941):**

```lm2
document\css\libcss\css_computed_flex_direction(input_style)
```

**Реализация C:** [computed.c:1221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1221)

Источник: [computed.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-510) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:510 (libcss: css_computed_flex_direction)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-510) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_6b451636e7a028d7"></a>
## `css_computed_flex_grow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `number` | `@css_fixed` | Принимает числовое значение вычисленного CSS-свойства «flex-grow». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_flex_grow ( const css_computed_style * style , css_fixed * number )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_flex_grow`](../document.lm2#L24954):**

```lm2
document\css\libcss\css_computed_flex_grow(input_style input_number)
```

**Реализация C:** [computed.c:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1226)

Источник: [computed.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-513) · [Адаптер LMX: document.lm2:24947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24947)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:513 (libcss: css_computed_flex_grow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-513) · [Адаптер LMX: document.lm2:24947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24947)


<a id="method-capi_d88d157253acfde2"></a>
## `css_computed_flex_shrink`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `number` | `@css_fixed` | Принимает числовое значение вычисленного CSS-свойства «flex-shrink». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_flex_shrink ( const css_computed_style * style , css_fixed * number )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_flex_shrink`](../document.lm2#L24960):**

```lm2
document\css\libcss\css_computed_flex_shrink(input_style input_number)
```

**Реализация C:** [computed.c:1232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1232)

Источник: [computed.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-517) · [Адаптер LMX: document.lm2:24947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24947)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:517 (libcss: css_computed_flex_shrink)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-517) · [Адаптер LMX: document.lm2:24947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24947)


<a id="method-capi_180e044cf9db5661"></a>
## `css_computed_flex_wrap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_flex_wrap ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_flex_wrap`](../document.lm2#L25946):**

```lm2
document\css\libcss\css_computed_flex_wrap(input_style)
```

**Реализация C:** [computed.c:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1238)

Источник: [computed.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-521) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:521 (libcss: css_computed_flex_wrap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-521) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_2f2045241c1ad7c0"></a>
## `css_computed_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_float ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_float`](../document.lm2#L25951):**

```lm2
document\css\libcss\css_computed_float(input_style)
```

**Реализация C:** [computed.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-826)

Источник: [computed.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-310) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:310 (libcss: css_computed_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-310) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_8fbe70a866e2a503"></a>
## `css_computed_font_family`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `names` | `@@@lwc_string` | Принимает упорядоченные имена семейств шрифтов из вычисленного CSS-свойства font-family. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_font_family ( const css_computed_style * style , lwc_string * * * names )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_font_family`](../document.lm2#L25406):**

```lm2
document\css\libcss\css_computed_font_family(input_style input_names)
```

**Реализация C:** [computed.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1107)

Источник: [computed.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-439) · [Адаптер LMX: document.lm2:25399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25399)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:439 (libcss: css_computed_font_family)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-439) · [Адаптер LMX: document.lm2:25399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25399)


<a id="method-capi_e0ecc82770deb999"></a>
## `css_computed_font_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «font-size»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «font-size». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_font_size ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_font_size`](../document.lm2#L25068):**

```lm2
document\css\libcss\css_computed_font_size(input_style input_length input_unit)
```

**Реализация C:** [computed.c:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-418)

Источник: [computed.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:159 (libcss: css_computed_font_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_d5f03bac5f2ed943"></a>
## `css_computed_font_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_font_style ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_font_style`](../document.lm2#L25956):**

```lm2
document\css\libcss\css_computed_font_style(input_style)
```

**Реализация C:** [computed.c:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-839)

Источник: [computed.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-316) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:316 (libcss: css_computed_font_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-316) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_ed42d0741c6d2334"></a>
## `css_computed_font_variant`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_font_variant ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_font_variant`](../document.lm2#L25961):**

```lm2
document\css\libcss\css_computed_font_variant(input_style)
```

**Реализация C:** [computed.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1097)

Источник: [computed.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:433 (libcss: css_computed_font_variant)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_cfd99f8008d17782"></a>
## `css_computed_font_weight`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_font_weight ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_font_weight`](../document.lm2#L25966):**

```lm2
document\css\libcss\css_computed_font_weight(input_style)
```

**Реализация C:** [computed.c:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1133)

Источник: [computed.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-455) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:455 (libcss: css_computed_font_weight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-455) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_e25444f6455746ef"></a>
## `css_computed_format_list_style`

Форматирование значения в текстовую string, управляемую стилем списка.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | [in] Вычисленный стиль, используемый для форматирования. |
| `value` | `int` | [in] Значение для форматирования. |
| `buffer` | `@char` | [out] buffer для получения форматированного результата. |
| `buffer_length` | `size_t` | [in] Длина buffer |
| `format_length` | `@size_t` | [out] Полная длина форматированного результата, которая может превышать buffer_length, и в этом случае данные buffer не будут полными. |

**Тип результата LMX:** `css_error`.

```c
css_error css_computed_format_list_style ( const css_computed_style * style , int value , char * buffer , size_t buffer_length , size_t * format_length )
```

**Результат:** CSS_OK об успехе и buffer и format_length обновлены.

**Форма вызова [`css_computed_format_list_style`](../document.lm2#L24797):**

```lm2
document\css\libcss\css_computed_format_list_style(input_style input_value input_buffer input_buffer_length input_format_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

экспортированный интерфейс, определенный в select.h

</details>

**Реализация C:** [format_list_style.c:1192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fformat_list_style.c&lang=ru#line-1192)

Источник: [format_list_style.c:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fformat_list_style.c&lang=ru#line-1191) · [computed.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:24781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24781) · [computed.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:24781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24781)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:104 (libcss: css_computed_format_list_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:24781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24781)


<a id="method-capi_2d601333ca5cdb21"></a>
## `css_computed_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «height»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «height». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_height`](../document.lm2#L25075):**

```lm2
document\css\libcss\css_computed_height(input_style input_length input_unit)
```

**Реализация C:** [computed.c:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-676)

Источник: [computed.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:230 (libcss: css_computed_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_b34dc0eb3875bba6"></a>
## `css_computed_justify_content`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_justify_content ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_justify_content`](../document.lm2#L25971):**

```lm2
document\css\libcss\css_computed_justify_content(input_style)
```

**Реализация C:** [computed.c:1243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1243)

Источник: [computed.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:524 (libcss: css_computed_justify_content)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_0e15381201183947"></a>
## `css_computed_left`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «left»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «left». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_left`](../document.lm2#L25082):**

```lm2
document\css\libcss\css_computed_left(input_style input_length input_unit)
```

**Реализация C:** [computed.c:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-598)

Источник: [computed.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:207 (libcss: css_computed_left)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_978188605ba42988"></a>
## `css_computed_letter_spacing`

**************************************************************************** Средства доступа к свойствам * *************************************************************************

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «letter-spacing»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «letter-spacing». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_letter_spacing ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_letter_spacing`](../document.lm2#L25092):**

```lm2
document\css\libcss\css_computed_letter_spacing(input_style input_length input_unit)
```

**Реализация C:** [computed.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-339)

Источник: [computed.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-334) · [computed.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987) · [computed.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987) · [computed.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-334) · [computed.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:115 (libcss: css_computed_letter_spacing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_d4c1d50bbda43084"></a>
## `css_computed_line_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «line-height»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «line-height». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_line_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_line_height`](../document.lm2#L25100):**

```lm2
document\css\libcss\css_computed_line_height(input_style input_length input_unit)
```

**Реализация C:** [computed.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-682)

Источник: [computed.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:234 (libcss: css_computed_line_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_7b19aecef074f4ec"></a>
## `css_computed_list_style_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `url` | `@@lwc_string` | Принимает URL изображения, сохранённый в вычисленном свойстве CSS. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_list_style_image ( const css_computed_style * style , lwc_string * * url )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_list_style_image`](../document.lm2#L25394):**

```lm2
document\css\libcss\css_computed_list_style_image(input_style input_url)
```

**Реализация C:** [computed.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-460)

Источник: [computed.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:25381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25381)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:187 (libcss: css_computed_list_style_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:25381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25381)


<a id="method-capi_3feeb693ea11d685"></a>
## `css_computed_list_style_position`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_list_style_position ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_list_style_position`](../document.lm2#L25976):**

```lm2
document\css\libcss\css_computed_list_style_position(input_style)
```

**Реализация C:** [computed.c:1163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1163)

Источник: [computed.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-473) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:473 (libcss: css_computed_list_style_position)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-473) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_5acda1e1e09c6338"></a>
## `css_computed_list_style_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_list_style_type ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_list_style_type`](../document.lm2#L25981):**

```lm2
document\css\libcss\css_computed_list_style_type(input_style)
```

**Реализация C:** [computed.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1138)

Источник: [computed.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-458) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:458 (libcss: css_computed_list_style_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-458) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_d850f76876251c6f"></a>
## `css_computed_margin_bottom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «margin-bottom»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «margin-bottom». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_margin_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_margin_bottom`](../document.lm2#L25108):**

```lm2
document\css\libcss\css_computed_margin_bottom(input_style input_length input_unit)
```

**Реализация C:** [computed.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-712)

Источник: [computed.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:254 (libcss: css_computed_margin_bottom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_11bf1fa480f71350"></a>
## `css_computed_margin_left`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «margin-left»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «margin-left». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_margin_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_margin_left`](../document.lm2#L25116):**

```lm2
document\css\libcss\css_computed_margin_left(input_style input_length input_unit)
```

**Реализация C:** [computed.c:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-718)

Источник: [computed.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-258) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:258 (libcss: css_computed_margin_left)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-258) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_427ee470c36d7a2b"></a>
## `css_computed_margin_right`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «margin-right»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «margin-right». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_margin_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_margin_right`](../document.lm2#L25124):**

```lm2
document\css\libcss\css_computed_margin_right(input_style input_length input_unit)
```

**Реализация C:** [computed.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-706)

Источник: [computed.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:250 (libcss: css_computed_margin_right)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_d80a55932e4195f6"></a>
## `css_computed_margin_top`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «margin-top»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «margin-top». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_margin_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_margin_top`](../document.lm2#L25132):**

```lm2
document\css\libcss\css_computed_margin_top(input_style input_length input_unit)
```

**Реализация C:** [computed.c:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-700)

Источник: [computed.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:246 (libcss: css_computed_margin_top)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_251e5b2d31c3aa2d"></a>
## `css_computed_max_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «max-height»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «max-height». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_max_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_max_height`](../document.lm2#L25140):**

```lm2
document\css\libcss\css_computed_max_height(input_style input_length input_unit)
```

**Реализация C:** [computed.c:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-744)

Источник: [computed.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:274 (libcss: css_computed_max_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_21467ef9da445572"></a>
## `css_computed_max_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «max-width»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «max-width». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_max_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_max_width`](../document.lm2#L25148):**

```lm2
document\css\libcss\css_computed_max_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-750)

Источник: [computed.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-278) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:278 (libcss: css_computed_max_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-278) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_86b67ba2c7176de2"></a>
## `css_computed_min_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «min-height»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «min-height». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_min_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_min_height`](../document.lm2#L25156):**

```lm2
document\css\libcss\css_computed_min_height(input_style input_length input_unit)
```

**Реализация C:** [computed.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-844)

Источник: [computed.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-319) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:319 (libcss: css_computed_min_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-319) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_56d680a3572bfb45"></a>
## `css_computed_min_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «min-width»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «min-width». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_min_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_min_width`](../document.lm2#L25164):**

```lm2
document\css\libcss\css_computed_min_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-863)

Источник: [computed.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-323) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:323 (libcss: css_computed_min_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-323) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_73b45efb3af53c48"></a>
## `css_computed_opacity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `opacity` | `@css_fixed` | Принимает числовое значение вычисленного CSS-свойства «opacity». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_opacity ( const css_computed_style * style , css_fixed * opacity )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_opacity`](../document.lm2#L24971):**

```lm2
document\css\libcss\css_computed_opacity(input_style input_opacity)
```

**Реализация C:** [computed.c:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-931)

Источник: [computed.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-358) · [Адаптер LMX: document.lm2:24964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24964)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:358 (libcss: css_computed_opacity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-358) · [Адаптер LMX: document.lm2:24964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24964)


<a id="method-capi_2149a281cbf7803f"></a>
## `css_computed_order`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `order` | `@int32_t` | Принимает числовое значение вычисленного CSS-свойства «order». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_order ( const css_computed_style * style , int32_t * order )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_order`](../document.lm2#L25310):**

```lm2
document\css\libcss\css_computed_order(input_style input_order)
```

**Реализация C:** [computed.c:1248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1248)

Источник: [computed.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-527) · [Адаптер LMX: document.lm2:25303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25303)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:527 (libcss: css_computed_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-527) · [Адаптер LMX: document.lm2:25303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25303)


<a id="method-capi_d524ffb05f9a8af6"></a>
## `css_computed_orphans`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `orphans` | `@int32_t` | Принимает числовое значение вычисленного CSS-свойства «orphans». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_orphans ( const css_computed_style * style , int32_t * orphans )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_orphans`](../document.lm2#L25321):**

```lm2
document\css\libcss\css_computed_orphans(input_style input_orphans)
```

**Реализация C:** [computed.c:1188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1188)

Источник: [computed.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:25314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25314)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:488 (libcss: css_computed_orphans)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:25314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25314)


<a id="method-capi_03bd466568cbad08"></a>
## `css_computed_outline_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `color` | `@css_color` | Принимает вычисленное значение цвета CSS-свойства «outline-color». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_outline_color ( const css_computed_style * style , css_color * color )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_outline_color`](../document.lm2#L24919):**

```lm2
document\css\libcss\css_computed_outline_color(input_style input_color)
```

**Реализация C:** [computed.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-345)

Источник: [computed.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:119 (libcss: css_computed_outline_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)


<a id="method-capi_f4337afff33c482a"></a>
## `css_computed_outline_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_outline_style ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_outline_style`](../document.lm2#L25986):**

```lm2
document\css\libcss\css_computed_outline_style(input_style)
```

**Реализация C:** [computed.c:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1143)

Источник: [computed.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-461) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:461 (libcss: css_computed_outline_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-461) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_51fa364151477df3"></a>
## `css_computed_outline_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «outline-width»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «outline-width». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_outline_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_outline_width`](../document.lm2#L25172):**

```lm2
document\css\libcss\css_computed_outline_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-351)

Источник: [computed.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:122 (libcss: css_computed_outline_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_14a1395eb7095fc1"></a>
## `css_computed_overflow_x`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_overflow_x ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_overflow_x`](../document.lm2#L25991):**

```lm2
document\css\libcss\css_computed_overflow_x(input_style)
```

**Реализация C:** [computed.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-916)

Источник: [computed.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-349) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:349 (libcss: css_computed_overflow_x)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-349) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_4d00ac3da1001fdf"></a>
## `css_computed_overflow_y`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_overflow_y ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_overflow_y`](../document.lm2#L25996):**

```lm2
document\css\libcss\css_computed_overflow_y(input_style)
```

**Реализация C:** [computed.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-921)

Источник: [computed.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-352) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:352 (libcss: css_computed_overflow_y)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-352) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_ea28883186608fb6"></a>
## `css_computed_padding_bottom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «padding-bottom»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «padding-bottom». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_padding_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_padding_bottom`](../document.lm2#L25180):**

```lm2
document\css\libcss\css_computed_padding_bottom(input_style input_length input_unit)
```

**Реализация C:** [computed.c:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-904)

Источник: [computed.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-341) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:341 (libcss: css_computed_padding_bottom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-341) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_157eff0bf3c8a666"></a>
## `css_computed_padding_left`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «padding-left»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «padding-left». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_padding_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_padding_left`](../document.lm2#L25188):**

```lm2
document\css\libcss\css_computed_padding_left(input_style input_length input_unit)
```

**Реализация C:** [computed.c:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-910)

Источник: [computed.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-345) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:345 (libcss: css_computed_padding_left)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-345) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_a47d359787ba5b78"></a>
## `css_computed_padding_right`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «padding-right»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «padding-right». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_padding_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_padding_right`](../document.lm2#L25196):**

```lm2
document\css\libcss\css_computed_padding_right(input_style input_length input_unit)
```

**Реализация C:** [computed.c:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-898)

Источник: [computed.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-337) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:337 (libcss: css_computed_padding_right)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-337) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_5b0c98a5cfe15718"></a>
## `css_computed_padding_top`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «padding-top»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «padding-top». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_padding_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_padding_top`](../document.lm2#L25204):**

```lm2
document\css\libcss\css_computed_padding_top(input_style input_length input_unit)
```

**Реализация C:** [computed.c:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-892)

Источник: [computed.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-333) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:333 (libcss: css_computed_padding_top)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-333) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_e373f21ebf9cd16c"></a>
## `css_computed_page_break_after`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_page_break_after ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_page_break_after`](../document.lm2#L26001):**

```lm2
document\css\libcss\css_computed_page_break_after(input_style)
```

**Реализация C:** [computed.c:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1173)

Источник: [computed.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:479 (libcss: css_computed_page_break_after)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_daecb92acb9cc04b"></a>
## `css_computed_page_break_before`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_page_break_before ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_page_break_before`](../document.lm2#L26006):**

```lm2
document\css\libcss\css_computed_page_break_before(input_style)
```

**Реализация C:** [computed.c:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1178)

Источник: [computed.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-482) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:482 (libcss: css_computed_page_break_before)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-482) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_85d1ac9ba3169d73"></a>
## `css_computed_page_break_inside`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_page_break_inside ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_page_break_inside`](../document.lm2#L26011):**

```lm2
document\css\libcss\css_computed_page_break_inside(input_style)
```

**Реализация C:** [computed.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1183)

Источник: [computed.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-485) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:485 (libcss: css_computed_page_break_inside)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-485) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_3608aea2c7af298e"></a>
## `css_computed_position`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_position ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_position`](../document.lm2#L26016):**

```lm2
document\css\libcss\css_computed_position(input_style)
```

**Реализация C:** [computed.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-926)

Источник: [computed.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:355 (libcss: css_computed_position)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_168e069844c55cc9"></a>
## `css_computed_quotes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `quotes` | `@@@lwc_string` | Принимает пары открывающих и закрывающих строк кавычек из вычисленного CSS-свойства quotes. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_quotes ( const css_computed_style * style , lwc_string * * * quotes )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_quotes`](../document.lm2#L25418):**

```lm2
document\css\libcss\css_computed_quotes(input_style input_quotes)
```

**Реализация C:** [computed.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-466)

Источник: [computed.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:25410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25410)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:191 (libcss: css_computed_quotes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:25410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25410)


<a id="method-capi_0d0092a1c6adbca3"></a>
## `css_computed_right`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «right»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «right». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_right`](../document.lm2#L25211):**

```lm2
document\css\libcss\css_computed_right(input_style input_length input_unit)
```

**Реализация C:** [computed.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-511)

Источник: [computed.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:199 (libcss: css_computed_right)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_77daa26727cc4206"></a>
## `css_computed_row_gap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «row-gap»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «row-gap». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_row_gap ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_row_gap`](../document.lm2#L25218):**

```lm2
document\css\libcss\css_computed_row_gap(input_style input_length input_unit)
```

**Реализация C:** [computed.c:1004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1004)

Источник: [computed.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-423) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:423 (libcss: css_computed_row_gap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-423) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_132ec53bd8cd6762"></a>
## `css_computed_stroke_opacity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `stroke_opacity` | `@css_fixed` | Принимает числовое значение вычисленного CSS-свойства «stroke-opacity». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_stroke_opacity ( const css_computed_style * style , css_fixed * stroke_opacity )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_stroke_opacity`](../document.lm2#L24982):**

```lm2
document\css\libcss\css_computed_stroke_opacity(input_style input_stroke_opacity)
```

**Реализация C:** [computed.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-943)

Источник: [computed.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-366) · [Адаптер LMX: document.lm2:24975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24975)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:366 (libcss: css_computed_stroke_opacity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-366) · [Адаптер LMX: document.lm2:24975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24975)


<a id="method-capi_3ea89517dc21e917"></a>
## `css_computed_style_compose`

Составьте два вычисляемых стиля

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parent` | `const: @css_computed_style` | Родительский стиль |
| `child` | `const: @css_computed_style` | Детский стиль |
| `unit_ctx` | `const: @css_unit_ctx` | Окружение для разрешения единиц CSS, включая размеры области просмотра и контекст размеров шрифта. † |
| `result` | `@@css_computed_style` | Обновлено, чтобы указать на новый составной стиль. Право собственности передано клиенту. |

**Тип результата LMX:** `css_error`.

```c
css_error css_computed_style_compose ( const css_computed_style * restrict parent , const css_computed_style * restrict child , const css_unit_ctx * unit_ctx , css_computed_style * * restrict result )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_computed_style_compose`](../document.lm2#L24776):**

```lm2
document\css\libcss\css_computed_style_compose(input_parent input_child input_unit_ctx input_result)
```

<details>
<summary>Подробности из документации библиотеки</summary>

pre: `parent` — полностью составленный стиль (поэтому не имеет наследственных свойств)

</details>

**Реализация C:** [computed.c:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-296)

Источник: [computed.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-283) · [computed.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:24762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24762) · [computed.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-283)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:82 (libcss: css_computed_style_compose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:24762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24762)


<a id="method-capi_e1188fc0ff751cdc"></a>
## `css_computed_style_destroy`

Уничтожить вычисленный стиль

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `@css_computed_style` | Стиль, который нужно уничтожить |

**Тип результата LMX:** `css_error`.

```c
css_error css_computed_style_destroy ( css_computed_style * style )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_computed_style_destroy`](../document.lm2#L26112):**

```lm2
document\css\libcss\css_computed_style_destroy(input_style)
```

**Реализация C:** [computed.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-107)

Источник: [computed.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-101) · [computed.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:26105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26105)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:80 (libcss: css_computed_style_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:26105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26105)


<a id="method-capi_441e9ecffe40cfe9"></a>
## `css_computed_table_layout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_table_layout ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_table_layout`](../document.lm2#L26021):**

```lm2
document\css\libcss\css_computed_table_layout(input_style)
```

**Реализация C:** [computed.c:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1148)

Источник: [computed.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-464) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:464 (libcss: css_computed_table_layout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-464) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_89fa87ae5ebce5b1"></a>
## `css_computed_text_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_text_align ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_text_align`](../document.lm2#L26026):**

```lm2
document\css\libcss\css_computed_text_align(input_style)
```

**Реализация C:** [computed.c:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1168)

Источник: [computed.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-476) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:476 (libcss: css_computed_text_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-476) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_8b6397b6cfb44710"></a>
## `css_computed_text_decoration`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_text_decoration ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_text_decoration`](../document.lm2#L26031):**

```lm2
document\css\libcss\css_computed_text_decoration(input_style)
```

**Реализация C:** [computed.c:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1102)

Источник: [computed.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:436 (libcss: css_computed_text_decoration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_16ed1c995a3faf6f"></a>
## `css_computed_text_indent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «text-indent»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «text-indent». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_text_indent ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_text_indent`](../document.lm2#L25226):**

```lm2
document\css\libcss\css_computed_text_indent(input_style input_length input_unit)
```

**Реализация C:** [computed.c:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-954)

Источник: [computed.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-373) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:373 (libcss: css_computed_text_indent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-373) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_5b10913bf6b5f5a0"></a>
## `css_computed_text_transform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_text_transform ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_text_transform`](../document.lm2#L26036):**

```lm2
document\css\libcss\css_computed_text_transform(input_style)
```

**Реализация C:** [computed.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-949)

Источник: [computed.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:370 (libcss: css_computed_text_transform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_853c7b6b9ea19a1f"></a>
## `css_computed_top`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «top»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «top». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_top`](../document.lm2#L25233):**

```lm2
document\css\libcss\css_computed_top(input_style input_length input_unit)
```

**Реализация C:** [computed.c:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-472)

Источник: [computed.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:195 (libcss: css_computed_top)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_cccaefa3af2bbf9c"></a>
## `css_computed_unicode_bidi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_unicode_bidi ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_unicode_bidi`](../document.lm2#L26041):**

```lm2
document\css\libcss\css_computed_unicode_bidi(input_style)
```

**Реализация C:** [computed.c:1153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1153)

Источник: [computed.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:467 (libcss: css_computed_unicode_bidi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_cc009cefda557394"></a>
## `css_computed_vertical_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «vertical-align»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «vertical-align». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_vertical_align ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_vertical_align`](../document.lm2#L25241):**

```lm2
document\css\libcss\css_computed_vertical_align(input_style input_length input_unit)
```

**Реализация C:** [computed.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-412)

Источник: [computed.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-155) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:155 (libcss: css_computed_vertical_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-155) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_98aec801991de0e3"></a>
## `css_computed_visibility`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_visibility ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_visibility`](../document.lm2#L26046):**

```lm2
document\css\libcss\css_computed_visibility(input_style)
```

<a id="worked-capi_98aec801991de0e3"></a>
**Пример на LMX · `css_computed_visibility`**

Сверим ответ `css_computed_visibility` с контрольным значением `expected` того же типа.

```lm2
uint8_t: observed := document\css\libcss\css_computed_visibility(style)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [computed.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1158)

Источник: [computed.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:470 (libcss: css_computed_visibility)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_bc15e74a25dbe04c"></a>
## `css_computed_white_space`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_white_space ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_white_space`](../document.lm2#L26051):**

```lm2
document\css\libcss\css_computed_white_space(input_style)
```

**Реализация C:** [computed.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-960)

Источник: [computed.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-377) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:377 (libcss: css_computed_white_space)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-377) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_637bcd8095608069"></a>
## `css_computed_widows`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `widows` | `@int32_t` | Принимает числовое значение вычисленного CSS-свойства «widows». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_widows ( const css_computed_style * style , int32_t * widows )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_widows`](../document.lm2#L25332):**

```lm2
document\css\libcss\css_computed_widows(input_style input_widows)
```

**Реализация C:** [computed.c:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1194)

Источник: [computed.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-492) · [Адаптер LMX: document.lm2:25325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25325)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:492 (libcss: css_computed_widows)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-492) · [Адаптер LMX: document.lm2:25325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25325)


<a id="method-capi_596a5dc5062839e0"></a>
## `css_computed_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «width»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «width». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_width`](../document.lm2#L25248):**

```lm2
document\css\libcss\css_computed_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-807)

Источник: [computed.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-304) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:304 (libcss: css_computed_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-304) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_e0caeb8b00940f70"></a>
## `css_computed_width_px`

Получите значение свойства ширины в пикселях устройства.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | [in] Компьютерный стиль. |
| `unit_ctx` | `const: @css_unit_ctx` | [in] context преобразования единиц измерения. |
| `available_px` | `int` | [in] Доступная ширина в пикселях. |
| `px_out` | `@int` | [out] Возвращает ширину в пикселях тогда и только тогда, когда вызов возвращает CSS_WIDTH_SET. |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_width_px ( const css_computed_style * style , const css_unit_ctx * unit_ctx , int available_px , int * px_out )
```

**Результат:** CSS_WIDTH_SET или CSS_WIDTH_AUTO.

**Форма вызова [`css_computed_width_px`](../document.lm2#L24865):**

```lm2
document\css\libcss\css_computed_width_px(input_style input_unit_ctx input_available_px input_px_out)
```

<a id="worked-capi_e0caeb8b00940f70"></a>
**Пример на LMX · `css_computed_width_px`**

Сравним результат `css_computed_width_px` с порогом 16, включая саму границу.

```lm2
uint8_t: measured := document\css\libcss\css_computed_width_px(style unit_ctx available_px px_out)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Если для available_px установлено отрицательное число (недопустимое), то, если для вычисления потребуется действительная доступная ширина, оно вернет CSS_WIDTH_AUTO.

Это преобразует выражения `calc()` в используемые значения.

</details>

**Реализация C:** [computed.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-756)

Источник: [computed.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-282) · [Адаптер LMX: document.lm2:24852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24852) · [computed.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:24852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24852)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:298 (libcss: css_computed_width_px)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:24852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24852)


<a id="method-capi_45aac5a3de0e3522"></a>
## `css_computed_word_spacing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `length` | `@css_fixed` | Принимает числовую величину составляющей вычисленного CSS-свойства «word-spacing»; единица измерения выдаётся отдельно. † |
| `unit` | `@css_unit` | Принимает единицу CSS для возвращаемого размера свойства «word-spacing». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_word_spacing ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_word_spacing`](../document.lm2#L25256):**

```lm2
document\css\libcss\css_computed_word_spacing(input_style input_length input_unit)
```

**Реализация C:** [computed.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-371)

Источник: [computed.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:131 (libcss: css_computed_word_spacing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)


<a id="method-capi_2075d58ced58983f"></a>
## `css_computed_writing_mode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_writing_mode ( const css_computed_style * style )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_writing_mode`](../document.lm2#L26056):**

```lm2
document\css\libcss\css_computed_writing_mode(input_style)
```

**Реализация C:** [computed.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-377)

Источник: [computed.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:313 (libcss: css_computed_writing_mode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)


<a id="method-capi_baf343d3301bd45c"></a>
## `css_computed_z_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | Вычисленный стиль CSS с разрешёнными значениями свойств. † |
| `z_index` | `@int32_t` | Принимает числовое значение вычисленного CSS-свойства «z-index». † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_computed_z_index ( const css_computed_style * style , int32_t * z_index )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`css_computed_z_index`](../document.lm2#L25343):**

```lm2
document\css\libcss\css_computed_z_index(input_style input_z_index)
```

**Реализация C:** [computed.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-694)

Источник: [computed.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:25336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25336)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:242 (libcss: css_computed_z_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:25336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25336)


<a id="method-capi_baa366239306685c"></a>
## `css_divide_fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `const: css_fixed` | Левый операнд с фиксированной точкой для деления. † |
| `y` | `const: css_fixed` | Правый операнд с фиксированной точкой для деления. † |

**Тип результата LMX:** `css_fixed`.

```c
static inline css_fixed css_divide_fixed ( const css_fixed x , const css_fixed y )
```

**Нативный результат:** `css_fixed`.

**Форма вызова [`css_divide_fixed`](../document.lm2#L24461):**

```lm2
document\css\libcss\css_divide_fixed(input_x input_y)
```

**Реализация в заголовке:** [fpmath.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:24448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24448)

Источник: [fpmath.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:24448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24448)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_2565fef9f27072d1"></a>
## `css_error_to_string`

Преобразование значения ошибки libcss в string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `css_error` | error code для преобразования |

**Тип результата LMX:** `const: @char`.

```c
const char * css_error_to_string ( css_error error )
```

**Результат:** pointer на строковое представление ошибки или NULL, если неизвестно.

**Форма вызова [`css_error_to_string`](../document.lm2#L24565):**

```lm2
document\css\libcss\css_error_to_string(input_error)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Преобразование error code LibCSS в string

</details>

**Реализация C:** [errors.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-18)

Источник: [errors.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-12) · [errors.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ferrors.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:24558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24558) · [errors.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ferrors.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:24558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24558)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_eb8f485296e358af"></a>
## `css_float_to_fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: float` | Числовое значение для преобразования в представление CSS с фиксированной точкой. † |

**Тип результата LMX:** `css_fixed`.

```c
static inline css_fixed css_float_to_fixed ( const float a )
```

**Нативный результат:** `css_fixed`.

**Форма вызова [`css_float_to_fixed`](../document.lm2#L24483):**

```lm2
document\css\libcss\css_float_to_fixed(input_a)
```

**Реализация в заголовке:** [fpmath.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:24478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24478)

Источник: [fpmath.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:24478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24478)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_fd7a9b136d1567cb"></a>
## `css_font_face_count_srcs`

Получите количество потенциальных местоположений источников для шрифта.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font_face` | `const: @css_font_face` | Шрифт-лицо |
| `count` | `@uint32_t` | pointer на местоположение для получения результата |

**Тип результата LMX:** `css_error`.

```c
css_error css_font_face_count_srcs ( const css_font_face * font_face , uint32_t * count )
```

**Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

**Форма вызова [`css_font_face_count_srcs`](../document.lm2#L25457):**

```lm2
document\css\libcss\css_font_face_count_srcs(input_font_face input_count)
```

<a id="worked-capi_fd7a9b136d1567cb"></a>
**Пример на LMX · `css_font_face_count_srcs`**

Вызовем `css_font_face_count_srcs` один раз и сравним код с ожидаемым для этого случая.

```lm2
document\css\libcss\css_error: observed := document\css\libcss\css_font_face_count_srcs(font_face count)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [font_face.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-152)

Источник: [font_face.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-144) · [font_face.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:25448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25448)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_724490157bf9407c"></a>
## `css_font_face_font_style`

Получите стиль шрифта для шрифта-face.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font_face` | `const: @css_font_face` | Разобранное описание @font-face с семейством, стилем, насыщенностью и источниками шрифта. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_font_face_font_style ( const css_font_face * font_face )
```

**Результат:** Стиль, как css_font_style_e

**Форма вызова [`css_font_face_font_style`](../document.lm2#L26069):**

```lm2
document\css\libcss\css_font_face_font_style(input_font_face)
```

**Реализация C:** [font_face.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-128)

Источник: [font_face.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-122) · [font_face.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:26061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26061) · [font_face.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-122)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_da5eb3a56742f09f"></a>
## `css_font_face_font_weight`

Получите вес шрифта для шрифта-face.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font_face` | `const: @css_font_face` | Разобранное описание @font-face с семейством, стилем, насыщенностью и источниками шрифта. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t css_font_face_font_weight ( const css_font_face * font_face )
```

**Результат:** Стиль, как css_font_weight_e

**Форма вызова [`css_font_face_font_weight`](../document.lm2#L26077):**

```lm2
document\css\libcss\css_font_face_font_weight(input_font_face)
```

**Реализация C:** [font_face.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-139)

Источник: [font_face.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-133) · [font_face.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:26061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26061) · [font_face.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-133)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_1371fe5a009f8cf8"></a>
## `css_font_face_get_font_family`

Получить имя семейства шрифтов шрифта

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font_face` | `const: @css_font_face` | Шрифт-лицо |
| `font_family` | `@@lwc_string` | Принимает объявленное имя семейства @font-face. † |

**Тип результата LMX:** `css_error`.

```c
css_error css_font_face_get_font_family ( const css_font_face * font_face , lwc_string * * font_family )
```

**Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

**Форма вызова [`css_font_face_get_font_family`](../document.lm2#L25443):**

```lm2
document\css\libcss\css_font_face_get_font_family(input_font_face input_font_family)
```

**Реализация C:** [font_face.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-111)

Источник: [font_face.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-103) · [font_face.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:25434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25434) · [font_face.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-103)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_fc871ceb124df683"></a>
## `css_font_face_get_src`

Получить определенное местоположение источника из шрифта

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font_face` | `const: @css_font_face` | Шрифт-лицо |
| `index` | `uint32_t` | index разыскиваемого источника. |
| `src` | `const: @@css_font_face_src` | Элемент источника шрифта, выбранный индексом. † |

**Тип результата LMX:** `css_error`.

```c
css_error css_font_face_get_src ( const css_font_face * font_face , uint32_t index , const css_font_face_src * * src )
```

**Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

**Форма вызова [`css_font_face_get_src`](../document.lm2#L25489):**

```lm2
document\css\libcss\css_font_face_get_src(input_font_face input_index input_src)
```

**Реализация C:** [font_face.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-171)

Источник: [font_face.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-162) · [font_face.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:25478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25478) · [font_face.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-177)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_3972ad1227ba508b"></a>
## `css_font_face_src_format`

Получите format шрифта для источника Font-face.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @css_font_face_src` | Источник шрифта |

**Тип результата LMX:** `css_font_face_format`.

```c
css_font_face_format css_font_face_src_format ( const css_font_face_src * src )
```

**Результат:** format, если он указан

**Форма вызова [`css_font_face_src_format`](../document.lm2#L26089):**

```lm2
document\css\libcss\css_font_face_src_format(input_src)
```

**Реализация C:** [font_face.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-223)

Источник: [font_face.c:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-217) · [font_face.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:26082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26082)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_a9810ee4e1dd79d5"></a>
## `css_font_face_src_get_location`

Получите местоположение источника шрифта-face.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @css_font_face_src` | Один источник @font-face с именем локального шрифта или URL и сведениями о формате. † |
| `location` | `@@lwc_string` | Принимает место источника шрифта: URL или локальное имя шрифта согласно типу источника. † |

**Тип результата LMX:** `css_error`.

```c
css_error css_font_face_src_get_location ( const css_font_face_src * src , lwc_string * * location )
```

**Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

**Форма вызова [`css_font_face_src_get_location`](../document.lm2#L25473):**

```lm2
document\css\libcss\css_font_face_src_get_location(input_src input_location)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. type местоположения (локальный или URL) можно получить из css_font_face_src_location_type, а format шрифта (если указан) из css_font_face_src_format.

</details>

**Реализация C:** [font_face.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-194)

Источник: [font_face.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-182) · [font_face.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:25462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25462) · [font_face.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-182)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_b31beab700c08902"></a>
## `css_font_face_src_location_type`

Получите type местоположения для источника шрифта-face.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @css_font_face_src` | Источник шрифта |

**Тип результата LMX:** `css_font_face_location_type`.

```c
css_font_face_location_type css_font_face_src_location_type ( const css_font_face_src * src )
```

**Результат:** type местоположения

**Форма вызова [`css_font_face_src_location_type`](../document.lm2#L26100):**

```lm2
document\css\libcss\css_font_face_src_location_type(input_src)
```

**Реализация C:** [font_face.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-211)

Источник: [font_face.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-205) · [font_face.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:26093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26093)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_d727ee68b3b0352c"></a>
## `css_int_to_fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: int` | Числовое значение для преобразования в представление CSS с фиксированной точкой. † |

**Тип результата LMX:** `css_fixed`.

```c
static inline css_fixed css_int_to_fixed ( const int a )
```

**Нативный результат:** `css_fixed`.

**Форма вызова [`css_int_to_fixed`](../document.lm2#L24493):**

```lm2
document\css\libcss\css_int_to_fixed(input_a)
```

**Реализация в заголовке:** [fpmath.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:24488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24488)

Источник: [fpmath.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:24488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24488)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_1a90a59527bc0641"></a>
## `css_libcss_node_data_handler`

Обработка libcss_node_data при изменении/удалении DOM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handler` | `@css_select_handler` | Обработчик выбора vtable |
| `action` | `css_node_data_action` | type действия узла. |
| `pw` | `@` | Данные клиента |
| `node` | `@` | Узел DOM для получения данных |
| `clone_node` | `@` | Клонировать узел, или NULL |
| `libcss_node_data` | `@` | Данные узла (не NULL) |

**Тип результата LMX:** `css_error`.

```c
css_error css_libcss_node_data_handler ( css_select_handler * handler , css_node_data_action action , void * pw , void * node , void * clone_node , void * libcss_node_data )
```

**Результат:** CSS_OK в случае успеха или соответствующая ошибка в противном случае.

**Форма вызова [`css_libcss_node_data_handler`](../document.lm2#L25675):**

```lm2
document\css\libcss\css_libcss_node_data_handler(input_handler input_action input_pw input_node input_clone_node input_libcss_node_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

При удалении узла DOM, если он имеет libcss_node_data, вызовите действие CSS_NODE_DELETED, чтобы гарантировать отсутствие утечки libcss_node_data.
Не вызывает обработчик->set_libcss_node_data.

При изменении узла DOM, если узел имеет libcss_node_data, вызовите с помощью CSS_NODE_MODIFIED.  Это приведет к вызову handler->set_libcss_node_data для узла.

При изменении предков узла DOM, если узел имеет libcss_node_data, вызовите с помощью CSS_NODE_ANCESTORS_MODIFIED.  Это приведет к вызову handler->set_libcss_node_data для узла.

Если узел DOM с libcss_node_data клонирован, а его предки также являются клонами, вызовите CSS_NODE_CLONED.  Это приведет к вызову handler->set_libcss_node_data для узла клонирования.

Экспортированная function задокументирована в общедоступном заголовке select.h.

</details>

**Реализация C:** [select.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-184)

Источник: [select.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-183) · [select.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:25658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25658) · [select.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:25658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25658)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:198 (libcss: css_libcss_node_data_handler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:25658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25658)


<a id="method-capi_e27868817aafe0c4"></a>
## `css_multiply_fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `const: css_fixed` | Левый операнд с фиксированной точкой для умножения. † |
| `y` | `const: css_fixed` | Правый операнд с фиксированной точкой для умножения. † |

**Тип результата LMX:** `css_fixed`.

```c
static inline css_fixed css_multiply_fixed ( const css_fixed x , const css_fixed y )
```

**Нативный результат:** `css_fixed`.

**Форма вызова [`css_multiply_fixed`](../document.lm2#L24467):**

```lm2
document\css\libcss\css_multiply_fixed(input_x input_y)
```

**Реализация в заголовке:** [fpmath.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:24448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24448)

Источник: [fpmath.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:24448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24448)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_a6202453d30e45bb"></a>
## `css_round_fixed`

Округлите значение css_fixed до ближайшего целого числа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `css_fixed` | [in] Значение, которое необходимо округлить. |

**Тип результата LMX:** `css_fixed`.

```c
static inline css_fixed css_round_fixed ( css_fixed value )
```

**Результат:** Значение округляется до целого числа.

**Форма вызова [`css_round_fixed`](../document.lm2#L24587):**

```lm2
document\css\libcss\css_round_fixed(input_value)
```

<a id="worked-capi_a6202453d30e45bb"></a>
**Пример на LMX · `css_round_fixed`**

Соберём входные данные для `css_round_fixed` в одном описании метода.

```lm2
ReadCssRoundFixed:
    document\css\libcss\css_fixed: givenValue
    return: document\css\libcss\css_fixed
    run:
        return: document\css\libcss\css_round_fixed(givenValue)
```

При вызове `run` получим значение типа `css_fixed`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Значения в пределах 0.5 от F_MAX округляются в меньшую сторону, чтобы избежать переполнения.

</details>

**Реализация в заголовке:** [fpmath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:24580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24580)

Источник: [fpmath.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-157) · [Адаптер LMX: document.lm2:24580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24580) · [fpmath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:24580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24580)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_dc9481c01608de7d"></a>
## `css_select_ctx_append_sheet`

Добавить таблицу стилей в context выбора

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@css_select_ctx` | context для добавления |
| `sheet` | `const: @css_stylesheet` | Лист для добавления |
| `origin` | `css_origin` | Происхождение листа |
| `media` | `const: @char` | Медиа-string для таблицы стилей |

**Тип результата LMX:** `css_error`.

```c
css_error css_select_ctx_append_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet , css_origin origin , const char * media )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_ctx_append_sheet`](../document.lm2#L25585):**

```lm2
document\css\libcss\css_select_ctx_append_sheet(input_ctx input_sheet input_origin input_media)
```

**Реализация C:** [select.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-309)

Источник: [select.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-300) · [select.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:25572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25572)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:205 (libcss: css_select_ctx_append_sheet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:25572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25572)


<a id="method-capi_e44b4587256a2cb8"></a>
## `css_select_ctx_count_sheets`

Подсчитайте количество листов верхнего уровня в context выбора

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@css_select_ctx` | context для рассмотрения |
| `count` | `@uint32_t` | pointer на место для получения количества листов |

**Тип результата LMX:** `css_error`.

```c
css_error css_select_ctx_count_sheets ( css_select_ctx * ctx , uint32_t * count )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_ctx_count_sheets`](../document.lm2#L25637):**

```lm2
document\css\libcss\css_select_ctx_count_sheets(input_ctx input_count)
```

**Реализация C:** [select.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-428)

Источник: [select.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-421) · [select.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:25628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25628)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:214 (libcss: css_select_ctx_count_sheets)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:25628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25628)


<a id="method-capi_515eca50da17d0ac"></a>
## `css_select_ctx_create`

Создайте context выбора

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@@css_select_ctx` | pointer на местоположение для получения созданного context |

**Тип результата LMX:** `css_error`.

```c
css_error css_select_ctx_create ( css_select_ctx * * result )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_ctx_create`](../document.lm2#L26193):**

```lm2
document\css\libcss\css_select_ctx_create(input_result)
```

<a id="worked-capi_515eca50da17d0ac"></a>
**Пример на LMX · `css_select_ctx_create`**

Вызовем `css_select_ctx_create` один раз и сравним код с ожидаемым для этого случая.

```lm2
document\css\libcss\css_error: observed := document\css\libcss\css_select_ctx_create(givenResult)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [select.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-240)

Источник: [select.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-234) · [select.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:26186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26186)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:202 (libcss: css_select_ctx_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:26186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26186)


<a id="method-capi_162b0915aa5af4bf"></a>
## `css_select_ctx_destroy`

Уничтожить context выбора

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@css_select_ctx` | context, который нужно уничтожить |

**Тип результата LMX:** `css_error`.

```c
css_error css_select_ctx_destroy ( css_select_ctx * ctx )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_ctx_destroy`](../document.lm2#L26124):**

```lm2
document\css\libcss\css_select_ctx_destroy(input_ctx)
```

**Реализация C:** [select.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-276)

Источник: [select.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-270) · [select.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:26117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26117)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:203 (libcss: css_select_ctx_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:26117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26117)


<a id="method-capi_68e8cb54a596970c"></a>
## `css_select_ctx_get_sheet`

Получить лист из context выбора

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@css_select_ctx` | context для поиска |
| `index` | `uint32_t` | index в context для просмотра |
| `sheet` | `const: @@css_stylesheet` | pointer на место получения листа |

**Тип результата LMX:** `css_error`.

```c
css_error css_select_ctx_get_sheet ( css_select_ctx * ctx , uint32_t index , const css_stylesheet * * sheet )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_ctx_get_sheet`](../document.lm2#L25653):**

```lm2
document\css\libcss\css_select_ctx_get_sheet(input_ctx input_index input_sheet)
```

**Реализация C:** [select.c:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-446)

Источник: [select.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-438) · [select.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:25642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25642)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:215 (libcss: css_select_ctx_get_sheet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:25642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25642)


<a id="method-capi_af5f0b8f85d20410"></a>
## `css_select_ctx_insert_sheet`

Вставка таблицы стилей в context выбора

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@css_select_ctx` | context для вставки |
| `sheet` | `const: @css_stylesheet` | Лист для вставки |
| `index` | `uint32_t` | index в context для вставки листа |
| `origin` | `css_origin` | Происхождение листа |
| `media` | `const: @char` | Медиа-string для таблицы стилей |

**Тип результата LMX:** `css_error`.

```c
css_error css_select_ctx_insert_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet , uint32_t index , css_origin origin , const char * media )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_ctx_insert_sheet`](../document.lm2#L25605):**

```lm2
document\css\libcss\css_select_ctx_insert_sheet(input_ctx input_sheet input_index input_origin input_media)
```

**Реализация C:** [select.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-330)

Источник: [select.c:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-320) · [select.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:25590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25590)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:208 (libcss: css_select_ctx_insert_sheet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:25590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25590)


<a id="method-capi_273e3251e86975fa"></a>
## `css_select_ctx_remove_sheet`

Удаление листа из context выбора

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@css_select_ctx` | context, из которого нужно удалить |
| `sheet` | `const: @css_stylesheet` | Лист для удаления |

**Тип результата LMX:** `css_error`.

```c
css_error css_select_ctx_remove_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_ctx_remove_sheet`](../document.lm2#L25567):**

```lm2
document\css\libcss\css_select_ctx_remove_sheet(input_ctx input_sheet)
```

**Реализация C:** [select.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-394)

Источник: [select.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-387) · [select.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:25558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25558)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:211 (libcss: css_select_ctx_remove_sheet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:25558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25558)


<a id="method-capi_df18c02f84a02de1"></a>
## `css_select_default_style`

Получите стиль по умолчанию, например. для анонимного блока подразумеваемого элемента

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@css_select_ctx` | context выбора (используется, чтобы избежать повторного создания значения по умолчанию) |
| `handler` | `@css_select_handler` | Таблица диспетчеризации function-обработчиков |
| `pw` | `@` | Персональные данные, специфичные для клиента, для function обработчика |
| `style` | `@@css_computed_style` | pointer на местоположение для получения стиля по умолчанию |

**Тип результата LMX:** `css_error`.

```c
css_error css_select_default_style ( css_select_ctx * ctx , css_select_handler * handler , void * pw , css_computed_style * * style )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_default_style`](../document.lm2#L25623):**

```lm2
document\css\libcss\css_select_default_style(input_ctx input_handler input_pw input_style)
```

**Реализация C:** [select.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-507)

Источник: [select.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-498) · [select.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:25610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25610)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:218 (libcss: css_select_default_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:25610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25610)


<a id="method-capi_4d55caf1b0213847"></a>
## `css_select_font_faces`

Поиск context выбора для определенных гарнитур шрифтов

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@css_select_ctx` | context выбора |
| `media` | `const: @css_media` | Действующая в настоящее время медиа-спецификация |
| `unit_ctx` | `const: @css_unit_ctx` | Текущий context преобразования единиц. |
| `font_family` | `@lwc_string` | Семейство шрифтов для поиска |
| `result` | `@@css_select_font_faces_results` | pointer на местоположение для получения результата |

**Тип результата LMX:** `css_error`.

```c
css_error css_select_font_faces ( css_select_ctx * ctx , const css_media * media , const css_unit_ctx * unit_ctx , lwc_string * font_family , css_select_font_faces_results * * result )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_font_faces`](../document.lm2#L25553):**

```lm2
document\css\libcss\css_select_font_faces(input_ctx input_media input_unit_ctx input_font_family input_result)
```

**Реализация C:** [select.c:1567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1567)

Источник: [select.c:1557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1557) · [select.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-228) · [Адаптер LMX: document.lm2:25538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25538)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:228 (libcss: css_select_font_faces)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-228) · [Адаптер LMX: document.lm2:25538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25538)


<a id="method-capi_a40eaf1db7860b35"></a>
## `css_select_font_faces_results_destroy`

Уничтожить набор результатов шрифта

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `results` | `@css_select_font_faces_results` | Набор результатов для уничтожения |

**Тип результата LMX:** `css_error`.

```c
css_error css_select_font_faces_results_destroy ( css_select_font_faces_results * results )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_font_faces_results_destroy`](../document.lm2#L26136):**

```lm2
document\css\libcss\css_select_font_faces_results_destroy(input_results)
```

<a id="worked-capi_a40eaf1db7860b35"></a>
**Пример на LMX · `css_select_font_faces_results_destroy`**

Вызовем `css_select_font_faces_results_destroy` один раз и сравним код с ожидаемым для этого случая.

```lm2
document\css\libcss\css_error: observed := document\css\libcss\css_select_font_faces_results_destroy(results)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [select.c:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1676)

Источник: [select.c:1670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1670) · [select.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:26129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26129)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:233 (libcss: css_select_font_faces_results_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:26129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26129)


<a id="method-capi_8d24c22db59b6570"></a>
## `css_select_results_destroy`

Уничтожить набор результатов выбора

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `results` | `@css_select_results` | Набор результатов для уничтожения |

**Тип результата LMX:** `css_error`.

```c
css_error css_select_results_destroy ( css_select_results * results )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_results_destroy`](../document.lm2#L26148):**

```lm2
document\css\libcss\css_select_results_destroy(input_results)
```

**Реализация C:** [select.c:1540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1540)

Источник: [select.c:1534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1534) · [select.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-226) · [Адаптер LMX: document.lm2:26141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26141)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:226 (libcss: css_select_results_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-226) · [Адаптер LMX: document.lm2:26141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26141)


<a id="method-capi_0675c075dbb701ff"></a>
## `css_select_style`

Выберите стиль для данного узла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@css_select_ctx` | context выбора для использования |
| `node` | `@` | Узел для выбора стиля |
| `unit_ctx` | `const: @css_unit_ctx` | context для преобразования единиц длины. |
| `media` | `const: @css_media` | Текущая активная спецификация носителя |
| `inline_style` | `const: @css_stylesheet` | Соответствующий встроенный стиль для узла или NULL. |
| `handler` | `@css_select_handler` | Таблица диспетчеризации function-обработчиков |
| `pw` | `@` | Персональные данные, специфичные для клиента, для function обработчика |
| `result` | `@@css_select_results` | pointer на местоположение для получения набора результатов |

**Тип результата LMX:** `css_error`.

```c
css_error css_select_style ( css_select_ctx * ctx , void * node , const css_unit_ctx * unit_ctx , const css_media * media , const css_stylesheet * inline_style , css_select_handler * handler , void * pw , css_select_results * * result )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

При вычислении стиля не делается никаких ссылок на стиль родительского узла. Таким образом, полученный вычисленный стиль не готов к немедленному использованию, поскольку некоторые свойства могут быть помечены как унаследованные.
Используйте css_computed_style_compose(), чтобы получить полностью вычисленный стиль.

Этот двухэтапный подход к вычислению стиля позволяет клиенту сохранять частично вычисленный стиль и эффективно обновлять полностью вычисленный стиль узла при изменении макета.

**Форма вызова [`css_select_style`](../document.lm2#L25533):**

```lm2
document\css\libcss\css_select_style(input_ctx input_node input_unit_ctx input_media input_inline_style input_handler input_pw input_result)
```

**Реализация C:** [select.c:1255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1255)

Источник: [select.c:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1233) · [select.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:25508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25508)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:221 (libcss: css_select_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:25508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25508)


<a id="method-capi_c524fac499dafeeb"></a>
## `css_stylesheet_append_data`

Добавить исходные данные в таблицу стилей

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@css_stylesheet` | Таблица стилей, в которую добавляются данные |
| `data` | `const: @uint8_t` | pointer на данные для добавления |
| `len` | `size_t` | Длина добавляемых данных в byte |

**Тип результата LMX:** `css_error`.

```c
css_error css_stylesheet_append_data ( css_stylesheet * sheet , const uint8_t * data , size_t len )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_append_data`](../document.lm2#L25718):**

```lm2
document\css\libcss\css_stylesheet_append_data(input_sheet input_data input_len)
```

**Реализация C:** [stylesheet.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-314)

Источник: [stylesheet.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-306) · [stylesheet.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:25707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25707)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:142 (libcss: css_stylesheet_append_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:25707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25707)

<a id="scenario-more_data_css_stylesheet"></a>
**Загрузить таблицу стилей и включить её в каскад**

Разберём правило CSS для цвета и размера заголовка. Контекст выбора хранит таблицы, участвующие в каскаде — порядке применения правил к элементам.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/netsurf_extra_libcss.lm2"

CssStylesheet:
    return: int
    run:
        []char: text := "h1 { color: red; font-size: 20px; }\0"
        CssNative\Parameters: options
        Standard\memset(@options, 0, sizeof(options))
        @document\css\libcss\css_stylesheet: sheet
        @document\css\libcss\css_select_ctx: context
        size_t: before
        size_t: after
        uint32_t: count
        options\params_version := CssNative\CSS_STYLESHEET_PARAMS_VERSION_1()
        options\level := CssNative\CSS_LEVEL_21()
        options\charset := "UTF-8"
        options\url := "fixture.css"
        options\resolve := CssNative\resolveUrlCallback()
        Standard\assert(document\css\css_stylesheet_create(@options, @sheet) = CssNative\CSS_OK())
        Standard\assert(document\css\css_stylesheet_size(sheet, @before) = CssNative\CSS_OK())
        document\css\libcss\css_error: status := document\css\css_stylesheet_append_data(sheet, (cast: (const: @uint8_t) @text[0]), Standard\strlen(@text[0]))
        Standard\assert(status = CssNative\CSS_OK() || status = CssNative\CSS_NEEDDATA())
        Standard\assert(document\css\css_stylesheet_data_done(sheet) = CssNative\CSS_OK())
        Standard\assert(document\css\css_stylesheet_size(sheet, @after) = CssNative\CSS_OK() && after > before)
        Standard\assert(document\css\css_select_ctx_create(@context) = CssNative\CSS_OK())
        Standard\assert(document\css\css_select_ctx_append_sheet(context, sheet, CssNative\CSS_ORIGIN_AUTHOR(), 0) = CssNative\CSS_OK())
        Standard\assert(document\css\css_select_ctx_count_sheets(context, @count) = CssNative\CSS_OK() && count = 1)
        Standard\assert(document\css\css_select_ctx_remove_sheet(context, sheet) = CssNative\CSS_OK())
        Standard\assert(document\css\css_select_ctx_count_sheets(context, @count) = CssNative\CSS_OK() && count = 0)
        Standard\assert(document\css\css_select_ctx_destroy(context) = CssNative\CSS_OK())
        Standard\assert(document\css\css_stylesheet_destroy(sheet) = CssNative\CSS_OK())
        Standard\puts("CSS rule parsed; cascade sheet count: 1 -> 0")
        return: 0
```

После разбора таблица занимает больше памяти; добавление и удаление меняют число таблиц в контексте с нуля на один и обратно. Контекст освобождаем до самой таблицы.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_css_stylesheet.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_css_stylesheet.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_8d68065ab8641ff8"></a>
## `css_stylesheet_create`

Создать таблицу стилей

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `params` | `const: @css_stylesheet_params` | parameter таблицы стилей |
| `stylesheet` | `@@css_stylesheet` | pointer на место для получения таблицы стилей |

**Тип результата LMX:** `css_error`.

```c
css_error css_stylesheet_create ( const css_stylesheet_params * params , css_stylesheet * * stylesheet )
```

**Результат:** CSS_OK при успехе, CSS_BADPARM при неверных parameter, CSS_NOMEM при нехватке memory

**Форма вызова [`css_stylesheet_create`](../document.lm2#L25503):**

```lm2
document\css\libcss\css_stylesheet_create(input_params input_stylesheet)
```

**Реализация C:** [stylesheet.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-128)

Источник: [stylesheet.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-119) · [stylesheet.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:25494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25494)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:138 (libcss: css_stylesheet_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:25494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25494)


<a id="method-capi_2b5b28013e80c753"></a>
## `css_stylesheet_data_done`

Пометить, что были просмотрены последние данные таблицы стилей

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@css_stylesheet` | Таблица стилей, о которой идет речь |

**Тип результата LMX:** `css_error`.

```c
css_error css_stylesheet_data_done ( css_stylesheet * sheet )
```

**Результат:** CSS_OK в случае успеха, CSS_IMPORTS_PENDING, если ожидается импорт, в противном случае соответствующая ошибка

**Форма вызова [`css_stylesheet_data_done`](../document.lm2#L26174):**

```lm2
document\css\libcss\css_stylesheet_data_done(input_sheet)
```

**Реализация C:** [stylesheet.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-334)

Источник: [stylesheet.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-326) · [stylesheet.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:26167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26167)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:144 (libcss: css_stylesheet_data_done)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:26167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26167)


<a id="method-capi_ea5c46202801267a"></a>
## `css_stylesheet_destroy`

Уничтожить таблицу стилей

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@css_stylesheet` | Таблица стилей, которую нужно уничтожить |

**Тип результата LMX:** `css_error`.

```c
css_error css_stylesheet_destroy ( css_stylesheet * sheet )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_destroy`](../document.lm2#L26181):**

```lm2
document\css\libcss\css_stylesheet_destroy(input_sheet)
```

**Реализация C:** [stylesheet.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-255)

Источник: [stylesheet.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-249) · [stylesheet.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:26167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26167)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:140 (libcss: css_stylesheet_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:26167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26167)


<a id="method-capi_5dd3193ae10b4656"></a>
## `css_stylesheet_get_disabled`

Получить отключенный статус таблицы стилей

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@css_stylesheet` | Таблица стилей, которую следует учитывать |
| `disabled` | `@native_bool` | pointer на местоположение для получения отключенного состояния |

**Тип результата LMX:** `css_error`.

```c
css_error css_stylesheet_get_disabled ( css_stylesheet * sheet , bool * disabled )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_get_disabled`](../document.lm2#L25773):**

```lm2
document\css\libcss\css_stylesheet_get_disabled(input_sheet input_disabled)
```

**Реализация C:** [stylesheet.c:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-557)

Источник: [stylesheet.c:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-550) · [stylesheet.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:25764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25764)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:158 (libcss: css_stylesheet_get_disabled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:25764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25764)


<a id="method-capi_9715894bede9ee21"></a>
## `css_stylesheet_get_language_level`

Получить уровень языка таблицы стилей

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@css_stylesheet` | Таблица стилей для получения уровня языка |
| `level` | `@css_language_level` | pointer местоположения для получения уровня языка |

**Тип результата LMX:** `css_error`.

```c
css_error css_stylesheet_get_language_level ( css_stylesheet * sheet , css_language_level * level )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_get_language_level`](../document.lm2#L25746):**

```lm2
document\css\libcss\css_stylesheet_get_language_level(input_sheet input_level)
```

**Реализация C:** [stylesheet.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-470)

Источник: [stylesheet.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-463) · [stylesheet.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:25737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25737)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:151 (libcss: css_stylesheet_get_language_level)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:25737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25737)


<a id="method-capi_48c7077751189a02"></a>
## `css_stylesheet_get_title`

Получить заголовок, связанный с таблицей стилей

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@css_stylesheet` | Таблица стилей, из которой нужно получить заголовок |
| `title` | `const: @@char` | pointer на местоположение, чтобы получить pointer на заголовок |

**Тип результата LMX:** `css_error`.

```c
css_error css_stylesheet_get_title ( css_stylesheet * sheet , const char * * title )
```

**Результат:** CSS_Ok в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_get_title`](../document.lm2#L25689):**

```lm2
document\css\libcss\css_stylesheet_get_title(input_sheet input_title)
```

**Реализация C:** [stylesheet.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-505)

Источник: [stylesheet.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-498) · [stylesheet.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:25680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25680)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:154 (libcss: css_stylesheet_get_title)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:25680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25680)


<a id="method-capi_dcd5aaa34bbe30e6"></a>
## `css_stylesheet_get_url`

Получите URL, связанный с таблицей стилей.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@css_stylesheet` | Таблица стилей для получения URL из |
| `url` | `const: @@char` | pointer на местоположение для получения pointer на URL |

**Тип результата LMX:** `css_error`.

```c
css_error css_stylesheet_get_url ( css_stylesheet * sheet , const char * * url )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_get_url`](../document.lm2#L25702):**

```lm2
document\css\libcss\css_stylesheet_get_url(input_sheet input_url)
```

**Реализация C:** [stylesheet.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-488)

Источник: [stylesheet.c:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-481) · [stylesheet.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:25693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25693)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:153 (libcss: css_stylesheet_get_url)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:25693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25693)


<a id="method-capi_bfa6e43f326a21d8"></a>
## `css_stylesheet_next_pending_import`

Получить следующий ожидающий импорт для родительской таблицы стилей.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parent` | `@css_stylesheet` | Родительская таблица стилей |
| `url` | `@@lwc_string` | pointer на object, который будет заполнен деталями URL импортированной таблицы стилей (возможно, относительной). |

**Тип результата LMX:** `css_error`.

```c
css_error css_stylesheet_next_pending_import ( css_stylesheet * parent , lwc_string * * url )
```

**Результат:** CSS_OK в случае успеха, CSS_INVALID, если не осталось ожидающих импорта

Клиент должен разрешить абсолютный URL импортированной таблицы стилей, используя родительский URL в качестве основы. Затем он должен получить импортированную таблицу стилей и полностью проанализировать ее, включая выборку любых таблиц стилей, которые он может импортировать. Полученный лист затем необходимо зарегистрировать у родителя с помощью css_stylesheet_register_import().

Затем клиент должен снова вызвать эту function, чтобы определить, есть ли дальнейшие импорты для родительской таблицы стилей, и, если да, обработать их, как описано выше.

Если клиент не может получить импортированную таблицу стилей, он должен зарегистрировать на ее месте пустую таблицу стилей с родительским элементом.

**Форма вызова [`css_stylesheet_next_pending_import`](../document.lm2#L25807):**

```lm2
document\css\libcss\css_stylesheet_next_pending_import(input_parent input_url)
```

**Реализация C:** [stylesheet.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-400)

Источник: [stylesheet.c:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-378) · [stylesheet.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:25791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25791)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:146 (libcss: css_stylesheet_next_pending_import)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:25791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25791)


<a id="method-capi_e9f2366b60474298"></a>
## `css_stylesheet_quirks_allowed`

Определите, разрешен ли необычный синтаксический анализ в таблице стилей.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@css_stylesheet` | Таблица стилей, которую следует учитывать |
| `allowed` | `@native_bool` | Принимает признак разрешённого для таблицы стилей разбора в режиме совместимости quirks. † |

**Тип результата LMX:** `css_error`.

```c
css_error css_stylesheet_quirks_allowed ( css_stylesheet * sheet , bool * allowed )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_quirks_allowed`](../document.lm2#L25760):**

```lm2
document\css\libcss\css_stylesheet_quirks_allowed(input_sheet input_allowed)
```

**Реализация C:** [stylesheet.c:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-522)

Источник: [stylesheet.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-515) · [stylesheet.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-155) · [Адаптер LMX: document.lm2:25751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25751) · [stylesheet.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-515)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:155 (libcss: css_stylesheet_quirks_allowed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-155) · [Адаптер LMX: document.lm2:25751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25751)


<a id="method-capi_2b5c74fa3e4286fb"></a>
## `css_stylesheet_register_import`

Зарегистрируйте импортированную таблицу стилей с ее родителем

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parent` | `@css_stylesheet` | Родительская таблица стилей |
| `child` | `@css_stylesheet` | Импортированный лист |

**Тип результата LMX:** `css_error`.

```c
css_error css_stylesheet_register_import ( css_stylesheet * parent , css_stylesheet * child )
```

**Результат:** CSS_OK в случае успеха, CSS_INVALID, если нет незавершенных импортов, в противном случае соответствующая ошибка.

Право собственности на импортированную таблицу стилей сохраняется за клиентом.

**Форма вызова [`css_stylesheet_register_import`](../document.lm2#L26163):**

```lm2
document\css\libcss\css_stylesheet_register_import(input_parent input_child)
```

**Реализация C:** [stylesheet.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-437)

Источник: [stylesheet.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-426) · [stylesheet.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:26153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26153)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:148 (libcss: css_stylesheet_register_import)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:26153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26153)


<a id="method-capi_9c46cefc8d04c715"></a>
## `css_stylesheet_set_disabled`

Установить отключенное состояние таблицы стилей

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@css_stylesheet` | Таблица стилей, которую нужно изменить |
| `disabled` | `native_bool` | Новое отключенное состояние |

**Тип результата LMX:** `css_error`.

```c
css_error css_stylesheet_set_disabled ( css_stylesheet * sheet , bool disabled )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_set_disabled`](../document.lm2#L25732):**

```lm2
document\css\libcss\css_stylesheet_set_disabled(input_sheet input_disabled)
```

**Реализация C:** [stylesheet.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-574)

Источник: [stylesheet.c:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-567) · [stylesheet.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:25723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25723)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:159 (libcss: css_stylesheet_set_disabled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:25723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25723)


<a id="method-capi_722bc72dad943bde"></a>
## `css_stylesheet_size`

Определить резидентный размер таблицы стилей в memory

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@css_stylesheet` | Лист для рассмотрения |
| `size` | `@size_t` | pointer на местоположение для получения количества byte |

**Тип результата LMX:** `css_error`.

```c
css_error css_stylesheet_size ( css_stylesheet * sheet , size_t * size )
```

**Результат:** CSS_OK об успехе.

**Форма вызова [`css_stylesheet_size`](../document.lm2#L25821):**

```lm2
document\css\libcss\css_stylesheet_size(input_sheet input_size)
```

<a id="worked-capi_722bc72dad943bde"></a>
**Пример на LMX · `css_stylesheet_size`**

Вызовем `css_stylesheet_size` один раз и сравним код с ожидаемым для этого случая.

```lm2
document\css\libcss\css_error: observed := document\css\libcss\css_stylesheet_size(sheet size)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Возвращаемый размер не будет включать размер встроенных string или импортированных таблиц стилей.

</details>

**Реализация C:** [stylesheet.c:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-596)

Источник: [stylesheet.c:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-586) · [stylesheet.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:25812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25812)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:161 (libcss: css_stylesheet_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:25812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25812)


<a id="method-capi_8643f22bc690e4db"></a>
## `css_stylesheet_used_quirks`

Определите, использовался ли необычный синтаксический анализ в таблице стилей.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@css_stylesheet` | Таблица стилей, которую следует учитывать |
| `quirks` | `@native_bool` | pointer на местоположение, чтобы получить необычность |

**Тип результата LMX:** `css_error`.

```c
css_error css_stylesheet_used_quirks ( css_stylesheet * sheet , bool * quirks )
```

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_used_quirks`](../document.lm2#L25786):**

```lm2
document\css\libcss\css_stylesheet_used_quirks(input_sheet input_quirks)
```

**Реализация C:** [stylesheet.c:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-540)

Источник: [stylesheet.c:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-533) · [stylesheet.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:25777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25777)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:156 (libcss: css_stylesheet_used_quirks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:25777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25777)


<a id="method-capi_85192469cad7a517"></a>
## `css_subtract_fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `const: css_fixed` | Левый операнд с фиксированной точкой для вычитания. † |
| `y` | `const: css_fixed` | Правый операнд с фиксированной точкой для вычитания. † |

**Тип результата LMX:** `css_fixed`.

```c
static inline css_fixed css_subtract_fixed ( const css_fixed x , const css_fixed y )
```

**Нативный результат:** `css_fixed`.

**Форма вызова [`css_subtract_fixed`](../document.lm2#L24473):**

```lm2
document\css\libcss\css_subtract_fixed(input_x input_y)
```

**Реализация в заголовке:** [fpmath.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:24448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24448)

Источник: [fpmath.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:24448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24448)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_d0b443b616874540"></a>
## `css_unit_css2device_px`

Преобразование пикселей CSS в физические пиксели.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `css_pixels` | `const: css_fixed` | [in] Длина в CSS-пикселях. |
| `device_dpi` | `const: css_fixed` | [in] Устройство точек на дюйм. |

**Тип результата LMX:** `css_fixed`.

```c
static inline css_fixed css_unit_css2device_px ( const css_fixed css_pixels , const css_fixed device_dpi )
```

**Результат:** Длина в пикселях устройства.

**Форма вызова [`css_unit_css2device_px`](../document.lm2#L24431):**

```lm2
document\css\libcss\css_unit_css2device_px(input_css_pixels input_device_dpi)
```

**Реализация в заголовке:** [unit.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:24422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24422)

Источник: [unit.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:24422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24422) · [unit.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:24422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24422)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_c3a1d57d79f9b47b"></a>
## `css_unit_device2css_px`

Преобразуйте пиксели устройства в пиксели CSS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `device_pixels` | `const: css_fixed` | [in] Длина в физических пикселях. |
| `device_dpi` | `const: css_fixed` | [in] Устройство точек на дюйм. |

**Тип результата LMX:** `css_fixed`.

```c
static inline css_fixed css_unit_device2css_px ( const css_fixed device_pixels , const css_fixed device_dpi )
```

**Результат:** Длина в CSS-пикселях.

**Форма вызова [`css_unit_device2css_px`](../document.lm2#L24444):**

```lm2
document\css\libcss\css_unit_device2css_px(input_device_pixels input_device_dpi)
```

**Реализация в заголовке:** [unit.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:24435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24435)

Источник: [unit.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:24435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24435) · [unit.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:24435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24435)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_f95ceeafdd355ee3"></a>
## `css_unit_font_size_len2pt`

Преобразуйте длину в точки (pt).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | [in] Стиль для выполнения преобразования или NULL. |
| `ctx` | `const: @css_unit_ctx` | [in] context преобразования единиц длины. |
| `length` | `const: css_fixed` | [in] Длина для преобразования. |
| `unit` | `const: css_unit` | [in] Текущая единица длины. |

**Тип результата LMX:** `css_fixed`.

```c
css_fixed css_unit_font_size_len2pt ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )
```

**Результат:** Длина в пунктах.

**Форма вызова [`css_unit_font_size_len2pt`](../document.lm2#L24827):**

```lm2
document\css\libcss\css_unit_font_size_len2pt(input_style input_ctx input_length input_unit)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Экспортированная function, описанная в libcss/unit.h.

</details>

**Реализация C:** [unit.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-119)

Источник: [unit.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-118) · [unit.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:24814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24814) · [unit.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:24814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24814)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_e74ac8ef874528e5"></a>
## `css_unit_len2css_px`

Преобразуйте длину в пиксели CSS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | [in] Стиль для выполнения преобразования или NULL. |
| `ctx` | `const: @css_unit_ctx` | [in] context преобразования единиц длины. |
| `length` | `const: css_fixed` | [in] Длина для преобразования. |
| `unit` | `const: css_unit` | [in] Текущая единица длины. |

**Тип результата LMX:** `css_fixed`.

```c
css_fixed css_unit_len2css_px ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )
```

**Результат:** Длина в пикселях CSS.

**Форма вызова [`css_unit_len2css_px`](../document.lm2#L24837):**

```lm2
document\css\libcss\css_unit_len2css_px(input_style input_ctx input_length input_unit)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Экспортированная function, описанная в libcss/unit.h.

</details>

**Реализация C:** [unit.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-338)

Источник: [unit.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-337) · [unit.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-121) · [Адаптер LMX: document.lm2:24814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24814) · [unit.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:24814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24814)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_56f39ee9b76e6ffc"></a>
## `css_unit_len2device_px`

Преобразуйте длину в пиксели устройства.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @css_computed_style` | [in] Стиль для выполнения преобразования или NULL. |
| `ctx` | `const: @css_unit_ctx` | [in] context преобразования единиц длины. |
| `length` | `const: css_fixed` | [in] Длина для преобразования. |
| `unit` | `const: css_unit` | [in] Текущая единица длины. |

**Тип результата LMX:** `css_fixed`.

```c
css_fixed css_unit_len2device_px ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )
```

**Результат:** Длина в пикселях устройства.

**Форма вызова [`css_unit_len2device_px`](../document.lm2#L24847):**

```lm2
document\css\libcss\css_unit_len2device_px(input_style input_ctx input_length input_unit)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Экспортированная function, описанная в libcss/unit.h.

</details>

**Реализация C:** [unit.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-358)

Источник: [unit.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-357) · [unit.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:24814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24814) · [unit.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:24814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24814)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)
