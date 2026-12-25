# netsurf_extra:libcss — справка по методам

Закреплённая версия исходников: `0.9.2`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `css_int_to_fixed`

Для расчёта размеров в CSS запишем число 2 в формате с десятью двоичными разрядами после запятой.

```lm2
FixedCssValue:
    return: document.css\libcss\css_fixed
    run:
        const: whole :int 2
        return: document.css\libcss\css_int_to_fixed(whole)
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

**Форма вызова [`css_add_fixed`](../document.lm2#L24364):**

```lm2
document.css\libcss\css_add_fixed(input_x input_y)
```

**Реализация в заголовке:** [fpmath.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-29) · [LMX adapter: document.lm2:24358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24358)

Источник: [fpmath.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-29) · [LMX adapter: document.lm2:24358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24358)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_align_content`](../document.lm2#L25496):**

```lm2
document.css\libcss\css_computed_align_content(input_style)
```

**Реализация C:** [computed.c:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1200)

Источник: [computed.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-496) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_align_items`](../document.lm2#L25501):**

```lm2
document.css\libcss\css_computed_align_items(input_style)
```

**Реализация C:** [computed.c:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1205)

Источник: [computed.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-499) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_align_self`](../document.lm2#L25506):**

```lm2
document.css\libcss\css_computed_align_self(input_style)
```

**Реализация C:** [computed.c:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1210)

Источник: [computed.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-502) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_background_attachment`](../document.lm2#L25511):**

```lm2
document.css\libcss\css_computed_background_attachment(input_style)
```

**Реализация C:** [computed.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-724)

Источник: [computed.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-262) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_background_color`](../document.lm2#L24545):**

```lm2
document.css\libcss\css_computed_background_color(input_style input_color)
```

**Реализация C:** [computed.c:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-688)

Источник: [computed.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-238) · [LMX adapter: document.lm2:24538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24538)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_background_image`](../document.lm2#L25056):**

```lm2
document.css\libcss\css_computed_background_image(input_style input_url)
```

**Реализация C:** [computed.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-448)

Источник: [computed.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-179) · [LMX adapter: document.lm2:25049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25049)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_background_position`](../document.lm2#L24944):**

```lm2
document.css\libcss\css_computed_background_position(input_style input_hlength input_hunit input_vlength input_vunit)
```

**Реализация C:** [computed.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-965)

Источник: [computed.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-380) · [LMX adapter: document.lm2:24929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24929)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_background_repeat`](../document.lm2#L25516):**

```lm2
document.css\libcss\css_computed_background_repeat(input_style)
```

**Реализация C:** [computed.c:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-882)

Источник: [computed.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-327) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_border_bottom_color`](../document.lm2#L24551):**

```lm2
document.css\libcss\css_computed_border_bottom_color(input_style input_color)
```

**Реализация C:** [computed.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-659)

Источник: [computed.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-219) · [LMX adapter: document.lm2:24538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24538)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_border_bottom_style`](../document.lm2#L25521):**

```lm2
document.css\libcss\css_computed_border_bottom_style(input_style)
```

**Реализация C:** [computed.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1123)

Источник: [computed.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-449) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_border_bottom_width`](../document.lm2#L24665):**

```lm2
document.css\libcss\css_computed_border_bottom_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-436)

Источник: [computed.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-171) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_border_collapse`](../document.lm2#L25526):**

```lm2
document.css\libcss\css_computed_border_collapse(input_style)
```

**Реализация C:** [computed.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-729)

Источник: [computed.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-265) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_border_left_color`](../document.lm2#L24557):**

```lm2
document.css\libcss\css_computed_border_left_color(input_style input_color)
```

**Реализация C:** [computed.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-665)

Источник: [computed.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-223) · [LMX adapter: document.lm2:24538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24538)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_border_left_style`](../document.lm2#L25531):**

```lm2
document.css\libcss\css_computed_border_left_style(input_style)
```

**Реализация C:** [computed.c:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1128)

Источник: [computed.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-452) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_border_left_width`](../document.lm2#L24673):**

```lm2
document.css\libcss\css_computed_border_left_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-442)

Источник: [computed.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-175) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_border_right_color`](../document.lm2#L24563):**

```lm2
document.css\libcss\css_computed_border_right_color(input_style input_color)
```

**Реализация C:** [computed.c:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-653)

Источник: [computed.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-215) · [LMX adapter: document.lm2:24538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24538)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_border_right_style`](../document.lm2#L25536):**

```lm2
document.css\libcss\css_computed_border_right_style(input_style)
```

**Реализация C:** [computed.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1118)

Источник: [computed.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-446) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_border_right_width`](../document.lm2#L24681):**

```lm2
document.css\libcss\css_computed_border_right_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-430)

Источник: [computed.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-167) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_border_spacing`](../document.lm2#L24955):**

```lm2
document.css\libcss\css_computed_border_spacing(input_style input_hlength input_hunit input_vlength input_vunit)
```

**Реализация C:** [computed.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-364)

Источник: [computed.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-126) · [LMX adapter: document.lm2:24929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24929)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_border_top_color`](../document.lm2#L24569):**

```lm2
document.css\libcss\css_computed_border_top_color(input_style input_color)
```

**Реализация C:** [computed.c:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-647)

Источник: [computed.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-211) · [LMX adapter: document.lm2:24538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24538)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_border_top_style`](../document.lm2#L25541):**

```lm2
document.css\libcss\css_computed_border_top_style(input_style)
```

**Реализация C:** [computed.c:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1113)

Источник: [computed.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-443) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_border_top_width`](../document.lm2#L24689):**

```lm2
document.css\libcss\css_computed_border_top_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-424)

Источник: [computed.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-163) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_bottom`](../document.lm2#L24696):**

```lm2
document.css\libcss\css_computed_bottom(input_style input_length input_unit)
```

**Реализация C:** [computed.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-560)

Источник: [computed.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-203) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_box_sizing`](../document.lm2#L25546):**

```lm2
document.css\libcss\css_computed_box_sizing(input_style)
```

**Реализация C:** [computed.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-671)

Источник: [computed.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-227) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_break_after`](../document.lm2#L25551):**

```lm2
document.css\libcss\css_computed_break_after(input_style)
```

**Реализация C:** [computed.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-972)

Источник: [computed.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-385) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_break_before`](../document.lm2#L25556):**

```lm2
document.css\libcss\css_computed_break_before(input_style)
```

**Реализация C:** [computed.c:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-977)

Источник: [computed.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-388) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_break_inside`](../document.lm2#L25561):**

```lm2
document.css\libcss\css_computed_break_inside(input_style)
```

**Реализация C:** [computed.c:982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-982)

Источник: [computed.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-391) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_caption_side`](../document.lm2#L25566):**

```lm2
document.css\libcss\css_computed_caption_side(input_style)
```

**Реализация C:** [computed.c:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-734)

Источник: [computed.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-268) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_clear`](../document.lm2#L25571):**

```lm2
document.css\libcss\css_computed_clear(input_style)
```

**Реализация C:** [computed.c:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-887)

Источник: [computed.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-330) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_clip`](../document.lm2#L24599):**

```lm2
document.css\libcss\css_computed_clip(input_style input_rect)
```

**Реализация C:** [computed.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-400)

Источник: [computed.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-147) · [LMX adapter: document.lm2:24592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24592)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_color`](../document.lm2#L24575):**

```lm2
document.css\libcss\css_computed_color(input_style input_color)
```

**Реализация C:** [computed.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-454)

Источник: [computed.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-183) · [LMX adapter: document.lm2:24538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24538)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_column_count`](../document.lm2#L24967):**

```lm2
document.css\libcss\css_computed_column_count(input_style input_column_count)
```

**Реализация C:** [computed.c:987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-987)

Источник: [computed.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-394) · [LMX adapter: document.lm2:24960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24960)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_column_fill`](../document.lm2#L25576):**

```lm2
document.css\libcss\css_computed_column_fill(input_style)
```

**Реализация C:** [computed.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-993)

Источник: [computed.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-398) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_column_gap`](../document.lm2#L24704):**

```lm2
document.css\libcss\css_computed_column_gap(input_style input_length input_unit)
```

**Реализация C:** [computed.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-998)

Источник: [computed.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-401) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_column_rule_color`](../document.lm2#L24581):**

```lm2
document.css\libcss\css_computed_column_rule_color(input_style input_color)
```

**Реализация C:** [computed.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1010)

Источник: [computed.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-405) · [LMX adapter: document.lm2:24538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24538)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_column_rule_style`](../document.lm2#L25581):**

```lm2
document.css\libcss\css_computed_column_rule_style(input_style)
```

**Реализация C:** [computed.c:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1022)

Источник: [computed.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-409) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_column_rule_width`](../document.lm2#L24712):**

```lm2
document.css\libcss\css_computed_column_rule_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1027)

Источник: [computed.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-412) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_column_span`](../document.lm2#L25586):**

```lm2
document.css\libcss\css_computed_column_span(input_style)
```

**Реализация C:** [computed.c:1041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1041)

Источник: [computed.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-416) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_column_width`](../document.lm2#L24720):**

```lm2
document.css\libcss\css_computed_column_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1046)

Источник: [computed.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-419) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_content`](../document.lm2#L25024):**

```lm2
document.css\libcss\css_computed_content(input_style input_content)
```

**Реализация C:** [computed.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-406)

Источник: [computed.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-151) · [LMX adapter: document.lm2:25016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25016)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_counter_increment`](../document.lm2#L25037):**

```lm2
document.css\libcss\css_computed_counter_increment(input_style input_counters)
```

**Реализация C:** [computed.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-382)

Источник: [computed.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-135) · [LMX adapter: document.lm2:25029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25029)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_counter_reset`](../document.lm2#L25044):**

```lm2
document.css\libcss\css_computed_counter_reset(input_style input_counters)
```

**Реализация C:** [computed.c:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-388)

Источник: [computed.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-139) · [LMX adapter: document.lm2:25029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25029)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_cursor`](../document.lm2#L25097):**

```lm2
document.css\libcss\css_computed_cursor(input_style input_urls)
```

**Реализация C:** [computed.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-394)

Источник: [computed.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-143) · [LMX adapter: document.lm2:25090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25090)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_direction`](../document.lm2#L25591):**

```lm2
document.css\libcss\css_computed_direction(input_style)
```

**Реализация C:** [computed.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-739)

Источник: [computed.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-271) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_display`](../document.lm2#L24477):**

```lm2
document.css\libcss\css_computed_display(input_style input_root)
```

**Реализация C:** [computed.c:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1052)

Источник: [computed.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-427) · [LMX adapter: document.lm2:24470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24470)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_display_static`](../document.lm2#L25596):**

```lm2
document.css\libcss\css_computed_display_static(input_style)
```

**Реализация C:** [computed.c:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1092)

Источник: [computed.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-430) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_empty_cells`](../document.lm2#L25601):**

```lm2
document.css\libcss\css_computed_empty_cells(input_style)
```

**Реализация C:** [computed.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-821)

Источник: [computed.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-307) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_fill_opacity`](../document.lm2#L24611):**

```lm2
document.css\libcss\css_computed_fill_opacity(input_style input_fill_opacity)
```

**Реализация C:** [computed.c:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-937)

Источник: [computed.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-362) · [LMX adapter: document.lm2:24604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24604)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_flex_basis`](../document.lm2#L24728):**

```lm2
document.css\libcss\css_computed_flex_basis(input_style input_length input_unit)
```

**Реализация C:** [computed.c:1215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1215)

Источник: [computed.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-505) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_flex_direction`](../document.lm2#L25606):**

```lm2
document.css\libcss\css_computed_flex_direction(input_style)
```

**Реализация C:** [computed.c:1221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1221)

Источник: [computed.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-510) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_flex_grow`](../document.lm2#L24622):**

```lm2
document.css\libcss\css_computed_flex_grow(input_style input_number)
```

**Реализация C:** [computed.c:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1226)

Источник: [computed.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-513) · [LMX adapter: document.lm2:24615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24615)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_flex_shrink`](../document.lm2#L24628):**

```lm2
document.css\libcss\css_computed_flex_shrink(input_style input_number)
```

**Реализация C:** [computed.c:1232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1232)

Источник: [computed.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-517) · [LMX adapter: document.lm2:24615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24615)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_flex_wrap`](../document.lm2#L25611):**

```lm2
document.css\libcss\css_computed_flex_wrap(input_style)
```

**Реализация C:** [computed.c:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1238)

Источник: [computed.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-521) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_float`](../document.lm2#L25616):**

```lm2
document.css\libcss\css_computed_float(input_style)
```

**Реализация C:** [computed.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-826)

Источник: [computed.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-310) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_font_family`](../document.lm2#L25074):**

```lm2
document.css\libcss\css_computed_font_family(input_style input_names)
```

**Реализация C:** [computed.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1107)

Источник: [computed.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-439) · [LMX adapter: document.lm2:25067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25067)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_font_size`](../document.lm2#L24736):**

```lm2
document.css\libcss\css_computed_font_size(input_style input_length input_unit)
```

**Реализация C:** [computed.c:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-418)

Источник: [computed.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-159) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_font_style`](../document.lm2#L25621):**

```lm2
document.css\libcss\css_computed_font_style(input_style)
```

**Реализация C:** [computed.c:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-839)

Источник: [computed.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-316) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_font_variant`](../document.lm2#L25626):**

```lm2
document.css\libcss\css_computed_font_variant(input_style)
```

**Реализация C:** [computed.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1097)

Источник: [computed.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-433) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_font_weight`](../document.lm2#L25631):**

```lm2
document.css\libcss\css_computed_font_weight(input_style)
```

**Реализация C:** [computed.c:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1133)

Источник: [computed.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-455) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_format_list_style`](../document.lm2#L24465):**

```lm2
document.css\libcss\css_computed_format_list_style(input_style input_value input_buffer input_buffer_length input_format_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

экспортированный интерфейс, определенный в select.h

</details>

**Реализация C:** [format_list_style.c:1192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fformat_list_style.c&lang=ru#line-1192)

Источник: [format_list_style.c:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fformat_list_style.c&lang=ru#line-1191) · [computed.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-92) · [LMX adapter: document.lm2:24449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24449) · [computed.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-104) · [LMX adapter: document.lm2:24449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24449)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_height`](../document.lm2#L24743):**

```lm2
document.css\libcss\css_computed_height(input_style input_length input_unit)
```

**Реализация C:** [computed.c:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-676)

Источник: [computed.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-230) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_justify_content`](../document.lm2#L25636):**

```lm2
document.css\libcss\css_computed_justify_content(input_style)
```

**Реализация C:** [computed.c:1243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1243)

Источник: [computed.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-524) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_left`](../document.lm2#L24750):**

```lm2
document.css\libcss\css_computed_left(input_style input_length input_unit)
```

**Реализация C:** [computed.c:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-598)

Источник: [computed.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-207) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_letter_spacing`](../document.lm2#L24760):**

```lm2
document.css\libcss\css_computed_letter_spacing(input_style input_length input_unit)
```

**Реализация C:** [computed.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-339)

Источник: [computed.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-334) · [computed.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-111) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655) · [computed.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-115) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655) · [computed.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-334) · [computed.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-111) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_line_height`](../document.lm2#L24768):**

```lm2
document.css\libcss\css_computed_line_height(input_style input_length input_unit)
```

**Реализация C:** [computed.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-682)

Источник: [computed.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-234) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_list_style_image`](../document.lm2#L25062):**

```lm2
document.css\libcss\css_computed_list_style_image(input_style input_url)
```

**Реализация C:** [computed.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-460)

Источник: [computed.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-187) · [LMX adapter: document.lm2:25049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25049)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_list_style_position`](../document.lm2#L25641):**

```lm2
document.css\libcss\css_computed_list_style_position(input_style)
```

**Реализация C:** [computed.c:1163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1163)

Источник: [computed.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-473) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_list_style_type`](../document.lm2#L25646):**

```lm2
document.css\libcss\css_computed_list_style_type(input_style)
```

**Реализация C:** [computed.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1138)

Источник: [computed.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-458) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_margin_bottom`](../document.lm2#L24776):**

```lm2
document.css\libcss\css_computed_margin_bottom(input_style input_length input_unit)
```

**Реализация C:** [computed.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-712)

Источник: [computed.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-254) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_margin_left`](../document.lm2#L24784):**

```lm2
document.css\libcss\css_computed_margin_left(input_style input_length input_unit)
```

**Реализация C:** [computed.c:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-718)

Источник: [computed.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-258) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_margin_right`](../document.lm2#L24792):**

```lm2
document.css\libcss\css_computed_margin_right(input_style input_length input_unit)
```

**Реализация C:** [computed.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-706)

Источник: [computed.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-250) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_margin_top`](../document.lm2#L24800):**

```lm2
document.css\libcss\css_computed_margin_top(input_style input_length input_unit)
```

**Реализация C:** [computed.c:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-700)

Источник: [computed.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-246) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_max_height`](../document.lm2#L24808):**

```lm2
document.css\libcss\css_computed_max_height(input_style input_length input_unit)
```

**Реализация C:** [computed.c:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-744)

Источник: [computed.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-274) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_max_width`](../document.lm2#L24816):**

```lm2
document.css\libcss\css_computed_max_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-750)

Источник: [computed.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-278) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_min_height`](../document.lm2#L24824):**

```lm2
document.css\libcss\css_computed_min_height(input_style input_length input_unit)
```

**Реализация C:** [computed.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-844)

Источник: [computed.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-319) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_min_width`](../document.lm2#L24832):**

```lm2
document.css\libcss\css_computed_min_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-863)

Источник: [computed.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-323) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_opacity`](../document.lm2#L24639):**

```lm2
document.css\libcss\css_computed_opacity(input_style input_opacity)
```

**Реализация C:** [computed.c:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-931)

Источник: [computed.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-358) · [LMX adapter: document.lm2:24632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24632)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_order`](../document.lm2#L24978):**

```lm2
document.css\libcss\css_computed_order(input_style input_order)
```

**Реализация C:** [computed.c:1248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1248)

Источник: [computed.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-527) · [LMX adapter: document.lm2:24971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24971)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_orphans`](../document.lm2#L24989):**

```lm2
document.css\libcss\css_computed_orphans(input_style input_orphans)
```

**Реализация C:** [computed.c:1188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1188)

Источник: [computed.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-488) · [LMX adapter: document.lm2:24982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24982)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_outline_color`](../document.lm2#L24587):**

```lm2
document.css\libcss\css_computed_outline_color(input_style input_color)
```

**Реализация C:** [computed.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-345)

Источник: [computed.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-119) · [LMX adapter: document.lm2:24538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24538)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_outline_style`](../document.lm2#L25651):**

```lm2
document.css\libcss\css_computed_outline_style(input_style)
```

**Реализация C:** [computed.c:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1143)

Источник: [computed.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-461) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_outline_width`](../document.lm2#L24840):**

```lm2
document.css\libcss\css_computed_outline_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-351)

Источник: [computed.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-122) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_overflow_x`](../document.lm2#L25656):**

```lm2
document.css\libcss\css_computed_overflow_x(input_style)
```

**Реализация C:** [computed.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-916)

Источник: [computed.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-349) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_overflow_y`](../document.lm2#L25661):**

```lm2
document.css\libcss\css_computed_overflow_y(input_style)
```

**Реализация C:** [computed.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-921)

Источник: [computed.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-352) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_padding_bottom`](../document.lm2#L24848):**

```lm2
document.css\libcss\css_computed_padding_bottom(input_style input_length input_unit)
```

**Реализация C:** [computed.c:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-904)

Источник: [computed.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-341) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_padding_left`](../document.lm2#L24856):**

```lm2
document.css\libcss\css_computed_padding_left(input_style input_length input_unit)
```

**Реализация C:** [computed.c:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-910)

Источник: [computed.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-345) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_padding_right`](../document.lm2#L24864):**

```lm2
document.css\libcss\css_computed_padding_right(input_style input_length input_unit)
```

**Реализация C:** [computed.c:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-898)

Источник: [computed.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-337) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_padding_top`](../document.lm2#L24872):**

```lm2
document.css\libcss\css_computed_padding_top(input_style input_length input_unit)
```

**Реализация C:** [computed.c:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-892)

Источник: [computed.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-333) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_page_break_after`](../document.lm2#L25666):**

```lm2
document.css\libcss\css_computed_page_break_after(input_style)
```

**Реализация C:** [computed.c:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1173)

Источник: [computed.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-479) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_page_break_before`](../document.lm2#L25671):**

```lm2
document.css\libcss\css_computed_page_break_before(input_style)
```

**Реализация C:** [computed.c:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1178)

Источник: [computed.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-482) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_page_break_inside`](../document.lm2#L25676):**

```lm2
document.css\libcss\css_computed_page_break_inside(input_style)
```

**Реализация C:** [computed.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1183)

Источник: [computed.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-485) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_position`](../document.lm2#L25681):**

```lm2
document.css\libcss\css_computed_position(input_style)
```

**Реализация C:** [computed.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-926)

Источник: [computed.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-355) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_quotes`](../document.lm2#L25086):**

```lm2
document.css\libcss\css_computed_quotes(input_style input_quotes)
```

**Реализация C:** [computed.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-466)

Источник: [computed.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-191) · [LMX adapter: document.lm2:25078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25078)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_right`](../document.lm2#L24879):**

```lm2
document.css\libcss\css_computed_right(input_style input_length input_unit)
```

**Реализация C:** [computed.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-511)

Источник: [computed.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-199) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_row_gap`](../document.lm2#L24886):**

```lm2
document.css\libcss\css_computed_row_gap(input_style input_length input_unit)
```

**Реализация C:** [computed.c:1004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1004)

Источник: [computed.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-423) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_stroke_opacity`](../document.lm2#L24650):**

```lm2
document.css\libcss\css_computed_stroke_opacity(input_style input_stroke_opacity)
```

**Реализация C:** [computed.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-943)

Источник: [computed.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-366) · [LMX adapter: document.lm2:24643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24643)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_style_compose`](../document.lm2#L24444):**

```lm2
document.css\libcss\css_computed_style_compose(input_parent input_child input_unit_ctx input_result)
```

<details>
<summary>Подробности из документации библиотеки</summary>

pre: `parent` — полностью составленный стиль (поэтому не имеет наследственных свойств)

</details>

**Реализация C:** [computed.c:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-296)

Источник: [computed.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-283) · [computed.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-82) · [LMX adapter: document.lm2:24431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24431) · [computed.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-283)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_style_destroy`](../document.lm2#L25777):**

```lm2
document.css\libcss\css_computed_style_destroy(input_style)
```

**Реализация C:** [computed.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-107)

Источник: [computed.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-101) · [computed.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-80) · [LMX adapter: document.lm2:25770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25770)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_table_layout`](../document.lm2#L25686):**

```lm2
document.css\libcss\css_computed_table_layout(input_style)
```

**Реализация C:** [computed.c:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1148)

Источник: [computed.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-464) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_text_align`](../document.lm2#L25691):**

```lm2
document.css\libcss\css_computed_text_align(input_style)
```

**Реализация C:** [computed.c:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1168)

Источник: [computed.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-476) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_text_decoration`](../document.lm2#L25696):**

```lm2
document.css\libcss\css_computed_text_decoration(input_style)
```

**Реализация C:** [computed.c:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1102)

Источник: [computed.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-436) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_text_indent`](../document.lm2#L24894):**

```lm2
document.css\libcss\css_computed_text_indent(input_style input_length input_unit)
```

**Реализация C:** [computed.c:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-954)

Источник: [computed.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-373) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_text_transform`](../document.lm2#L25701):**

```lm2
document.css\libcss\css_computed_text_transform(input_style)
```

**Реализация C:** [computed.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-949)

Источник: [computed.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-370) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_top`](../document.lm2#L24901):**

```lm2
document.css\libcss\css_computed_top(input_style input_length input_unit)
```

**Реализация C:** [computed.c:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-472)

Источник: [computed.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-195) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_unicode_bidi`](../document.lm2#L25706):**

```lm2
document.css\libcss\css_computed_unicode_bidi(input_style)
```

**Реализация C:** [computed.c:1153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1153)

Источник: [computed.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-467) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_vertical_align`](../document.lm2#L24909):**

```lm2
document.css\libcss\css_computed_vertical_align(input_style input_length input_unit)
```

**Реализация C:** [computed.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-412)

Источник: [computed.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-155) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_visibility`](../document.lm2#L25711):**

```lm2
document.css\libcss\css_computed_visibility(input_style)
```

<a id="worked-capi_98aec801991de0e3"></a>
**Пример на LMX · `css_computed_visibility`**

Сверим ответ `css_computed_visibility` с контрольным значением `expected` того же типа.

```lm2
observed :uint8_t document.css\libcss\css_computed_visibility(style)
matches :int (observed = expected)
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [computed.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1158)

Источник: [computed.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-470) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_white_space`](../document.lm2#L25716):**

```lm2
document.css\libcss\css_computed_white_space(input_style)
```

**Реализация C:** [computed.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-960)

Источник: [computed.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-377) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_widows`](../document.lm2#L25000):**

```lm2
document.css\libcss\css_computed_widows(input_style input_widows)
```

**Реализация C:** [computed.c:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1194)

Источник: [computed.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-492) · [LMX adapter: document.lm2:24993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24993)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_width`](../document.lm2#L24916):**

```lm2
document.css\libcss\css_computed_width(input_style input_length input_unit)
```

**Реализация C:** [computed.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-807)

Источник: [computed.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-304) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_width_px`](../document.lm2#L24533):**

```lm2
document.css\libcss\css_computed_width_px(input_style input_unit_ctx input_available_px input_px_out)
```

<a id="worked-capi_e0caeb8b00940f70"></a>
**Пример на LMX · `css_computed_width_px`**

Сравним результат `css_computed_width_px` с порогом 16, включая саму границу.

```lm2
measured :uint8_t document.css\libcss\css_computed_width_px(style unit_ctx available_px px_out)
atLeast16 :int (measured >= 16)
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Если для available_px установлено отрицательное число (недопустимое), то, если для вычисления потребуется действительная доступная ширина, оно вернет CSS_WIDTH_AUTO.

Это преобразует выражения `calc()` в используемые значения.

</details>

**Реализация C:** [computed.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-756)

Источник: [computed.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-282) · [LMX adapter: document.lm2:24520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24520) · [computed.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-298) · [LMX adapter: document.lm2:24520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24520)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_word_spacing`](../document.lm2#L24924):**

```lm2
document.css\libcss\css_computed_word_spacing(input_style input_length input_unit)
```

**Реализация C:** [computed.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-371)

Источник: [computed.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-131) · [LMX adapter: document.lm2:24655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24655)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_writing_mode`](../document.lm2#L25721):**

```lm2
document.css\libcss\css_computed_writing_mode(input_style)
```

**Реализация C:** [computed.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-377)

Источник: [computed.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-313) · [LMX adapter: document.lm2:25491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25491)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_computed_z_index`](../document.lm2#L25011):**

```lm2
document.css\libcss\css_computed_z_index(input_style input_z_index)
```

**Реализация C:** [computed.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-694)

Источник: [computed.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-242) · [LMX adapter: document.lm2:25004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25004)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_divide_fixed`](../document.lm2#L24370):**

```lm2
document.css\libcss\css_divide_fixed(input_x input_y)
```

**Реализация в заголовке:** [fpmath.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-55) · [LMX adapter: document.lm2:24358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24358)

Источник: [fpmath.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-55) · [LMX adapter: document.lm2:24358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24358)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_error_to_string`](../document.lm2#L24414):**

```lm2
document.css\libcss\css_error_to_string(input_error)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Преобразование error code LibCSS в string

</details>

**Реализация C:** [errors.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-18)

Источник: [errors.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-12) · [errors.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ferrors.h&lang=ru#line-32) · [LMX adapter: document.lm2:24407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24407) · [errors.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ferrors.h&lang=ru#line-33) · [LMX adapter: document.lm2:24407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24407)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_float_to_fixed`](../document.lm2#L24392):**

```lm2
document.css\libcss\css_float_to_fixed(input_a)
```

**Реализация в заголовке:** [fpmath.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-94) · [LMX adapter: document.lm2:24387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24387)

Источник: [fpmath.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-94) · [LMX adapter: document.lm2:24387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24387)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_font_face_count_srcs`](../document.lm2#L25125):**

```lm2
document.css\libcss\css_font_face_count_srcs(input_font_face input_count)
```

<a id="worked-capi_fd7a9b136d1567cb"></a>
**Пример на LMX · `css_font_face_count_srcs`**

Вызовем `css_font_face_count_srcs` один раз и сравним код с ожидаемым для этого случая.

```lm2
observed :document.css\libcss\css_error document.css\libcss\css_font_face_count_srcs(font_face count)
matched :int (observed = expectedStatus)
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [font_face.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-152)

Источник: [font_face.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-144) · [font_face.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-60) · [LMX adapter: document.lm2:25116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25116)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_font_face_font_style`](../document.lm2#L25734):**

```lm2
document.css\libcss\css_font_face_font_style(input_font_face)
```

**Реализация C:** [font_face.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-128)

Источник: [font_face.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-122) · [font_face.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-72) · [LMX adapter: document.lm2:25726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25726) · [font_face.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-122)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_font_face_font_weight`](../document.lm2#L25742):**

```lm2
document.css\libcss\css_font_face_font_weight(input_font_face)
```

**Реализация C:** [font_face.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-139)

Источник: [font_face.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-133) · [font_face.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-73) · [LMX adapter: document.lm2:25726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25726) · [font_face.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-133)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_font_face_get_font_family`](../document.lm2#L25111):**

```lm2
document.css\libcss\css_font_face_get_font_family(input_font_face input_font_family)
```

**Реализация C:** [font_face.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-111)

Источник: [font_face.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-103) · [font_face.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-56) · [LMX adapter: document.lm2:25102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25102) · [font_face.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-103)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_font_face_get_src`](../document.lm2#L25157):**

```lm2
document.css\libcss\css_font_face_get_src(input_font_face input_index input_src)
```

**Реализация C:** [font_face.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-171)

Источник: [font_face.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-162) · [font_face.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-62) · [LMX adapter: document.lm2:25146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25146) · [font_face.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-177)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_font_face_src_format`](../document.lm2#L25754):**

```lm2
document.css\libcss\css_font_face_src_format(input_src)
```

**Реализация C:** [font_face.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-223)

Источник: [font_face.c:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-217) · [font_face.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-70) · [LMX adapter: document.lm2:25747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25747)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_font_face_src_get_location`](../document.lm2#L25141):**

```lm2
document.css\libcss\css_font_face_src_get_location(input_src input_location)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. type местоположения (локальный или URL) можно получить из css_font_face_src_location_type, а format шрифта (если указан) из css_font_face_src_format.

</details>

**Реализация C:** [font_face.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-194)

Источник: [font_face.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-182) · [font_face.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-65) · [LMX adapter: document.lm2:25130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25130) · [font_face.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-182)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_font_face_src_location_type`](../document.lm2#L25765):**

```lm2
document.css\libcss\css_font_face_src_location_type(input_src)
```

**Реализация C:** [font_face.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-211)

Источник: [font_face.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-205) · [font_face.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-68) · [LMX adapter: document.lm2:25758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25758)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_int_to_fixed`](../document.lm2#L24402):**

```lm2
document.css\libcss\css_int_to_fixed(input_a)
```

**Реализация в заголовке:** [fpmath.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-81) · [LMX adapter: document.lm2:24397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24397)

Источник: [fpmath.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-81) · [LMX adapter: document.lm2:24397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24397)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_libcss_node_data_handler`](../document.lm2#L25340):**

```lm2
document.css\libcss\css_libcss_node_data_handler(input_handler input_action input_pw input_node input_clone_node input_libcss_node_data)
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

Источник: [select.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-183) · [select.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-171) · [LMX adapter: document.lm2:25326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25326) · [select.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-198) · [LMX adapter: document.lm2:25326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25326)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_multiply_fixed`](../document.lm2#L24376):**

```lm2
document.css\libcss\css_multiply_fixed(input_x input_y)
```

**Реализация в заголовке:** [fpmath.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-68) · [LMX adapter: document.lm2:24358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24358)

Источник: [fpmath.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-68) · [LMX adapter: document.lm2:24358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24358)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_round_fixed`](../document.lm2#L24426):**

```lm2
document.css\libcss\css_round_fixed(input_value)
```

<a id="worked-capi_a6202453d30e45bb"></a>
**Пример на LMX · `css_round_fixed`**

Соберём входные данные для `css_round_fixed` в одном описании метода.

```lm2
ReadCssRoundFixed:
    givenValue :document.css\libcss\css_fixed
    return: document.css\libcss\css_fixed
    run:
        return: document.css\libcss\css_round_fixed(givenValue)
```

При вызове `run` получим значение типа `css_fixed`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Значения в пределах 0.5 от F_MAX округляются в меньшую сторону, чтобы избежать переполнения.

</details>

**Реализация в заголовке:** [fpmath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-165) · [LMX adapter: document.lm2:24419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24419)

Источник: [fpmath.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-157) · [LMX adapter: document.lm2:24419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24419) · [fpmath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-165) · [LMX adapter: document.lm2:24419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24419)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_select_ctx_append_sheet`](../document.lm2#L25253):**

```lm2
document.css\libcss\css_select_ctx_append_sheet(input_ctx input_sheet input_origin input_media)
```

**Реализация C:** [select.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-309)

Источник: [select.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-300) · [select.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-205) · [LMX adapter: document.lm2:25240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25240)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_select_ctx_count_sheets`](../document.lm2#L25305):**

```lm2
document.css\libcss\css_select_ctx_count_sheets(input_ctx input_count)
```

**Реализация C:** [select.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-428)

Источник: [select.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-421) · [select.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-214) · [LMX adapter: document.lm2:25296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25296)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_select_ctx_create`](../document.lm2#L25857):**

```lm2
document.css\libcss\css_select_ctx_create(input_result)
```

<a id="worked-capi_515eca50da17d0ac"></a>
**Пример на LMX · `css_select_ctx_create`**

Вызовем `css_select_ctx_create` один раз и сравним код с ожидаемым для этого случая.

```lm2
observed :document.css\libcss\css_error document.css\libcss\css_select_ctx_create(givenResult)
matched :int (observed = expectedStatus)
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [select.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-240)

Источник: [select.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-234) · [select.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-202) · [LMX adapter: document.lm2:25850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25850)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_select_ctx_destroy`](../document.lm2#L25789):**

```lm2
document.css\libcss\css_select_ctx_destroy(input_ctx)
```

**Реализация C:** [select.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-276)

Источник: [select.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-270) · [select.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-203) · [LMX adapter: document.lm2:25782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25782)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_select_ctx_get_sheet`](../document.lm2#L25321):**

```lm2
document.css\libcss\css_select_ctx_get_sheet(input_ctx input_index input_sheet)
```

**Реализация C:** [select.c:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-446)

Источник: [select.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-438) · [select.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-215) · [LMX adapter: document.lm2:25310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25310)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_select_ctx_insert_sheet`](../document.lm2#L25273):**

```lm2
document.css\libcss\css_select_ctx_insert_sheet(input_ctx input_sheet input_index input_origin input_media)
```

**Реализация C:** [select.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-330)

Источник: [select.c:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-320) · [select.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-208) · [LMX adapter: document.lm2:25258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25258)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_select_ctx_remove_sheet`](../document.lm2#L25235):**

```lm2
document.css\libcss\css_select_ctx_remove_sheet(input_ctx input_sheet)
```

**Реализация C:** [select.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-394)

Источник: [select.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-387) · [select.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-211) · [LMX adapter: document.lm2:25226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25226)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_select_default_style`](../document.lm2#L25291):**

```lm2
document.css\libcss\css_select_default_style(input_ctx input_handler input_pw input_style)
```

**Реализация C:** [select.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-507)

Источник: [select.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-498) · [select.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-218) · [LMX adapter: document.lm2:25278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25278)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_select_font_faces`](../document.lm2#L25221):**

```lm2
document.css\libcss\css_select_font_faces(input_ctx input_media input_unit_ctx input_font_family input_result)
```

**Реализация C:** [select.c:1567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1567)

Источник: [select.c:1557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1557) · [select.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-228) · [LMX adapter: document.lm2:25206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25206)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_select_font_faces_results_destroy`](../document.lm2#L25801):**

```lm2
document.css\libcss\css_select_font_faces_results_destroy(input_results)
```

<a id="worked-capi_a40eaf1db7860b35"></a>
**Пример на LMX · `css_select_font_faces_results_destroy`**

Вызовем `css_select_font_faces_results_destroy` один раз и сравним код с ожидаемым для этого случая.

```lm2
observed :document.css\libcss\css_error document.css\libcss\css_select_font_faces_results_destroy(results)
matched :int (observed = expectedStatus)
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [select.c:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1676)

Источник: [select.c:1670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1670) · [select.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-233) · [LMX adapter: document.lm2:25794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25794)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_select_results_destroy`](../document.lm2#L25813):**

```lm2
document.css\libcss\css_select_results_destroy(input_results)
```

**Реализация C:** [select.c:1540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1540)

Источник: [select.c:1534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1534) · [select.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-226) · [LMX adapter: document.lm2:25806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25806)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_select_style`](../document.lm2#L25201):**

```lm2
document.css\libcss\css_select_style(input_ctx input_node input_unit_ctx input_media input_inline_style input_handler input_pw input_result)
```

**Реализация C:** [select.c:1255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1255)

Источник: [select.c:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1233) · [select.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-221) · [LMX adapter: document.lm2:25176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25176)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_stylesheet_append_data`](../document.lm2#L25383):**

```lm2
document.css\libcss\css_stylesheet_append_data(input_sheet input_data input_len)
```

**Реализация C:** [stylesheet.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-314)

Источник: [stylesheet.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-306) · [stylesheet.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-142) · [LMX adapter: document.lm2:25372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25372)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)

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
        text :[]char "h1 { color: red; font-size: 20px; }\0"
        netsurf_extra_libcss.Parameters: options
        standard.memset(@options, 0, sizeof(options))
        sheet :@document.css\libcss\css_stylesheet
        context :@document.css\libcss\css_select_ctx
        size_t: before after
        count :uint32_t
        options\params_version := netsurf_extra_libcss.CSS_STYLESHEET_PARAMS_VERSION_1()
        options\level := netsurf_extra_libcss.CSS_LEVEL_21()
        options\charset := "UTF-8"
        options\url := "fixture.css"
        options\resolve := netsurf_extra_libcss.resolveUrlCallback()
        standard.assert(document.css\css_stylesheet_create(@options, @sheet) = netsurf_extra_libcss.CSS_OK())
        standard.assert(document.css\css_stylesheet_size(sheet, @before) = netsurf_extra_libcss.CSS_OK())
        status :document.css\libcss\css_error document.css\css_stylesheet_append_data(sheet, (cast: (const: @uint8_t) @text[0]), standard.strlen(@text[0]))
        standard.assert(status = netsurf_extra_libcss.CSS_OK() || status = netsurf_extra_libcss.CSS_NEEDDATA())
        standard.assert(document.css\css_stylesheet_data_done(sheet) = netsurf_extra_libcss.CSS_OK())
        standard.assert(document.css\css_stylesheet_size(sheet, @after) = netsurf_extra_libcss.CSS_OK() && after > before)
        standard.assert(document.css\css_select_ctx_create(@context) = netsurf_extra_libcss.CSS_OK())
        standard.assert(document.css\css_select_ctx_append_sheet(context, sheet, netsurf_extra_libcss.CSS_ORIGIN_AUTHOR(), 0) = netsurf_extra_libcss.CSS_OK())
        standard.assert(document.css\css_select_ctx_count_sheets(context, @count) = netsurf_extra_libcss.CSS_OK() && count = 1)
        standard.assert(document.css\css_select_ctx_remove_sheet(context, sheet) = netsurf_extra_libcss.CSS_OK())
        standard.assert(document.css\css_select_ctx_count_sheets(context, @count) = netsurf_extra_libcss.CSS_OK() && count = 0)
        standard.assert(document.css\css_select_ctx_destroy(context) = netsurf_extra_libcss.CSS_OK())
        standard.assert(document.css\css_stylesheet_destroy(sheet) = netsurf_extra_libcss.CSS_OK())
        standard.puts("CSS rule parsed; cascade sheet count: 1 -> 0")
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

**Форма вызова [`css_stylesheet_create`](../document.lm2#L25171):**

```lm2
document.css\libcss\css_stylesheet_create(input_params input_stylesheet)
```

**Реализация C:** [stylesheet.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-128)

Источник: [stylesheet.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-119) · [stylesheet.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-138) · [LMX adapter: document.lm2:25162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25162)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_stylesheet_data_done`](../document.lm2#L25838):**

```lm2
document.css\libcss\css_stylesheet_data_done(input_sheet)
```

**Реализация C:** [stylesheet.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-334)

Источник: [stylesheet.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-326) · [stylesheet.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-144) · [LMX adapter: document.lm2:25831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25831)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_stylesheet_destroy`](../document.lm2#L25845):**

```lm2
document.css\libcss\css_stylesheet_destroy(input_sheet)
```

**Реализация C:** [stylesheet.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-255)

Источник: [stylesheet.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-249) · [stylesheet.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-140) · [LMX adapter: document.lm2:25831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25831)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_stylesheet_get_disabled`](../document.lm2#L25438):**

```lm2
document.css\libcss\css_stylesheet_get_disabled(input_sheet input_disabled)
```

**Реализация C:** [stylesheet.c:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-557)

Источник: [stylesheet.c:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-550) · [stylesheet.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-158) · [LMX adapter: document.lm2:25429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25429)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_stylesheet_get_language_level`](../document.lm2#L25411):**

```lm2
document.css\libcss\css_stylesheet_get_language_level(input_sheet input_level)
```

**Реализация C:** [stylesheet.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-470)

Источник: [stylesheet.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-463) · [stylesheet.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-151) · [LMX adapter: document.lm2:25402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25402)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_stylesheet_get_title`](../document.lm2#L25354):**

```lm2
document.css\libcss\css_stylesheet_get_title(input_sheet input_title)
```

**Реализация C:** [stylesheet.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-505)

Источник: [stylesheet.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-498) · [stylesheet.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-154) · [LMX adapter: document.lm2:25345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25345)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_stylesheet_get_url`](../document.lm2#L25367):**

```lm2
document.css\libcss\css_stylesheet_get_url(input_sheet input_url)
```

**Реализация C:** [stylesheet.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-488)

Источник: [stylesheet.c:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-481) · [stylesheet.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-153) · [LMX adapter: document.lm2:25358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25358)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_stylesheet_next_pending_import`](../document.lm2#L25472):**

```lm2
document.css\libcss\css_stylesheet_next_pending_import(input_parent input_url)
```

**Реализация C:** [stylesheet.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-400)

Источник: [stylesheet.c:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-378) · [stylesheet.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-146) · [LMX adapter: document.lm2:25456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25456)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_stylesheet_quirks_allowed`](../document.lm2#L25425):**

```lm2
document.css\libcss\css_stylesheet_quirks_allowed(input_sheet input_allowed)
```

**Реализация C:** [stylesheet.c:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-522)

Источник: [stylesheet.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-515) · [stylesheet.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-155) · [LMX adapter: document.lm2:25416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25416) · [stylesheet.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-515)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_stylesheet_register_import`](../document.lm2#L25827):**

```lm2
document.css\libcss\css_stylesheet_register_import(input_parent input_child)
```

**Реализация C:** [stylesheet.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-437)

Источник: [stylesheet.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-426) · [stylesheet.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-148) · [LMX adapter: document.lm2:25818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25818)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_stylesheet_set_disabled`](../document.lm2#L25397):**

```lm2
document.css\libcss\css_stylesheet_set_disabled(input_sheet input_disabled)
```

**Реализация C:** [stylesheet.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-574)

Источник: [stylesheet.c:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-567) · [stylesheet.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-159) · [LMX adapter: document.lm2:25388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25388)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_stylesheet_size`](../document.lm2#L25486):**

```lm2
document.css\libcss\css_stylesheet_size(input_sheet input_size)
```

<a id="worked-capi_722bc72dad943bde"></a>
**Пример на LMX · `css_stylesheet_size`**

Вызовем `css_stylesheet_size` один раз и сравним код с ожидаемым для этого случая.

```lm2
observed :document.css\libcss\css_error document.css\libcss\css_stylesheet_size(sheet size)
matched :int (observed = expectedStatus)
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Возвращаемый размер не будет включать размер встроенных string или импортированных таблиц стилей.

</details>

**Реализация C:** [stylesheet.c:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-596)

Источник: [stylesheet.c:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-586) · [stylesheet.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-161) · [LMX adapter: document.lm2:25477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25477)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_stylesheet_used_quirks`](../document.lm2#L25451):**

```lm2
document.css\libcss\css_stylesheet_used_quirks(input_sheet input_quirks)
```

**Реализация C:** [stylesheet.c:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-540)

Источник: [stylesheet.c:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-533) · [stylesheet.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-156) · [LMX adapter: document.lm2:25442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25442)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_subtract_fixed`](../document.lm2#L24382):**

```lm2
document.css\libcss\css_subtract_fixed(input_x input_y)
```

**Реализация в заголовке:** [fpmath.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-42) · [LMX adapter: document.lm2:24358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24358)

Источник: [fpmath.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-42) · [LMX adapter: document.lm2:24358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24358)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_unit_css2device_px`](../document.lm2#L24342):**

```lm2
document.css\libcss\css_unit_css2device_px(input_css_pixels input_device_dpi)
```

**Реализация в заголовке:** [unit.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-85) · [LMX adapter: document.lm2:24334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24334)

Источник: [unit.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-78) · [LMX adapter: document.lm2:24334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24334) · [unit.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-85) · [LMX adapter: document.lm2:24334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24334)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_unit_device2css_px`](../document.lm2#L24354):**

```lm2
document.css\libcss\css_unit_device2css_px(input_device_pixels input_device_dpi)
```

**Реализация в заголовке:** [unit.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-99) · [LMX adapter: document.lm2:24346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24346)

Источник: [unit.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-92) · [LMX adapter: document.lm2:24346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24346) · [unit.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-99) · [LMX adapter: document.lm2:24346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24346)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_unit_font_size_len2pt`](../document.lm2#L24495):**

```lm2
document.css\libcss\css_unit_font_size_len2pt(input_style input_ctx input_length input_unit)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Экспортированная function, описанная в libcss/unit.h.

</details>

**Реализация C:** [unit.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-119)

Источник: [unit.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-118) · [unit.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-106) · [LMX adapter: document.lm2:24482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24482) · [unit.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-115) · [LMX adapter: document.lm2:24482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24482)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_unit_len2css_px`](../document.lm2#L24505):**

```lm2
document.css\libcss\css_unit_len2css_px(input_style input_ctx input_length input_unit)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Экспортированная function, описанная в libcss/unit.h.

</details>

**Реализация C:** [unit.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-338)

Источник: [unit.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-337) · [unit.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-121) · [LMX adapter: document.lm2:24482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24482) · [unit.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-130) · [LMX adapter: document.lm2:24482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24482)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)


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

**Форма вызова [`css_unit_len2device_px`](../document.lm2#L24515):**

```lm2
document.css\libcss\css_unit_len2device_px(input_style input_ctx input_length input_unit)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Экспортированная function, описанная в libcss/unit.h.

</details>

**Реализация C:** [unit.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-358)

Источник: [unit.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-357) · [unit.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-136) · [LMX adapter: document.lm2:24482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24482) · [unit.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-145) · [LMX adapter: document.lm2:24482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24482)

[По теме: Как HTML, DOM и CSS создают web page](../../../../html/read.html?doc=html/reading/html-dom.ru.md&lang=ru)
