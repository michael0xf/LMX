# base:stb — справка по методам

Закреплённая версия исходников: `snapshot 6b5799bae8a1`. Лицензия: MIT или передача в общественное достояние; оба варианта сохранены.

<a id="example"></a>
## Пример на LMX · `stb_div_eucl`

Распределим индекс −7 по трём ячейкам кольцевого буфера. При евклидовом делении остаток лежит между нулём и делителем, не включая делитель.

```lm2
PositiveRemainder:
    return: int
    run:
        int:
            dividend := -7
            divisor := 3
            quotient := image\stb\stb_div_eucl(dividend divisor)
        return: dividend - quotient * divisor
```

Частное равно −3. Вычитая произведение −3 × 3 из −7, получаем индекс 2.

[`stb_div_eucl`](#method-capi_6da1feb467611d74)

## Практические примеры

- [Уложить прямоугольники в атлас текстур](#scenario-stb-pack-atlas)

## Примеры вызовов

[`hexwave_generate_samples`](#worked-capi_16f4cf6b52e69e2f) · [`stb_include_string`](#worked-capi_c5643ba4d958ca38) · [`stb_mod_eucl`](#worked-capi_fb06337e95c622d7) · [`stb_perlin_turbulence_noise3`](#worked-capi_8740dbae905613df)

[`stbcc_grid_sizeof`](#worked-capi_f4f68748e9e2c5b4) · [`stbhw_get_template_size`](#worked-capi_0853a51ca9ccf512) · [`stbi_is_hdr`](#worked-capi_5957a98128561320) · [`stbi_zlib_decode_malloc_guesssize`](#worked-capi_ea955e0063a4c42e)

[`stbir_build_samplers`](#worked-capi_3af6b0963c29cc16) · [`stbir_resize_extended`](#worked-capi_e256e4651278c9a2) · [`stbiw_convert_wchar_to_utf8`](#worked-capi_75c40c0af4d9dd45) · [`stbrp_setup_heuristic`](#worked-capi_00aefcbf38860088)

[`stbte_set_sidewidths`](#worked-capi_eeac7db476c9d225) · [`stbtt_GetKerningTableLength`](#worked-capi_188da48024c3241a) · [`stbtt_GetNumberOfFonts`](#worked-capi_2b0769f198608214) · [`stbtt_PackEnd`](#worked-capi_f5a045ed7289a027)

[`stbvox_get_bounds`](#worked-capi_cb83e165e06122e7) · [`stbvox_get_buffer_size_per_quad`](#worked-capi_cad5b81aac518059) · [`strkey`](#worked-capi_106a58ff7d7712fd)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_9ffe55bb7492a493"></a>
## `hexwave_change`

описание см. в документации выше

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hex` | `@HexWave` | Состояние осциллятора Hexwave, форма волны которого создаётся или настраивается. † |
| `reflect` | `int` | Признак использования отражённой формы полупериода волны. † |
| `peak_time` | `float` | Положение пика внутри полупериода волны. † |
| `half_height` | `float` | Высота волны на границе полупериода. † |
| `zero_wait` | `float` | Доля периода волны, проводимая на нулевом уровне. † |

**Тип результата LMX:** `STB_HEXWAVE_DEF_void`.

```c
STB_HEXWAVE_DEF void hexwave_change ( HexWave * hex , int reflect , float peak_time , float half_height , float zero_wait )
```

**Нативный результат:** `STB_HEXWAVE_DEF void`.

**Форма вызова [`hexwave_change`](../image.lm2#L76565):**

```lm2
image\stb\hexwave_change(input_hex input_reflect input_peak_time input_half_height input_zero_wait)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Reflection тестируется как 0 или ненулевой peak_time привязан к 0..1
half_height  не закреплен zero_wait зафиксирован к 0..1

</details>

**Реализация в заголовке:** [stb_hexwave.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-287) · [Адаптер LMX: image.lm2:76553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76553)

Источник: [stb_hexwave.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-242) · [Адаптер LMX: image.lm2:76553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76553) · [stb_hexwave.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-249) · [Адаптер LMX: image.lm2:76553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76553) · [stb_hexwave.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-249) · [Адаптер LMX: image.lm2:76553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76553)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_612c5e95808b5b36"></a>
## `hexwave_create`

user_buffer: передать тот же parameter, что и в hexwave_init.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hex` | `@HexWave` | Состояние осциллятора Hexwave, форма волны которого создаётся или настраивается. † |
| `reflect` | `int` | Признак использования отражённой формы полупериода волны. † |
| `peak_time` | `float` | Положение пика внутри полупериода волны. † |
| `half_height` | `float` | Высота волны на границе полупериода. † |
| `zero_wait` | `float` | Доля периода волны, проводимая на нулевом уровне. † |

**Тип результата LMX:** `STB_HEXWAVE_DEF_void`.

```c
STB_HEXWAVE_DEF void hexwave_create ( HexWave * hex , int reflect , float peak_time , float half_height , float zero_wait )
```

**Нативный результат:** `STB_HEXWAVE_DEF void`.

**Форма вызова [`hexwave_create`](../image.lm2#L76575):**

```lm2
image\stb\hexwave_create(input_hex input_reflect input_peak_time input_half_height input_zero_wait)
```

**Реализация в заголовке:** [stb_hexwave.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-297) · [Адаптер LMX: image.lm2:76553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76553)

Источник: [stb_hexwave.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-239) · [Адаптер LMX: image.lm2:76553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76553) · [stb_hexwave.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-241) · [Адаптер LMX: image.lm2:76553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76553) · [stb_hexwave.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-241) · [Адаптер LMX: image.lm2:76553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76553)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_16f4cf6b52e69e2f"></a>
## `hexwave_generate_samples`

см. документы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `output` | `@float` | Место для результата операции. † |
| `num_samples` | `int` | Количество создаваемых звуковых отсчётов. † |
| `hex` | `@HexWave` | Состояние осциллятора Hexwave, форма волны которого создаётся или настраивается. † |
| `freq` | `float` | Частота осциллятора, делённая на частоту дискретизации звука. † |

**Тип результата LMX:** `STB_HEXWAVE_DEF_void`.

```c
STB_HEXWAVE_DEF void hexwave_generate_samples ( float * output , int num_samples , HexWave * hex , float freq )
```

**Нативный результат:** `STB_HEXWAVE_DEF void`.

**Форма вызова [`hexwave_generate_samples`](../image.lm2#L76946):**

```lm2
image\stb\hexwave_generate_samples(input_output input_num_samples input_hex input_freq)
```

<a id="worked-capi_16f4cf6b52e69e2f"></a>
**Пример на LMX · `hexwave_generate_samples`**

Посчитаем вызовы `hexwave_generate_samples` при обработке очередного элемента.

```lm2
if: hasItem
    image\stb\hexwave_generate_samples(output num_samples hex freq)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [stb_hexwave.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-418) · [Адаптер LMX: image.lm2:76934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76934)

Источник: [stb_hexwave.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-250) · [Адаптер LMX: image.lm2:76934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76934) · [stb_hexwave.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-252) · [Адаптер LMX: image.lm2:76934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76934) · [stb_hexwave.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-252) · [Адаптер LMX: image.lm2:76934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76934)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_bb1dbabe2b2e2978"></a>
## `hexwave_init`

buffer должен быть NULL или 4*(ширина*(oversample+1)*2 +

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `width` | `int` | Ширина таблицы поправок сглаживания. † |
| `oversample` | `int` | Количество субдискретных положений для построения таблиц поправок. † |
| `user_buffer` | `@float` | Необязательная память вызывающей стороны для таблиц поправок осциллятора. † |

**Тип результата LMX:** `STB_HEXWAVE_DEF_void`.

```c
STB_HEXWAVE_DEF void hexwave_init ( int width , int oversample , float * user_buffer )
```

**Нативный результат:** `STB_HEXWAVE_DEF void`.

**Форма вызова [`hexwave_init`](../image.lm2#L76488):**

```lm2
image\stb\hexwave_init(input_width input_oversample input_user_buffer)
```

**Реализация в заголовке:** [stb_hexwave.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-557) · [Адаптер LMX: image.lm2:76479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76479)

Источник: [stb_hexwave.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-556) · [Адаптер LMX: image.lm2:76479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76479) · [stb_hexwave.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-228) · [Адаптер LMX: image.lm2:76479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76479) · [stb_hexwave.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-228) · [Адаптер LMX: image.lm2:76479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76479)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_91d4e43789850ccd"></a>
## `hexwave_shutdown`

ширина: размер BLEP, из 4..64, больше работает медленнее и больше memory, но меньше псевдонимов. Передискретизация: 2+, количество позиций подвыборки, больший размер использует больше memory, но меньше шума 16*width*(oversample+1) byte, должен оставаться выделенным, пока библиотека технически, для этого требуется только: 8*( ширина * (передискретизация + 1)) + 8*((ширина * передискретизация) + 1) byte

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `user_buffer` | `@float` | необязательно, если это предусмотрено, библиотека не будет выполнять выделение. |

**Тип результата LMX:** `STB_HEXWAVE_DEF_void`.

```c
STB_HEXWAVE_DEF void hexwave_shutdown ( float * user_buffer )
```

**Нативный результат:** `STB_HEXWAVE_DEF void`.

**Форма вызова [`hexwave_shutdown`](../image.lm2#L78164):**

```lm2
image\stb\hexwave_shutdown(input_user_buffer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

ширина может быть больше, чем 64, если вы зададите для STB_HEXWAVE_MAX_BLEP_LENGTH большее значение.

</details>

**Реализация в заголовке:** [stb_hexwave.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-546) · [Адаптер LMX: image.lm2:78155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78155)

Источник: [stb_hexwave.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-229) · [Адаптер LMX: image.lm2:78155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78155) · [stb_hexwave.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-238) · [Адаптер LMX: image.lm2:78155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78155)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4b76c15cc15e2fe9"></a>
## `stb_c_lexer_get_location`

эта function возвращает ненулевое значение, если token анализируется, или 0, если он находится в EOF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lexer` | `const: @stb_lexer` | Состояние лексического анализатора C с текущим токеном и положениями во входе. † |
| `where` | `const: @char` | Положение во входе, для которого запрашиваются координаты исходного текста. † |
| `loc` | `@stb_lex_location` | Структура результата для номера строки и столбца исходного текста. † |

```c
extern void stb_c_lexer_get_location ( const stb_lexer * lexer , const char * where , stb_lex_location * loc )
```

**Нативный результат:** `void`.

**Форма вызова [`stb_c_lexer_get_location`](../image.lm2#L76929):**

```lm2
image\stb\stb_c_lexer_get_location(input_lexer input_where input_loc)
```

<details>
<summary>Подробности из документации библиотеки</summary>

эта function возвращает ненулевое значение, если token анализируется, или 0, если он находится в EOF. Вывод: - lexer->token - это token ID, который является code point Unicode для одного token char, < 0 для многосимвольного или eof или ошибки - lexer->real_number — это константа double для CLEX_floatlit или CLEX_intlit, если STB_C_LEX_INTEGERS_AS_DOUBLES — lexer->int_number — integer константа для CLEX_intlit, если !STB_C_LEX_INTEGERS_AS_DOUBLES, или символ для CLEX_charlit - lexer->string — это string, завершающаяся 0, для CLEX_dqstring или CLEX_sqstring или CLEX_id — lexer->string_len — длина lexer->string в byte

</details>

**Реализация в заголовке:** [stb_c_lexer.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-308) · [Адаптер LMX: image.lm2:76917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76917)

Источник: [stb_c_lexer.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-164) · [Адаптер LMX: image.lm2:76917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76917) · [stb_c_lexer.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-172) · [Адаптер LMX: image.lm2:76917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76917) · [stb_c_lexer.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-172) · [Адаптер LMX: image.lm2:76917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76917)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1afa0594bb19df85"></a>
## `stb_c_lexer_get_token`

эта function инициализирует structure 'lexer'. Входные данные: - input_stream указывает на файл для анализа, загруженный в memory - input_stream_end указывает на конец файла или NULL, если вы используете 0-for-EOF - string_store  - storage, которое лексер может использовать для хранения проанализированных string. и идентификаторы — store_length — длина этого storage

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lexer` | `@stb_lexer` | Состояние лексического анализатора C с текущим токеном и положениями во входе. † |

**Тип результата LMX:** `int`.

```c
extern int stb_c_lexer_get_token ( stb_lexer * lexer )
```

**Нативный результат:** `int`.

**Форма вызова [`stb_c_lexer_get_token`](../image.lm2#L78177):**

```lm2
image\stb\stb_c_lexer_get_token(input_lexer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обратите внимание: если input_stream_end — это NULL, то входная string должна заканчиваться NUL, и разрешено использовать STB_C_LEX_USE_STDLIB для анализа чисел. Если вы хотите использовать не-NULL input_stream_end, STB_C_LEX_USE_STDLIB , необходимо установить значение N, иначе библиотека просто вернет ошибки синтаксического анализа.

</details>

**Реализация в заголовке:** [stb_c_lexer.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:78169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78169)

Источник: [stb_c_lexer.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-151) · [Адаптер LMX: image.lm2:78169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78169) · [stb_c_lexer.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-163) · [Адаптер LMX: image.lm2:78169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78169) · [stb_c_lexer.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-163) · [Адаптер LMX: image.lm2:78169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78169)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_66dcdec71640afa6"></a>
## `stb_c_lexer_init`

function API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lexer` | `@stb_lexer` | Состояние лексического анализатора C с текущим токеном и положениями во входе. † |
| `input_stream` | `const: @char` | Начало исходного текста C для выделения токенов. † |
| `input_stream_end` | `const: @char` | Конец диапазона исходного текста C. † |
| `string_store` | `@char` | Рабочий буфер строк токенов. † |
| `store_length` | `int` | Вместимость рабочего буфера строк токенов. † |

```c
extern void stb_c_lexer_init ( stb_lexer * lexer , const char * input_stream , const char * input_stream_end , char * string_store , int store_length )
```

**Нативный результат:** `void`.

**Форма вызова [`stb_c_lexer_init`](../image.lm2#L76963):**

```lm2
image\stb\stb_c_lexer_init(input_lexer input_input_stream input_input_stream_end input_string_store input_store_length)
```

**Реализация в заголовке:** [stb_c_lexer.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-298) · [Адаптер LMX: image.lm2:76951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76951)

Источник: [stb_c_lexer.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-297) · [Адаптер LMX: image.lm2:76951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76951) · [stb_c_lexer.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-150) · [Адаптер LMX: image.lm2:76951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76951) · [stb_c_lexer.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-150) · [Адаптер LMX: image.lm2:76951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76951)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_53676c15ead4d085"></a>
## `stb_compress_bc4_block`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@uchar` | Целевое хранилище результата операции. † |
| `src_r_one_byte_per_pixel` | `const: @uchar` | Исходный блок с одним байтом красного канала на пиксель для сжатия BC4. † |

**Тип результата LMX:** `STBDDEF_void`.

```c
STBDDEF void stb_compress_bc4_block ( unsigned char * dest , const unsigned char * src_r_one_byte_per_pixel )
```

**Нативный результат:** `STBDDEF void`.

**Форма вызова [`stb_compress_bc4_block`](../image.lm2#L77962):**

```lm2
image\stb\stb_compress_bc4_block(input_dest input_src_r_one_byte_per_pixel)
```

**Реализация в заголовке:** [stb_dxt.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-619) · [Адаптер LMX: image.lm2:77954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77954)

Источник: [stb_dxt.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-60) · [Адаптер LMX: image.lm2:77954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77954) · [stb_dxt.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-60) · [Адаптер LMX: image.lm2:77954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77954)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_8e54211c2571b933"></a>
## `stb_compress_bc5_block`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@uchar` | Целевое хранилище результата операции. † |
| `src_rg_two_byte_per_pixel` | `const: @uchar` | Исходный блок с байтами красного и зелёного каналов на пиксель для сжатия BC5. † |

**Тип результата LMX:** `STBDDEF_void`.

```c
STBDDEF void stb_compress_bc5_block ( unsigned char * dest , const unsigned char * src_rg_two_byte_per_pixel )
```

**Нативный результат:** `STBDDEF void`.

**Форма вызова [`stb_compress_bc5_block`](../image.lm2#L77974):**

```lm2
image\stb\stb_compress_bc5_block(input_dest input_src_rg_two_byte_per_pixel)
```

**Реализация в заголовке:** [stb_dxt.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-624) · [Адаптер LMX: image.lm2:77966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77966)

Источник: [stb_dxt.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-61) · [Адаптер LMX: image.lm2:77966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77966) · [stb_dxt.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-61) · [Адаптер LMX: image.lm2:77966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77966)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_a195492b4a42878c"></a>
## `stb_compress_dxt_block`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@uchar` | Целевое хранилище результата операции. † |
| `src_rgba_four_bytes_per_pixel` | `const: @uchar` | Исходный блок с четырьмя байтами RGBA на пиксель для сжатия DXT. † |
| `alpha` | `int` | Признак включения альфа-данных в сжатый блок DXT. † |
| `mode` | `int` | Флаги качества и выбора алгоритма сжатия DXT. † |

**Тип результата LMX:** `STBDDEF_void`.

```c
STBDDEF void stb_compress_dxt_block ( unsigned char * dest , const unsigned char * src_rgba_four_bytes_per_pixel , int alpha , int mode )
```

**Нативный результат:** `STBDDEF void`.

**Форма вызова [`stb_compress_dxt_block`](../image.lm2#L77990):**

```lm2
image\stb\stb_compress_dxt_block(input_dest input_src_rgba_four_bytes_per_pixel input_alpha input_mode)
```

**Реализация в заголовке:** [stb_dxt.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-601) · [Адаптер LMX: image.lm2:77979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77979)

Источник: [stb_dxt.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-59) · [Адаптер LMX: image.lm2:77979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77979) · [stb_dxt.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-59) · [Адаптер LMX: image.lm2:77979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77979)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_6da1feb467611d74"></a>
## `stb_div_eucl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value_to_be_divided` | `int` | Делимое операции целочисленного деления. † |
| `value_to_divide_by` | `int` | Делитель операции целочисленного деления. † |

**Тип результата LMX:** `int`.

```c
extern int stb_div_eucl ( int value_to_be_divided , int value_to_divide_by )
```

**Нативный результат:** `int`.

**Форма вызова [`stb_div_eucl`](../image.lm2#L76035):**

```lm2
image\stb\stb_div_eucl(input_value_to_be_divided input_value_to_divide_by)
```

**Реализация в заголовке:** [stb_divide.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-115) · [Адаптер LMX: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76029)

Источник: [stb_divide.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-83) · [Адаптер LMX: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76029)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_39ab95dbb7d5c659"></a>
## `stb_div_floor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value_to_be_divided` | `int` | Делимое операции целочисленного деления. † |
| `value_to_divide_by` | `int` | Делитель операции целочисленного деления. † |

**Тип результата LMX:** `int`.

```c
extern int stb_div_floor ( int value_to_be_divided , int value_to_divide_by )
```

**Нативный результат:** `int`.

**Форма вызова [`stb_div_floor`](../image.lm2#L76041):**

```lm2
image\stb\stb_div_floor(input_value_to_be_divided input_value_to_divide_by)
```

**Реализация в заголовке:** [stb_divide.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-106) · [Адаптер LMX: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76029)

Источник: [stb_divide.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-82) · [Адаптер LMX: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76029)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_39e65f8f6d8fb969"></a>
## `stb_div_trunc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value_to_be_divided` | `int` | Делимое операции целочисленного деления. † |
| `value_to_divide_by` | `int` | Делитель операции целочисленного деления. † |

**Тип результата LMX:** `int`.

```c
extern int stb_div_trunc ( int value_to_be_divided , int value_to_divide_by )
```

**Нативный результат:** `int`.

**Форма вызова [`stb_div_trunc`](../image.lm2#L76047):**

```lm2
image\stb\stb_div_trunc(input_value_to_be_divided input_value_to_divide_by)
```

**Реализация в заголовке:** [stb_divide.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-101) · [Адаптер LMX: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76029)

Источник: [stb_divide.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-81) · [Адаптер LMX: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76029)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_10bb9e9335d8c255"></a>
## `stb_include_file`

Загрузите файл 'filename' и выполните обработку включения string в нем. обратите внимание, что 'filename' открывается напрямую; 'path_to_includes' не используется. Чтобы освободить return value, передайте его в stb_include_free().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `inject` | `const: @char` | Текст, вставляемый обработчиком включений при директиве вставки. † |
| `path_to_includes` | `const: @char` | Каталог разрешения имён включаемых файлов. † |
| `error` | `@[]char` | Целевой буфер сведений об ошибке обработки включений. † |

**Тип результата LMX:** `@char`.

```c
char * stb_include_file ( const char * filename , const char * inject , const char * path_to_includes , char error [ 256 ] )
```

**Нативный результат:** `char *`.

**Форма вызова [`stb_include_file`](../image.lm2#L76096):**

```lm2
image\stb\stb_include_file(input_filename input_inject input_path_to_includes input_error)
```

**Реализация в заголовке:** [stb_include.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-361) · [Адаптер LMX: image.lm2:76085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76085)

Источник: [stb_include.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-76) · [Адаптер LMX: image.lm2:76085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76085) · [stb_include.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-78) · [Адаптер LMX: image.lm2:76085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76085) · [stb_include.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-78) · [Адаптер LMX: image.lm2:76085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76085)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_2fc037672ca2e91b"></a>
## `stb_include_free`

Бесплатные возвратные значения stb_include_xxx

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@char` | Освобождаемый ранее выделенный результат развёртывания включений. † |

```c
void stb_include_free ( char * p )
```

**Нативный результат:** `void`.

**Форма вызова [`stb_include_free`](../image.lm2#L78150):**

```lm2
image\stb\stb_include_free(input_p)
```

**Реализация в заголовке:** [stb_include.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-108) · [Адаптер LMX: image.lm2:78145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78145)

Источник: [stb_include.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-80) · [Адаптер LMX: image.lm2:78145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78145) · [stb_include.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-81) · [Адаптер LMX: image.lm2:78145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78145) · [stb_include.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-81) · [Адаптер LMX: image.lm2:78145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78145)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_c5643ba4d958ca38"></a>
## `stb_include_string`

Выполните обработку включения string 'str'. Чтобы освободить return value, передайте его в stb_include_free().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `inject` | `const: @char` | Текст, вставляемый обработчиком включений при директиве вставки. † |
| `path_to_includes` | `const: @char` | Каталог разрешения имён включаемых файлов. † |
| `filename_for_line_directive` | `const: @char` | Имя исходного файла, выводимое в создаваемых директивах строк. † |
| `error` | `@[]char` | Целевой буфер сведений об ошибке обработки включений. † |

**Тип результата LMX:** `@char`.

```c
char * stb_include_string ( const char * str , const char * inject , const char * path_to_includes , const char * filename_for_line_directive , char error [ 256 ] )
```

**Нативный результат:** `char *`.

**Форма вызова [`stb_include_string`](../image.lm2#L76112):**

```lm2
image\stb\stb_include_string(input_str input_inject input_path_to_includes input_filename_for_line_directive input_error)
```

<a id="worked-capi_c5643ba4d958ca38"></a>
**Пример на LMX · `stb_include_string`**

Сохраним адрес, возвращённый `stb_include_string`, и проверим его перед обращением к данным.

```lm2
@char: address := image\stb\stb_include_string(str inject path_to_includes filename_for_line_directive givenError)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [stb_include.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-266) · [Адаптер LMX: image.lm2:76101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76101)

Источник: [stb_include.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-70) · [Адаптер LMX: image.lm2:76101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76101) · [stb_include.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-71) · [Адаптер LMX: image.lm2:76101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76101) · [stb_include.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-71) · [Адаптер LMX: image.lm2:76101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76101)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_8d28245e2bee953e"></a>
## `stb_include_strings`

Объедините string 'strs' и выполните обработку включения результата. Чтобы освободить return value, передайте его в stb_include_free().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strs` | `const: @@char` | Массив фрагментов входного текста для объединения и обработки. † |
| `count` | `int` | Количество фрагментов входного текста. † |
| `inject` | `const: @char` | Текст, вставляемый обработчиком включений при директиве вставки. † |
| `path_to_includes` | `const: @char` | Каталог разрешения имён включаемых файлов. † |
| `filename_for_line_directive` | `const: @char` | Имя исходного файла, выводимое в создаваемых директивах строк. † |
| `error` | `@[]char` | Целевой буфер сведений об ошибке обработки включений. † |

**Тип результата LMX:** `@char`.

```c
char * stb_include_strings ( const char * * strs , int count , const char * inject , const char * path_to_includes , const char * filename_for_line_directive , char error [ 256 ] )
```

**Нативный результат:** `char *`.

**Форма вызова [`stb_include_strings`](../image.lm2#L76321):**

```lm2
image\stb\stb_include_strings(input_strs input_count input_inject input_path_to_includes input_filename_for_line_directive input_error)
```

**Реализация в заголовке:** [stb_include.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-342) · [Адаптер LMX: image.lm2:76306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76306)

Источник: [stb_include.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-73) · [Адаптер LMX: image.lm2:76306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76306) · [stb_include.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-74) · [Адаптер LMX: image.lm2:76306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76306) · [stb_include.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-74) · [Адаптер LMX: image.lm2:76306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76306)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_a84a54298b712ddd"></a>
## `stb_leakcheck_calloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nelem` | `size_t` | Количество элементов, запрошенных учитываемой операцией calloc. † |
| `sz` | `size_t` | Запрошенный размер выделения памяти либо размер элемента варианта calloc. † |
| `file` | `const: @char` | Имя исходного файла, записываемое для диагностики выделения памяти. † |
| `line` | `int` | Строка исходного кода, записываемая для диагностики выделения памяти. † |

**Тип результата LMX:** `@`.

```c
extern void * stb_leakcheck_calloc ( size_t nelem , size_t sz , const char * file , int line )
```

**Нативный результат:** `void *`.

**Форма вызова [`stb_leakcheck_calloc`](../image.lm2#L78019):**

```lm2
image\stb\stb_leakcheck_calloc(input_nelem input_sz input_file input_line)
```

**Реализация в заголовке:** [stb_leakcheck.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-53) · [Адаптер LMX: image.lm2:78009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78009)

Источник: [stb_leakcheck.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-158) · [Адаптер LMX: image.lm2:78009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78009) · [stb_leakcheck.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-53) · [Адаптер LMX: image.lm2:78009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78009)

**По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_3cbc31fd45903c4e"></a>
## `stb_leakcheck_dumpmem`

### Аргументы

Без аргументов.

```c
extern void stb_leakcheck_dumpmem ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`stb_leakcheck_dumpmem`](../image.lm2#L78073):**

```lm2
image\stb\stb_leakcheck_dumpmem()
```

**Реализация в заголовке:** [stb_leakcheck.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-128) · [Адаптер LMX: image.lm2:78069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78069)

Источник: [stb_leakcheck.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-161) · [Адаптер LMX: image.lm2:78069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78069)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_c2ebc08b984b8042"></a>
## `stb_leakcheck_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Существующее учитываемое выделение памяти для изменения размера или освобождения. † |

```c
extern void stb_leakcheck_free ( void * ptr )
```

**Нативный результат:** `void`.

**Форма вызова [`stb_leakcheck_free`](../image.lm2#L78082):**

```lm2
image\stb\stb_leakcheck_free(input_ptr)
```

**Реализация в заголовке:** [stb_leakcheck.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-62) · [Адаптер LMX: image.lm2:78078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78078)

Источник: [stb_leakcheck.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-160) · [Адаптер LMX: image.lm2:78078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78078) · [stb_leakcheck.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-62) · [Адаптер LMX: image.lm2:78078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78078)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_07a8956af23d230e"></a>
## `stb_leakcheck_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sz` | `size_t` | Запрошенный размер выделения памяти либо размер элемента варианта calloc. † |
| `file` | `const: @char` | Имя исходного файла, записываемое для диагностики выделения памяти. † |
| `line` | `int` | Строка исходного кода, записываемая для диагностики выделения памяти. † |

**Тип результата LMX:** `@`.

```c
extern void * stb_leakcheck_malloc ( size_t sz , const char * file , int line )
```

**Нативный результат:** `void *`.

**Форма вызова [`stb_leakcheck_malloc`](../image.lm2#L78004):**

```lm2
image\stb\stb_leakcheck_malloc(input_sz input_file input_line)
```

**Реализация в заголовке:** [stb_leakcheck.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-38) · [Адаптер LMX: image.lm2:77995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77995)

Источник: [stb_leakcheck.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-157) · [Адаптер LMX: image.lm2:77995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77995) · [stb_leakcheck.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-38) · [Адаптер LMX: image.lm2:77995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77995)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_fe7effb7d0d8e951"></a>
## `stb_leakcheck_realloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Существующее учитываемое выделение памяти для изменения размера или освобождения. † |
| `sz` | `size_t` | Запрошенный размер выделения памяти либо размер элемента варианта calloc. † |
| `file` | `const: @char` | Имя исходного файла, записываемое для диагностики выделения памяти. † |
| `line` | `int` | Строка исходного кода, записываемая для диагностики выделения памяти. † |

**Тип результата LMX:** `@`.

```c
extern void * stb_leakcheck_realloc ( void * ptr , size_t sz , const char * file , int line )
```

**Нативный результат:** `void *`.

**Форма вызова [`stb_leakcheck_realloc`](../image.lm2#L76867):**

```lm2
image\stb\stb_leakcheck_realloc(input_ptr input_sz input_file input_line)
```

**Реализация в заголовке:** [stb_leakcheck.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-80) · [Адаптер LMX: image.lm2:76856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76856)

Источник: [stb_leakcheck.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-159) · [Адаптер LMX: image.lm2:76856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76856) · [stb_leakcheck.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-80) · [Адаптер LMX: image.lm2:76856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76856)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_fb06337e95c622d7"></a>
## `stb_mod_eucl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value_to_be_divided` | `int` | Делимое операции целочисленного деления. † |
| `value_to_divide_by` | `int` | Делитель операции целочисленного деления. † |

**Тип результата LMX:** `int`.

```c
extern int stb_mod_eucl ( int value_to_be_divided , int value_to_divide_by )
```

**Нативный результат:** `int`.

**Форма вызова [`stb_mod_eucl`](../image.lm2#L76053):**

```lm2
image\stb\stb_mod_eucl(input_value_to_be_divided input_value_to_divide_by)
```

<a id="worked-capi_fb06337e95c622d7"></a>
**Пример на LMX · `stb_mod_eucl`**

Сверим ответ `stb_mod_eucl` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := image\stb\stb_mod_eucl(value_to_be_divided value_to_divide_by)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация в заголовке:** [stb_divide.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-138) · [Адаптер LMX: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76029)

Источник: [stb_divide.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-86) · [Адаптер LMX: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76029)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_cf6cf2931639ebc3"></a>
## `stb_mod_floor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value_to_be_divided` | `int` | Делимое операции целочисленного деления. † |
| `value_to_divide_by` | `int` | Делитель операции целочисленного деления. † |

**Тип результата LMX:** `int`.

```c
extern int stb_mod_floor ( int value_to_be_divided , int value_to_divide_by )
```

**Нативный результат:** `int`.

**Форма вызова [`stb_mod_floor`](../image.lm2#L76059):**

```lm2
image\stb\stb_mod_floor(input_value_to_be_divided input_value_to_divide_by)
```

**Реализация в заголовке:** [stb_divide.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-129) · [Адаптер LMX: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76029)

Источник: [stb_divide.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-85) · [Адаптер LMX: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76029)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_5b1fcd9f44886e77"></a>
## `stb_mod_trunc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value_to_be_divided` | `int` | Делимое операции целочисленного деления. † |
| `value_to_divide_by` | `int` | Делитель операции целочисленного деления. † |

**Тип результата LMX:** `int`.

```c
extern int stb_mod_trunc ( int value_to_be_divided , int value_to_divide_by )
```

**Нативный результат:** `int`.

**Форма вызова [`stb_mod_trunc`](../image.lm2#L76065):**

```lm2
image\stb\stb_mod_trunc(input_value_to_be_divided input_value_to_divide_by)
```

**Реализация в заголовке:** [stb_divide.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-124) · [Адаптер LMX: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76029)

Источник: [stb_divide.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-84) · [Адаптер LMX: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76029)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_f1c35c9c4e3f33b4"></a>
## `stb_perlin_fbm_noise3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата выборки шума по оси x. † |
| `y` | `float` | Координата выборки шума по оси y. † |
| `z` | `float` | Координата выборки шума по оси z. † |
| `lacunarity` | `float` | Множитель частоты между последовательными октавами шума. † |
| `gain` | `float` | Множитель амплитуды между последовательными октавами шума. † |
| `octaves` | `int` | Количество объединяемых октав шума. † |

**Тип результата LMX:** `float`.

```c
extern float stb_perlin_fbm_noise3 ( float x , float y , float z , float lacunarity , float gain , int octaves )
```

**Нативный результат:** `float`.

**Форма вызова [`stb_perlin_fbm_noise3`](../math.lm2#L39900):**

```lm2
math\stb\stb_perlin_fbm_noise3(input_x input_y input_z input_lacunarity input_gain input_octaves)
```

**Реализация в заголовке:** [stb_perlin.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-445) · [Адаптер LMX: math.lm2:39889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39889)

Источник: [stb_perlin.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:39889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39889) · [stb_perlin.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:39889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39889)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Шум Перлина](https://ru.wikipedia.org/wiki/%D0%A8%D1%83%D0%BC_%D0%9F%D0%B5%D1%80%D0%BB%D0%B8%D0%BD%D0%B0) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_43db81fc6c524cbf"></a>
## `stb_perlin_noise3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата выборки шума по оси x. † |
| `y` | `float` | Координата выборки шума по оси y. † |
| `z` | `float` | Координата выборки шума по оси z. † |
| `x_wrap` | `int` | Период повторения шума по оси x. † |
| `y_wrap` | `int` | Период повторения шума по оси y. † |
| `z_wrap` | `int` | Период повторения шума по оси z. † |

**Тип результата LMX:** `float`.

```c
extern float stb_perlin_noise3 ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap )
```

**Нативный результат:** `float`.

**Форма вызова [`stb_perlin_noise3`](../math.lm2#L39926):**

```lm2
math\stb\stb_perlin_noise3(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap)
```

**Реализация в заголовке:** [stb_perlin.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-410) · [Адаптер LMX: math.lm2:39915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39915)

Источник: [stb_perlin.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:39915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39915) · [stb_perlin.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:39915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39915)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Шум Перлина](https://ru.wikipedia.org/wiki/%D0%A8%D1%83%D0%BC_%D0%9F%D0%B5%D1%80%D0%BB%D0%B8%D0%BD%D0%B0) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_31e77bc04acc5963"></a>
## `stb_perlin_noise3_derivatives`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата выборки шума по оси x. † |
| `y` | `float` | Координата выборки шума по оси y. † |
| `z` | `float` | Координата выборки шума по оси z. † |
| `x_wrap` | `int` | Период повторения шума по оси x. † |
| `y_wrap` | `int` | Период повторения шума по оси y. † |
| `z_wrap` | `int` | Период повторения шума по оси z. † |
| `seed` | `int` | Начальное значение, выбирающее вариант детерминированного шума. † |
| `dx` | `@float` | Место возврата производной шума по оси x. † |
| `dy` | `@float` | Место возврата производной шума по оси y. † |
| `dz` | `@float` | Место возврата производной шума по оси z. † |

**Тип результата LMX:** `float`.

```c
extern float stb_perlin_noise3_derivatives ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap , int seed , float * dx , float * dy , float * dz )
```

**Нативный результат:** `float`.

**Форма вызова [`stb_perlin_noise3_derivatives`](../math.lm2#L39964):**

```lm2
math\stb\stb_perlin_noise3_derivatives(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap input_seed input_dx input_dy input_dz)
```

**Реализация в заголовке:** [stb_perlin.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-367) · [Адаптер LMX: math.lm2:39948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39948)

Источник: [stb_perlin.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:39948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39948) · [stb_perlin.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:39948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39948)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Шум Перлина](https://ru.wikipedia.org/wiki/%D0%A8%D1%83%D0%BC_%D0%9F%D0%B5%D1%80%D0%BB%D0%B8%D0%BD%D0%B0) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1ce1760ce1111811"></a>
## `stb_perlin_noise3_seed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата выборки шума по оси x. † |
| `y` | `float` | Координата выборки шума по оси y. † |
| `z` | `float` | Координата выборки шума по оси z. † |
| `x_wrap` | `int` | Период повторения шума по оси x. † |
| `y_wrap` | `int` | Период повторения шума по оси y. † |
| `z_wrap` | `int` | Период повторения шума по оси z. † |
| `seed` | `int` | Начальное значение, выбирающее вариант детерминированного шума. † |

**Тип результата LMX:** `float`.

```c
extern float stb_perlin_noise3_seed ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap , int seed )
```

**Нативный результат:** `float`.

**Форма вызова [`stb_perlin_noise3_seed`](../math.lm2#L39943):**

```lm2
math\stb\stb_perlin_noise3_seed(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap input_seed)
```

**Реализация в заголовке:** [stb_perlin.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-415) · [Адаптер LMX: math.lm2:39931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39931)

Источник: [stb_perlin.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-117) · [Адаптер LMX: math.lm2:39931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39931) · [stb_perlin.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-117) · [Адаптер LMX: math.lm2:39931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39931)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Шум Перлина](https://ru.wikipedia.org/wiki/%D0%A8%D1%83%D0%BC_%D0%9F%D0%B5%D1%80%D0%BB%D0%B8%D0%BD%D0%B0) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_83d6ee6775c718ed"></a>
## `stb_perlin_noise3_wrap_nonpow2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата выборки шума по оси x. † |
| `y` | `float` | Координата выборки шума по оси y. † |
| `z` | `float` | Координата выборки шума по оси z. † |
| `x_wrap` | `int` | Период повторения шума по оси x. † |
| `y_wrap` | `int` | Период повторения шума по оси y. † |
| `z_wrap` | `int` | Период повторения шума по оси z. † |
| `seed` | `uchar` | Начальное значение, выбирающее вариант детерминированного шума. † |

**Тип результата LMX:** `float`.

```c
extern float stb_perlin_noise3_wrap_nonpow2 ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap , unsigned char seed )
```

**Нативный результат:** `float`.

**Форма вызова [`stb_perlin_noise3_wrap_nonpow2`](../math.lm2#L39982):**

```lm2
math\stb\stb_perlin_noise3_wrap_nonpow2(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap input_seed)
```

**Реализация в заголовке:** [stb_perlin.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-420) · [Адаптер LMX: math.lm2:39969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39969)

Источник: [stb_perlin.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:39969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39969) · [stb_perlin.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:39969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39969)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Шум Перлина](https://ru.wikipedia.org/wiki/%D0%A8%D1%83%D0%BC_%D0%9F%D0%B5%D1%80%D0%BB%D0%B8%D0%BD%D0%B0) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_6193233e15f55521"></a>
## `stb_perlin_ridge_noise3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата выборки шума по оси x. † |
| `y` | `float` | Координата выборки шума по оси y. † |
| `z` | `float` | Координата выборки шума по оси z. † |
| `lacunarity` | `float` | Множитель частоты между последовательными октавами шума. † |
| `gain` | `float` | Множитель амплитуды между последовательными октавами шума. † |
| `offset` | `float` | Смещение при формировании вклада гребневого шума. † |
| `octaves` | `int` | Количество объединяемых октав шума. † |

**Тип результата LMX:** `float`.

```c
extern float stb_perlin_ridge_noise3 ( float x , float y , float z , float lacunarity , float gain , float offset , int octaves )
```

**Нативный результат:** `float`.

**Форма вызова [`stb_perlin_ridge_noise3`](../math.lm2#L39884):**

```lm2
math\stb\stb_perlin_ridge_noise3(input_x input_y input_z input_lacunarity input_gain input_offset input_octaves)
```

**Реализация в заголовке:** [stb_perlin.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-425) · [Адаптер LMX: math.lm2:39872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39872)

Источник: [stb_perlin.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-120) · [Адаптер LMX: math.lm2:39872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39872) · [stb_perlin.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-120) · [Адаптер LMX: math.lm2:39872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39872)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Шум Перлина](https://ru.wikipedia.org/wiki/%D0%A8%D1%83%D0%BC_%D0%9F%D0%B5%D1%80%D0%BB%D0%B8%D0%BD%D0%B0) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_8740dbae905613df"></a>
## `stb_perlin_turbulence_noise3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата выборки шума по оси x. † |
| `y` | `float` | Координата выборки шума по оси y. † |
| `z` | `float` | Координата выборки шума по оси z. † |
| `lacunarity` | `float` | Множитель частоты между последовательными октавами шума. † |
| `gain` | `float` | Множитель амплитуды между последовательными октавами шума. † |
| `octaves` | `int` | Количество объединяемых октав шума. † |

**Тип результата LMX:** `float`.

```c
extern float stb_perlin_turbulence_noise3 ( float x , float y , float z , float lacunarity , float gain , int octaves )
```

**Нативный результат:** `float`.

**Форма вызова [`stb_perlin_turbulence_noise3`](../math.lm2#L39910):**

```lm2
math\stb\stb_perlin_turbulence_noise3(input_x input_y input_z input_lacunarity input_gain input_octaves)
```

<a id="worked-capi_8740dbae905613df"></a>
**Пример на LMX · `stb_perlin_turbulence_noise3`**

Измерим отклонение результата `stb_perlin_turbulence_noise3` от опорного значения `reference`.

```lm2
float:
    observed := math\stb\stb_perlin_turbulence_noise3(x y z lacunarity gain octaves)
    difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация в заголовке:** [stb_perlin.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-460) · [Адаптер LMX: math.lm2:39889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39889)

Источник: [stb_perlin.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:39889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39889) · [stb_perlin.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:39889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39889)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Шум Перлина](https://ru.wikipedia.org/wiki/%D0%A8%D1%83%D0%BC_%D0%9F%D0%B5%D1%80%D0%BB%D0%B8%D0%BD%D0%B0) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_9c40e5826bd2e1d6"></a>
## `stbcc_get_unique_id`

получить уникальный идентификатор подключенного компонента, в котором он находится; он не обязательно маленький, вам понадобится hash table или что-то еще, чтобы переназначить его (или просто используйте

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@stbcc_grid` | Сетка связности, содержащая открытые ячейки и связные области. † |
| `x` | `int` | Координата ячейки сетки по оси x. † |
| `y` | `int` | Координата ячейки сетки по оси y. † |

**Тип результата LMX:** `uint`.

```c
extern unsigned int stbcc_get_unique_id ( stbcc_grid * g , int x , int y )
```

**Нативный результат:** `unsigned int`.

**Форма вызова [`stbcc_get_unique_id`](../image.lm2#L76991):**

```lm2
image\stb\stbcc_get_unique_id(input_g input_x input_y)
```

**Реализация в заголовке:** [stb_connected_components.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-297) · [Адаптер LMX: image.lm2:76981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76981)

Источник: [stb_connected_components.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-133) · [Адаптер LMX: image.lm2:76981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76981) · [stb_connected_components.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-135) · [Адаптер LMX: image.lm2:76981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76981) · [stb_connected_components.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-135) · [Адаптер LMX: image.lm2:76981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76981)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_f4f68748e9e2c5b4"></a>
## `stbcc_grid_sizeof`

///////////////////////////////////////////////////////////////////////////////////////

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
extern size_t stbcc_grid_sizeof ( void )
```

**Нативный результат:** `size_t`.

**Форма вызова [`stbcc_grid_sizeof`](../image.lm2#L78066):**

```lm2
image\stb\stbcc_grid_sizeof()
```

<a id="worked-capi_f4f68748e9e2c5b4"></a>
**Пример на LMX · `stbcc_grid_sizeof`**

Сравним результат `stbcc_grid_sizeof` с порогом 16, включая саму границу.

```lm2
size_t: measured := image\stb\stbcc_grid_sizeof()
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

<details>
<summary>Подробности из документации библиотеки</summary>

инициализация

вы выделяете structure данных сетки под этот размер (обратите внимание, что она будет очень большой!!!)

</details>

**Реализация в заголовке:** [stb_connected_components.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-583) · [Адаптер LMX: image.lm2:78060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78060)

Источник: [stb_connected_components.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-95) · [Адаптер LMX: image.lm2:78060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78060) · [stb_connected_components.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-101) · [Адаптер LMX: image.lm2:78060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78060)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_467a2d02c0bdd49f"></a>
## `stbcc_init_grid`

инициализировать сетку, значение карты [] равно 0 = проходимо, не-0 является сплошным

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@stbcc_grid` | Сетка связности, содержащая открытые ячейки и связные области. † |
| `map` | `@uchar` | Исходная карта занятости для инициализации связности сетки. † |
| `w` | `int` | Ширина сетки в ячейках. † |
| `h` | `int` | Высота сетки в ячейках. † |

```c
extern void stbcc_init_grid ( stbcc_grid * g , unsigned char * map , int w , int h )
```

**Нативный результат:** `void`.

**Форма вызова [`stbcc_init_grid`](../image.lm2#L77036):**

```lm2
image\stb\stbcc_init_grid(input_g input_map input_w input_h)
```

**Реализация в заголовке:** [stb_connected_components.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-588) · [Адаптер LMX: image.lm2:77026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77026)

Источник: [stb_connected_components.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-103) · [Адаптер LMX: image.lm2:77026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77026) · [stb_connected_components.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-104) · [Адаптер LMX: image.lm2:77026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77026) · [stb_connected_components.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-104) · [Адаптер LMX: image.lm2:77026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77026)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_10bfab31d13a94a6"></a>
## `stbcc_query_grid_node_connection`

запрос, достижимы ли два квадрата сетки друг от друга

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@stbcc_grid` | Сетка связности, содержащая открытые ячейки и связные области. † |
| `x1` | `int` | Координата ячейки сетки по оси x. † |
| `y1` | `int` | Координата ячейки сетки по оси y. † |
| `x2` | `int` | Координата ячейки сетки по оси x. † |
| `y2` | `int` | Координата ячейки сетки по оси y. † |

**Тип результата LMX:** `int`.

```c
extern int stbcc_query_grid_node_connection ( stbcc_grid * g , int x1 , int y1 , int x2 , int y2 )
```

**Нативный результат:** `int`.

**Форма вызова [`stbcc_query_grid_node_connection`](../image.lm2#L77021):**

```lm2
image\stb\stbcc_query_grid_node_connection(input_g input_x1 input_y1 input_x2 input_y2)
```

**Реализация в заголовке:** [stb_connected_components.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-273) · [Адаптер LMX: image.lm2:77010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77010)

Источник: [stb_connected_components.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-116) · [Адаптер LMX: image.lm2:77010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77010) · [stb_connected_components.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-117) · [Адаптер LMX: image.lm2:77010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77010) · [stb_connected_components.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-117) · [Адаптер LMX: image.lm2:77010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77010)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_f782f266dbbe23e2"></a>
## `stbcc_query_grid_open`

запросить structure данных сетки, является ли данный квадрат открытым или нет

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@stbcc_grid` | Сетка связности, содержащая открытые ячейки и связные области. † |
| `x` | `int` | Координата ячейки сетки по оси x. † |
| `y` | `int` | Координата ячейки сетки по оси y. † |

**Тип результата LMX:** `int`.

```c
extern int stbcc_query_grid_open ( stbcc_grid * g , int x , int y )
```

**Нативный результат:** `int`.

**Форма вызова [`stbcc_query_grid_open`](../image.lm2#L76977):**

```lm2
image\stb\stbcc_query_grid_open(input_g input_x input_y)
```

**Реализация в заголовке:** [stb_connected_components.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-292) · [Адаптер LMX: image.lm2:76968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76968)

Источник: [stb_connected_components.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-130) · [Адаптер LMX: image.lm2:76968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76968) · [stb_connected_components.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-131) · [Адаптер LMX: image.lm2:76968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76968) · [stb_connected_components.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-131) · [Адаптер LMX: image.lm2:76968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76968)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_487151b028e10e0b"></a>
## `stbcc_update_batch_begin`

///////////////////////////////////////////////////////////////////////////////////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@stbcc_grid` | Сетка связности, содержащая открытые ячейки и связные области. † |

```c
extern void stbcc_update_batch_begin ( stbcc_grid * g )
```

**Нативный результат:** `void`.

**Форма вызова [`stbcc_update_batch_begin`](../image.lm2#L78187):**

```lm2
image\stb\stbcc_update_batch_begin(input_g)
```

<details>
<summary>Подробности из документации библиотеки</summary>

бонусные function

оберните несколько вызовов stbcc_update_grid в эти function, чтобы более эффективно вычислять несколько обновлений; не могу делать запросы внутри пакета

</details>

**Реализация в заголовке:** [stb_connected_components.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-570) · [Адаптер LMX: image.lm2:78182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78182)

Источник: [stb_connected_components.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-120) · [Адаптер LMX: image.lm2:78182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78182) · [stb_connected_components.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-127) · [Адаптер LMX: image.lm2:78182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78182) · [stb_connected_components.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-127) · [Адаптер LMX: image.lm2:78182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78182)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_bec6d8d551a229a3"></a>
## `stbcc_update_batch_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@stbcc_grid` | Сетка связности, содержащая открытые ячейки и связные области. † |

```c
extern void stbcc_update_batch_end ( stbcc_grid * g )
```

**Нативный результат:** `void`.

**Форма вызова [`stbcc_update_batch_end`](../image.lm2#L78192):**

```lm2
image\stb\stbcc_update_batch_end(input_g)
```

**Реализация в заголовке:** [stb_connected_components.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-576) · [Адаптер LMX: image.lm2:78182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78182)

Источник: [stb_connected_components.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-128) · [Адаптер LMX: image.lm2:78182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78182) · [stb_connected_components.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-128) · [Адаптер LMX: image.lm2:78182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78182)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_becf28a738447ad2"></a>
## `stbcc_update_grid`

///////////////////////////////////////////////////////////////////////////////////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@stbcc_grid` | Сетка связности, содержащая открытые ячейки и связные области. † |
| `x` | `int` | Координата ячейки сетки по оси x. † |
| `y` | `int` | Координата ячейки сетки по оси y. † |
| `solid` | `int` | Признак занятой, непроходимой ячейки после обновления. † |

```c
extern void stbcc_update_grid ( stbcc_grid * g , int x , int y , int solid )
```

**Нативный результат:** `void`.

**Форма вызова [`stbcc_update_grid`](../image.lm2#L77005):**

```lm2
image\stb\stbcc_update_grid(input_g input_x input_y input_solid)
```

<details>
<summary>Подробности из документации библиотеки</summary>

основной функционал

обновить состояние квадрата сетки, 0 = проходимо, не-0 твердое, я могу добавить пакетное обновление, если это необходимо

</details>

**Реализация в заголовке:** [stb_connected_components.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-529) · [Адаптер LMX: image.lm2:76996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76996)

Источник: [stb_connected_components.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-107) · [Адаптер LMX: image.lm2:76996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76996) · [stb_connected_components.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-114) · [Адаптер LMX: image.lm2:76996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76996) · [stb_connected_components.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-114) · [Адаптер LMX: image.lm2:76996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76996)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_5af6aae7126dd558"></a>
## `stbds_arrfreef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@` | Память динамического массива или хеш-таблицы, используемая этой операцией. † |

```c
extern void stbds_arrfreef ( void * a )
```

**Нативный результат:** `void`.

**Форма вызова [`stbds_arrfreef`](../seq.lm2#L5760):**

```lm2
seq\stb\stbds_arrfreef(input_a)
```

**Реализация в заголовке:** [stb_ds.h:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-855) · [Адаптер LMX: seq.lm2:5756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5756)

Источник: [stb_ds.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-535) · [Адаптер LMX: seq.lm2:5756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5756) · [stb_ds.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-535) · [Адаптер LMX: seq.lm2:5756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5756)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1c35c966fdd19f62"></a>
## `stbds_arrgrowf`

Реализация stbds_arr

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@` | Память динамического массива или хеш-таблицы, используемая этой операцией. † |
| `elemsize` | `size_t` | Размер элемента массива или записи хеш-таблицы в байтах. † |
| `addlen` | `size_t` | Количество дополнительно запрашиваемых элементов массива. † |
| `min_cap` | `size_t` | Минимально требуемая вместимость динамического массива. † |

**Тип результата LMX:** `@`.

```c
extern void * stbds_arrgrowf ( void * a , size_t elemsize , size_t addlen , size_t min_cap )
```

**Нативный результат:** `void *`.

**Форма вызова [`stbds_arrgrowf`](../seq.lm2#L5706):**

```lm2
seq\stb\stbds_arrgrowf(input_a input_elemsize input_addlen input_min_cap)
```

<details>
<summary>Подробности из документации библиотеки</summary>

int *prev_allocs[65536];
int num_prev;

</details>

**Реализация в заголовке:** [stb_ds.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-819) · [Адаптер LMX: seq.lm2:5696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5696)

Источник: [stb_ds.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-812) · [Адаптер LMX: seq.lm2:5696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5696) · [stb_ds.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-534) · [Адаптер LMX: seq.lm2:5696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5696) · [stb_ds.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-534) · [Адаптер LMX: seq.lm2:5696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5696)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_6211526ca91c9657"></a>
## `stbds_hash_bytes`

это хеш-function, используемые внутри, если вы хотите их протестировать или использовать для других целей.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | Исходные байты, для которых вычисляется хеш. † |
| `len` | `size_t` | Количество исходных байтов, включаемых в хеш. † |
| `seed` | `size_t` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t stbds_hash_bytes ( void * p , size_t len , size_t seed )
```

**Нативный результат:** `size_t`.

**Форма вызова [`stbds_hash_bytes`](../seq.lm2#L5691):**

```lm2
seq\stb\stbds_hash_bytes(input_p input_len input_seed)
```

**Реализация в заголовке:** [stb_ds.h:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1173) · [Адаптер LMX: seq.lm2:5682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5682)

Источник: [stb_ds.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-517) · [Адаптер LMX: seq.lm2:5682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5682) · [stb_ds.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-518) · [Адаптер LMX: seq.lm2:5682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5682) · [stb_ds.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-518) · [Адаптер LMX: seq.lm2:5682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5682)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_bcca1658f75dc7f9"></a>
## `stbds_hash_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `seed` | `size_t` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t stbds_hash_string ( char * str , size_t seed )
```

**Нативный результат:** `size_t`.

**Форма вызова [`stbds_hash_string`](../seq.lm2#L5718):**

```lm2
seq\stb\stbds_hash_string(input_str input_seed)
```

**Реализация в заголовке:** [stb_ds.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1072) · [Адаптер LMX: seq.lm2:5711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5711)

Источник: [stb_ds.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-519) · [Адаптер LMX: seq.lm2:5711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5711)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_54e384ec538dab20"></a>
## `stbds_hmdel_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@` | Память динамического массива или хеш-таблицы, используемая этой операцией. † |
| `elemsize` | `size_t` | Размер элемента массива или записи хеш-таблицы в байтах. † |
| `key` | `const: @` | Значение ключа для поиска, вставки или удаления записи хеш-таблицы. † |
| `keysize` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `keyoffset` | `size_t` | Смещение ключа в байтах внутри записи таблицы. † |
| `mode` | `int` | Режим ключа или хранения строк в операции хеш-таблицы. † |

**Тип результата LMX:** `@`.

```c
extern void * stbds_hmdel_key ( void * a , size_t elemsize , const void * key , size_t keysize , size_t keyoffset , int mode )
```

**Нативный результат:** `void *`.

**Форма вызова [`stbds_hmdel_key`](../seq.lm2#L5677):**

```lm2
seq\stb\stbds_hmdel_key(input_a input_elemsize input_key input_keysize input_keyoffset input_mode)
```

**Реализация в заголовке:** [stb_ds.h:1512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1512) · [Адаптер LMX: seq.lm2:5663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5663)

Источник: [stb_ds.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-541) · [Адаптер LMX: seq.lm2:5663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5663) · [stb_ds.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-541) · [Адаптер LMX: seq.lm2:5663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5663)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_e05defe3141c41e9"></a>
## `stbds_hmfree_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | Освобождаемое выделение памяти хеш-таблицы. † |
| `elemsize` | `size_t` | Размер элемента массива или записи хеш-таблицы в байтах. † |

```c
extern void stbds_hmfree_func ( void * p , size_t elemsize )
```

**Нативный результат:** `void`.

**Форма вызова [`stbds_hmfree_func`](../seq.lm2#L5611):**

```lm2
seq\stb\stbds_hmfree_func(input_p input_elemsize)
```

**Реализация в заголовке:** [stb_ds.h:1273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1273) · [Адаптер LMX: seq.lm2:5605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5605)

Источник: [stb_ds.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-536) · [Адаптер LMX: seq.lm2:5605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5605) · [stb_ds.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-536) · [Адаптер LMX: seq.lm2:5605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5605)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_f794267d886a135f"></a>
## `stbds_hmget_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@` | Память динамического массива или хеш-таблицы, используемая этой операцией. † |
| `elemsize` | `size_t` | Размер элемента массива или записи хеш-таблицы в байтах. † |
| `key` | `const: @` | Значение ключа для поиска, вставки или удаления записи хеш-таблицы. † |
| `keysize` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `mode` | `int` | Режим ключа или хранения строк в операции хеш-таблицы. † |

**Тип результата LMX:** `@`.

```c
extern void * stbds_hmget_key ( void * a , size_t elemsize , const void * key , size_t keysize , int mode )
```

**Нативный результат:** `void *`.

**Форма вызова [`stbds_hmget_key`](../seq.lm2#L5629):**

```lm2
seq\stb\stbds_hmget_key(input_a input_elemsize input_key input_keysize input_mode)
```

**Реализация в заголовке:** [stb_ds.h:1362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1362) · [Адаптер LMX: seq.lm2:5616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5616)

Источник: [stb_ds.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-537) · [Адаптер LMX: seq.lm2:5616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5616) · [stb_ds.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-537) · [Адаптер LMX: seq.lm2:5616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5616)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_5ddb6bd12218d75c"></a>
## `stbds_hmget_key_ts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@` | Память динамического массива или хеш-таблицы, используемая этой операцией. † |
| `elemsize` | `size_t` | Размер элемента массива или записи хеш-таблицы в байтах. † |
| `key` | `const: @` | Значение ключа для поиска, вставки или удаления записи хеш-таблицы. † |
| `keysize` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `temp` | `@ptrdiff_t` | Временное место результата потокобезопасного поиска в хеш-таблице. † |
| `mode` | `int` | Режим ключа или хранения строк в операции хеш-таблицы. † |

**Тип результата LMX:** `@`.

```c
extern void * stbds_hmget_key_ts ( void * a , size_t elemsize , const void * key , size_t keysize , ptrdiff_t * temp , int mode )
```

**Нативный результат:** `void *`.

**Форма вызова [`stbds_hmget_key_ts`](../seq.lm2#L5658):**

```lm2
seq\stb\stbds_hmget_key_ts(input_a input_elemsize input_key input_keysize input_temp input_mode)
```

**Реализация в заголовке:** [stb_ds.h:1327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1327) · [Адаптер LMX: seq.lm2:5643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5643)

Источник: [stb_ds.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-538) · [Адаптер LMX: seq.lm2:5643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5643) · [stb_ds.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-538) · [Адаптер LMX: seq.lm2:5643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5643)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_9d091ee7573457a6"></a>
## `stbds_hminit_impl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@` | Память динамического массива или хеш-таблицы, используемая этой операцией. † |
| `elemsize` | `size_t` | Размер элемента массива или записи хеш-таблицы в байтах. † |

**Тип результата LMX:** `@`.

```c
extern void * stbds_hminit_impl ( void * a , size_t elemsize )
```

**Нативный результат:** `void *`.

**Форма вызова [`stbds_hminit_impl`](../seq.lm2#L5595):**

```lm2
seq\stb\stbds_hminit_impl(input_a input_elemsize)
```

**Реализация в заголовке:** [stb_ds.h:1349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1349) · [Адаптер LMX: seq.lm2:5588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5588)

Источник: [stb_ds.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-543) · [Адаптер LMX: seq.lm2:5588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5588) · [stb_ds.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-543) · [Адаптер LMX: seq.lm2:5588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5588)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1f2a5c9bca062d35"></a>
## `stbds_hmput_default`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@` | Память динамического массива или хеш-таблицы, используемая этой операцией. † |
| `elemsize` | `size_t` | Размер элемента массива или записи хеш-таблицы в байтах. † |

**Тип результата LMX:** `@`.

```c
extern void * stbds_hmput_default ( void * a , size_t elemsize )
```

**Нативный результат:** `void *`.

**Форма вызова [`stbds_hmput_default`](../seq.lm2#L5601):**

```lm2
seq\stb\stbds_hmput_default(input_a input_elemsize)
```

**Реализация в заголовке:** [stb_ds.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1376) · [Адаптер LMX: seq.lm2:5588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5588)

Источник: [stb_ds.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-539) · [Адаптер LMX: seq.lm2:5588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5588) · [stb_ds.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-539) · [Адаптер LMX: seq.lm2:5588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5588)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_657ae7af41d95dd2"></a>
## `stbds_hmput_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@` | Память динамического массива или хеш-таблицы, используемая этой операцией. † |
| `elemsize` | `size_t` | Размер элемента массива или записи хеш-таблицы в байтах. † |
| `key` | `const: @` | Значение ключа для поиска, вставки или удаления записи хеш-таблицы. † |
| `keysize` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `mode` | `int` | Режим ключа или хранения строк в операции хеш-таблицы. † |

**Тип результата LMX:** `@`.

```c
extern void * stbds_hmput_key ( void * a , size_t elemsize , const void * key , size_t keysize , int mode )
```

**Нативный результат:** `void *`.

**Форма вызова [`stbds_hmput_key`](../seq.lm2#L5638):**

```lm2
seq\stb\stbds_hmput_key(input_a input_elemsize input_key input_keysize input_mode)
```

**Реализация в заголовке:** [stb_ds.h:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1393) · [Адаптер LMX: seq.lm2:5616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5616)

Источник: [stb_ds.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-540) · [Адаптер LMX: seq.lm2:5616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5616) · [stb_ds.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-540) · [Адаптер LMX: seq.lm2:5616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5616)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_5bd3b03bb8fc2135"></a>
## `stbds_rand_seed`

для защиты от злоумышленников задайте в библиотеке случайное число, хотя бы time(), но лучше чем сильнее

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `size_t` | Начальное значение, примешиваемое к вычислению хеша. † |

```c
extern void stbds_rand_seed ( size_t seed )
```

**Нативный результат:** `void`.

**Форма вызова [`stbds_rand_seed`](../seq.lm2#L5779):**

```lm2
seq\stb\stbds_rand_seed(input_seed)
```

**Реализация в заголовке:** [stb_ds.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-907) · [Адаптер LMX: seq.lm2:5774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5774)

Источник: [stb_ds.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-514) · [Адаптер LMX: seq.lm2:5774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5774) · [stb_ds.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-515) · [Адаптер LMX: seq.lm2:5774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5774)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1c0923d7e39681fe"></a>
## `stbds_shmode_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `elemsize` | `size_t` | Размер элемента массива или записи хеш-таблицы в байтах. † |
| `mode` | `int` | Режим ключа или хранения строк в операции хеш-таблицы. † |

**Тип результата LMX:** `@`.

```c
extern void * stbds_shmode_func ( size_t elemsize , int mode )
```

**Нативный результат:** `void *`.

**Форма вызова [`stbds_shmode_func`](../seq.lm2#L5742):**

```lm2
seq\stb\stbds_shmode_func(input_elemsize input_mode)
```

**Реализация в заголовке:** [stb_ds.h:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1501) · [Адаптер LMX: seq.lm2:5735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5735)

Источник: [stb_ds.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-542) · [Адаптер LMX: seq.lm2:5735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5735) · [stb_ds.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-542) · [Адаптер LMX: seq.lm2:5735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5735)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_c0df1e39f82fde06"></a>
## `stbds_stralloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@stbds_string_arena` | Состояние строковой арены для выделения или сброса сохранённых строк. † |
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@char`.

```c
extern char * stbds_stralloc ( stbds_string_arena * a , char * str )
```

**Нативный результат:** `char *`.

**Форма вызова [`stbds_stralloc`](../seq.lm2#L5730):**

```lm2
seq\stb\stbds_stralloc(input_a input_str)
```

**Реализация в заголовке:** [stb_ds.h:1591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1591) · [Адаптер LMX: seq.lm2:5723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5723)

Источник: [stb_ds.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-523) · [Адаптер LMX: seq.lm2:5723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5723) · [stb_ds.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-523) · [Адаптер LMX: seq.lm2:5723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5723)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_893096e1f030d522"></a>
## `stbds_strreset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@stbds_string_arena` | Состояние строковой арены для выделения или сброса сохранённых строк. † |

```c
extern void stbds_strreset ( stbds_string_arena * a )
```

**Нативный результат:** `void`.

**Форма вызова [`stbds_strreset`](../seq.lm2#L5769):**

```lm2
seq\stb\stbds_strreset(input_a)
```

**Реализация в заголовке:** [stb_ds.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1639) · [Адаптер LMX: seq.lm2:5765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5765)

Источник: [stb_ds.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-524) · [Адаптер LMX: seq.lm2:5765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5765) · [stb_ds.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-524) · [Адаптер LMX: seq.lm2:5765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5765)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_361fda3e73429a48"></a>
## `stbds_unit_tests`

нужно #define STBDS_UNIT_TESTS, чтобы вызвать это

### Аргументы

Без аргументов.

```c
extern void stbds_unit_tests ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`stbds_unit_tests`](../seq.lm2#L5751):**

```lm2
seq\stb\stbds_unit_tests()
```

**Реализация в заголовке:** [stb_ds.h:1682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1682) · [Адаптер LMX: seq.lm2:5746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5746)

Источник: [stb_ds.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-526) · [Адаптер LMX: seq.lm2:5746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5746) · [stb_ds.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-527) · [Адаптер LMX: seq.lm2:5746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5746)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1a428404bb9918e3"></a>
## `stbhw_build_tileset_from_image`

создайте набор плиток из изображения, соответствующего шаблону, созданному этой библиотекой. (вы выделяете memory для stbhw_tileset, и function заполняет ее; memory для отдельных плиток — malloc()ed). возвращает ненулевое значение в случае успеха, 0 в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ts` | `@stbhw_tileset` | Целевой набор плиток, заполняемый из изображения шаблона. † |
| `pixels` | `@uchar` | Данные пикселей исходного шаблона или целевого создаваемого изображения. † |
| `stride_in_bytes` | `int` | Расстояние в байтах между последовательными строками изображения. † |
| `w` | `int` | Размер изображения по ширины в пикселях. † |
| `h` | `int` | Размер изображения по высоты в пикселях. † |

**Тип результата LMX:** `int`.

```c
STBHW_EXTERN int stbhw_build_tileset_from_image ( stbhw_tileset * ts , unsigned char * pixels , int stride_in_bytes , int w , int h )
```

**Нативный результат:** `int`.

**Форма вызова [`stbhw_build_tileset_from_image`](../image.lm2#L77106):**

```lm2
image\stb\stbhw_build_tileset_from_image(input_ts input_pixels input_stride_in_bytes input_w input_h)
```

**Реализация в заголовке:** [stb_herringbone_wang_tile.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-882) · [Адаптер LMX: image.lm2:77092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77092)

Источник: [stb_herringbone_wang_tile.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-179) · [Адаптер LMX: image.lm2:77092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77092) · [stb_herringbone_wang_tile.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-183) · [Адаптер LMX: image.lm2:77092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77092) · [stb_herringbone_wang_tile.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-183) · [Адаптер LMX: image.lm2:77092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77092)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_88cde5c564e536f0"></a>
## `stbhw_free_tileset`

бесплатно набор тайлов, созданный stbhw_build_tileset_from_image

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ts` | `@stbhw_tileset` | Набор плиток Вана, внутренние выделения памяти которого освобождаются. † |

```c
STBHW_EXTERN void stbhw_free_tileset ( stbhw_tileset * ts )
```

**Нативный результат:** `void`.

**Форма вызова [`stbhw_free_tileset`](../image.lm2#L78202):**

```lm2
image\stb\stbhw_free_tileset(input_ts)
```

**Реализация в заголовке:** [stb_herringbone_wang_tile.h:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-950) · [Адаптер LMX: image.lm2:78197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78197)

Источник: [stb_herringbone_wang_tile.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-186) · [Адаптер LMX: image.lm2:78197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78197) · [stb_herringbone_wang_tile.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-187) · [Адаптер LMX: image.lm2:78197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78197) · [stb_herringbone_wang_tile.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-187) · [Адаптер LMX: image.lm2:78197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78197)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_8db19f06df79f425"></a>
## `stbhw_generate_image`

создать карту размером w * h пикселей (3-byte каждый) возвращает ненулевое значение в случае успеха, 0 в случае ошибки не является thread-safe (использует глобальную structure данных, чтобы избежать управления memory) взвешивание должно быть NULL, поскольку взвешивание, отличное от NULL, в настоящее время не проверено

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ts` | `@stbhw_tileset` | Подготовленный набор плиток Вана для создания изображения. † |
| `weighting` | `@@int` | Веса выбора плиток процедурного генератора изображения. † |
| `pixels` | `@uchar` | Данные пикселей исходного шаблона или целевого создаваемого изображения. † |
| `stride_in_bytes` | `int` | Расстояние в байтах между последовательными строками изображения. † |
| `w` | `int` | Размер изображения по ширины в пикселях. † |
| `h` | `int` | Размер изображения по высоты в пикселях. † |

**Тип результата LMX:** `int`.

```c
STBHW_EXTERN int stbhw_generate_image ( stbhw_tileset * ts , int * * weighting , unsigned char * pixels , int stride_in_bytes , int w , int h )
```

**Нативный результат:** `int`.

**Форма вызова [`stbhw_generate_image`](../image.lm2#L77087):**

```lm2
image\stb\stbhw_generate_image(input_ts input_weighting input_pixels input_stride_in_bytes input_w input_h)
```

**Реализация в заголовке:** [stb_herringbone_wang_tile.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-702) · [Адаптер LMX: image.lm2:77071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77071)

Источник: [stb_herringbone_wang_tile.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-189) · [Адаптер LMX: image.lm2:77071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77071) · [stb_herringbone_wang_tile.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-193) · [Адаптер LMX: image.lm2:77071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77071) · [stb_herringbone_wang_tile.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-193) · [Адаптер LMX: image.lm2:77071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77071)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_cacd7946fdd106cd"></a>
## `stbhw_get_last_error`

возвращает описание последней ошибки, вызванной любой function (не thread-safe)

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
STBHW_EXTERN const char * stbhw_get_last_error ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`stbhw_get_last_error`](../image.lm2#L78029):**

```lm2
image\stb\stbhw_get_last_error()
```

**Реализация в заголовке:** [stb_herringbone_wang_tile.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-357) · [Адаптер LMX: image.lm2:78023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78023)

Источник: [stb_herringbone_wang_tile.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:78023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78023) · [stb_herringbone_wang_tile.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:78023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78023)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_0853a51ca9ccf512"></a>
## `stbhw_get_template_size`

вычисляет размер, необходимый для изображения шаблона

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@stbhw_config` | Настройки шаблона плиток Вана ёлочного размещения. † |
| `w` | `@int` | Место возврата требуемой ширины изображения шаблона. † |
| `h` | `@int` | Место возврата требуемой высоты изображения шаблона. † |

```c
STBHW_EXTERN void stbhw_get_template_size ( stbhw_config * c , int * w , int * h )
```

**Нативный результат:** `void`.

**Форма вызова [`stbhw_get_template_size`](../image.lm2#L77049):**

```lm2
image\stb\stbhw_get_template_size(input_c input_w input_h)
```

<a id="worked-capi_0853a51ca9ccf512"></a>
**Пример на LMX · `stbhw_get_template_size`**

Посчитаем вызовы `stbhw_get_template_size` при обработке очередного элемента.

```lm2
if: hasItem
    image\stb\stbhw_get_template_size(c w h)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [stb_herringbone_wang_tile.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-487) · [Адаптер LMX: image.lm2:77041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77041)

Источник: [stb_herringbone_wang_tile.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-247) · [Адаптер LMX: image.lm2:77041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77041) · [stb_herringbone_wang_tile.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-248) · [Адаптер LMX: image.lm2:77041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77041) · [stb_herringbone_wang_tile.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-248) · [Адаптер LMX: image.lm2:77041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77041)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_d6e525df10f9f125"></a>
## `stbhw_make_template`

генерирует изображение шаблона, предполагая, что данные имеют длину 3*w*h byte, format RGB

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@stbhw_config` | Настройки шаблона плиток Вана ёлочного размещения. † |
| `data` | `@uchar` | Выходной буфер пикселей создаваемого шаблона плиток. † |
| `w` | `int` | Размер изображения по ширины в пикселях. † |
| `h` | `int` | Размер изображения по высоты в пикселях. † |
| `stride_in_bytes` | `int` | Расстояние в байтах между последовательными строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBHW_EXTERN int stbhw_make_template ( stbhw_config * c , unsigned char * data , int w , int h , int stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbhw_make_template`](../image.lm2#L77066):**

```lm2
image\stb\stbhw_make_template(input_c input_data input_w input_h input_stride_in_bytes)
```

**Реализация в заголовке:** [stb_herringbone_wang_tile.h:1184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-1184) · [Адаптер LMX: image.lm2:77054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77054)

Источник: [stb_herringbone_wang_tile.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-250) · [Адаптер LMX: image.lm2:77054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77054) · [stb_herringbone_wang_tile.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-251) · [Адаптер LMX: image.lm2:77054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77054) · [stb_herringbone_wang_tile.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-251) · [Адаптер LMX: image.lm2:77054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77054)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_0648a58f911d6bc7"></a>
## `stbi_convert_iphone_png_to_rgb`

указать, следует ли нам обрабатывать изображения iPhone обратно в канонический format или просто передавать их через "as-is"

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flag_true_if_should_convert` | `int` | Признак преобразования пикселей PNG iPhone к обычному порядку RGB. † |

```c
STBIDEF void stbi_convert_iphone_png_to_rgb ( int flag_true_if_should_convert )
```

**Нативный результат:** `void`.

**Форма вызова [`stbi_convert_iphone_png_to_rgb`](../image.lm2#L75944):**

```lm2
image\stb\stbi_convert_iphone_png_to_rgb(input_flag_true_if_should_convert)
```

**Реализация в заголовке:** [stb_image.h:5082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-5082) · [Адаптер LMX: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75939)

Источник: [stb_image.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-577) · [Адаптер LMX: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75939) · [stb_image.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-579) · [Адаптер LMX: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75939) · [stb_image.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-579) · [Адаптер LMX: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75939)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:579 (stb: stbi_convert_iphone_png_to_rgb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-579) · [Адаптер LMX: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75939)


<a id="method-capi_69a41aa08169ad1b"></a>
## `stbi_convert_iphone_png_to_rgb_thread`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flag_true_if_should_convert` | `int` | Признак преобразования пикселей PNG iPhone к обычному порядку RGB. † |

```c
STBIDEF void stbi_convert_iphone_png_to_rgb_thread ( int flag_true_if_should_convert )
```

**Нативный результат:** `void`.

**Форма вызова [`stbi_convert_iphone_png_to_rgb_thread`](../image.lm2#L75949):**

```lm2
image\stb\stbi_convert_iphone_png_to_rgb_thread(input_flag_true_if_should_convert)
```

**Реализация в заголовке:** [stb_image.h:5100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-5100) · [Адаптер LMX: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75939)

Источник: [stb_image.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-588) · [Адаптер LMX: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75939) · [stb_image.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-588) · [Адаптер LMX: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75939)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:588 (stb: stbi_convert_iphone_png_to_rgb_thread)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-588) · [Адаптер LMX: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75939)


<a id="method-capi_da7cb34b0f3634d0"></a>
## `stbi_convert_wchar_to_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@char` | Целевой байтовый буфер UTF-8. † |
| `bufferlen` | `size_t` | Длина или размер данных, на которые ссылается `buffer`. † |
| `input` | `const: @wchar_t` | Входные данные, используемые операцией. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_convert_wchar_to_utf8 ( char * buffer , size_t bufferlen , const wchar_t * input )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_convert_wchar_to_utf8`](../image.lm2#L76905):**

```lm2
image\stb\stbi_convert_wchar_to_utf8(input_buffer input_bufferlen input_input)
```

**Реализация в заголовке:** [stb_image.h:1389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1389) · [Адаптер LMX: image.lm2:76896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76896)

Источник: [stb_image.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-479) · [Адаптер LMX: image.lm2:76896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76896) · [stb_image.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-479) · [Адаптер LMX: image.lm2:76896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76896)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:479 (stb: stbi_convert_wchar_to_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-479) · [Адаптер LMX: image.lm2:76896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76896)


<a id="method-capi_9faf0fed717456d1"></a>
## `stbi_failure_reason`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
STBIDEF const char * stbi_failure_reason ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`stbi_failure_reason`](../image.lm2#L78034):**

```lm2
image\stb\stbi_failure_reason()
```

**Реализация в заголовке:** [stb_image.h:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1033) · [Адаптер LMX: image.lm2:78023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78023)

Источник: [stb_image.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-530) · [Адаптер LMX: image.lm2:78023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78023)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:530 (stb: stbi_failure_reason)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-530) · [Адаптер LMX: image.lm2:78023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78023)


<a id="method-capi_07b5de06ebbabf2a"></a>
## `stbi_flip_vertically_on_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flip_boolean` | `int` | Признак вертикального переворота изображений при записи. † |

```c
STBIWDEF void stbi_flip_vertically_on_write ( int flip_boolean )
```

**Нативный результат:** `void`.

**Форма вызова [`stbi_flip_vertically_on_write`](../image.lm2#L75991):**

```lm2
image\stb\stbi_flip_vertically_on_write(input_flip_boolean)
```

**Реализация в заголовке:** [stb_image_write.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-296) · [Адаптер LMX: image.lm2:75987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75987)

Источник: [stb_image_write.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-227) · [Адаптер LMX: image.lm2:75987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75987) · [stb_image_write.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-227) · [Адаптер LMX: image.lm2:75987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75987)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_b1abc6016d0def3c"></a>
## `stbi_hdr_to_ldr_gamma`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gamma` | `float` | Параметр гаммы для преобразования значений HDR/LDR. † |

```c
STBIDEF void stbi_hdr_to_ldr_gamma ( float gamma )
```

**Нативный результат:** `void`.

**Форма вызова [`stbi_hdr_to_ldr_gamma`](../image.lm2#L75916):**

```lm2
image\stb\stbi_hdr_to_ldr_gamma(input_gamma)
```

**Реализация в заголовке:** [stb_image.h:1644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1644) · [Адаптер LMX: image.lm2:75912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75912)

Источник: [stb_image.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-510) · [Адаптер LMX: image.lm2:75912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75912)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:510 (stb: stbi_hdr_to_ldr_gamma)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-510) · [Адаптер LMX: image.lm2:75912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75912)


<a id="method-capi_0017123b4dd58aa7"></a>
## `stbi_hdr_to_ldr_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `scale` | `float` | Множитель преобразования значений HDR/LDR. † |

```c
STBIDEF void stbi_hdr_to_ldr_scale ( float scale )
```

**Нативный результат:** `void`.

**Форма вызова [`stbi_hdr_to_ldr_scale`](../image.lm2#L75929):**

```lm2
image\stb\stbi_hdr_to_ldr_scale(input_scale)
```

**Реализация в заголовке:** [stb_image.h:1645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1645) · [Адаптер LMX: image.lm2:75925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75925)

Источник: [stb_image.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-511) · [Адаптер LMX: image.lm2:75925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75925)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:511 (stb: stbi_hdr_to_ldr_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-511) · [Адаптер LMX: image.lm2:75925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75925)


<a id="method-capi_9f0f827715e7044d"></a>
## `stbi_image_free`

освободите загруженное изображение -- это всего лишь free()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `retval_from_stbi_load` | `@` | Память изображения, ранее возвращённая функцией загрузки stb. † |

```c
STBIDEF void stbi_image_free ( void * retval_from_stbi_load )
```

**Нативный результат:** `void`.

**Форма вызова [`stbi_image_free`](../image.lm2#L78091):**

```lm2
image\stb\stbi_image_free(input_retval_from_stbi_load)
```

**Реализация в заголовке:** [stb_image.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1164) · [Адаптер LMX: image.lm2:78086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78086)

Источник: [stb_image.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-532) · [Адаптер LMX: image.lm2:78086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78086) · [stb_image.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-533) · [Адаптер LMX: image.lm2:78086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78086) · [stb_image.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-533) · [Адаптер LMX: image.lm2:78086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78086)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:533 (stb: stbi_image_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-533) · [Адаптер LMX: image.lm2:78086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78086)


<a id="method-capi_924ba7fe92dcc409"></a>
## `stbi_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `comp` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_info ( char const * filename , int * x , int * y , int * comp )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_info`](../image.lm2#L76335):**

```lm2
image\stb\stbi_info(input_filename input_x input_y input_comp)
```

**Реализация в заголовке:** [stb_image.h:7449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7449) · [Адаптер LMX: image.lm2:76326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76326)

Источник: [stb_image.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-564) · [Адаптер LMX: image.lm2:76326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76326)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:564 (stb: stbi_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-564) · [Адаптер LMX: image.lm2:76326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76326)


<a id="method-capi_8ffb8d0cef572122"></a>
## `stbi_info2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `stbi_info_res`.

```c
STBIDEF stbi_info_res stbi_info2 ( char const * filename )
```

**Нативный результат:** `stbi_info_res`.

**Форма вызова [`stbi_info2`](../image.lm2#L75895):**

```lm2
image\stb\stbi_info2(input_filename)
```

**Реализация в заголовке:** [stb_image.h:7470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7470) · [Адаптер LMX: image.lm2:75890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75890)

Источник: [stb_image.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-553) · [Адаптер LMX: image.lm2:75890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75890)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:553 (stb: stbi_info2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-553) · [Адаптер LMX: image.lm2:75890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75890)


<a id="method-capi_ed6f87da2f145640"></a>
## `stbi_info2_from_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `clbk` | `const: @stbi_io_callbacks` | Обработчики, предоставляющие входные данные декодеру изображения. † |
| `user` | `@` | Контекст приложения, передаваемый обработчикам декодирования изображения. † |

**Тип результата LMX:** `stbi_info_res`.

```c
STBIDEF stbi_info_res stbi_info2_from_callbacks ( stbi_io_callbacks const * clbk , void * user )
```

**Нативный результат:** `stbi_info_res`.

**Форма вызова [`stbi_info2_from_callbacks`](../image.lm2#L77135):**

```lm2
image\stb\stbi_info2_from_callbacks(input_clbk input_user)
```

**Реализация в заголовке:** [stb_image.h:7542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7542) · [Адаптер LMX: image.lm2:77128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77128)

Источник: [stb_image.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-550) · [Адаптер LMX: image.lm2:77128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77128)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:550 (stb: stbi_info2_from_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-550) · [Адаптер LMX: image.lm2:77128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77128)


<a id="method-capi_0965de590fb48fb2"></a>
## `stbi_info2_from_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@FILE` | Файловый поток C, используемый операцией. † |

**Тип результата LMX:** `stbi_info_res`.

```c
STBIDEF stbi_info_res stbi_info2_from_file ( FILE * f )
```

**Нативный результат:** `stbi_info_res`.

**Форма вызова [`stbi_info2_from_file`](../image.lm2#L78115):**

```lm2
image\stb\stbi_info2_from_file(input_f)
```

**Реализация в заголовке:** [stb_image.h:7484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7484) · [Адаптер LMX: image.lm2:78110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78110)

Источник: [stb_image.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-554) · [Адаптер LMX: image.lm2:78110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78110)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:554 (stb: stbi_info2_from_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-554) · [Адаптер LMX: image.lm2:78110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78110)


<a id="method-capi_208e4a6c1cac3d19"></a>
## `stbi_info2_from_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @stbi_uc` | Закодированные байты изображения, передаваемые из памяти. † |
| `len` | `int` | Длина закодированных входных данных изображения в байтах. † |

**Тип результата LMX:** `stbi_info_res`.

```c
STBIDEF stbi_info_res stbi_info2_from_memory ( stbi_uc const * buffer , int len )
```

**Нативный результат:** `stbi_info_res`.

**Форма вызова [`stbi_info2_from_memory`](../image.lm2#L77232):**

```lm2
image\stb\stbi_info2_from_memory(input_buffer input_len)
```

**Реализация в заголовке:** [stb_image.h:7535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7535) · [Адаптер LMX: image.lm2:77225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77225)

Источник: [stb_image.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-549) · [Адаптер LMX: image.lm2:77225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77225) · [stb_image.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-549) · [Адаптер LMX: image.lm2:77225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77225)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:549 (stb: stbi_info2_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-549) · [Адаптер LMX: image.lm2:77225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77225)


<a id="method-capi_9c7079c3f82437d7"></a>
## `stbi_info_from_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `clbk` | `const: @stbi_io_callbacks` | Обработчики, предоставляющие входные данные декодеру изображения. † |
| `user` | `@` | Контекст приложения, передаваемый обработчикам декодирования изображения. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `comp` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_info_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * comp )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_info_from_callbacks`](../image.lm2#L77151):**

```lm2
image\stb\stbi_info_from_callbacks(input_clbk input_user input_x input_y input_comp)
```

**Реализация в заголовке:** [stb_image.h:7525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7525) · [Адаптер LMX: image.lm2:77140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77140)

Источник: [stb_image.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-559) · [Адаптер LMX: image.lm2:77140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77140)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:559 (stb: stbi_info_from_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-559) · [Адаптер LMX: image.lm2:77140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77140)


<a id="method-capi_70315afc7cd80d80"></a>
## `stbi_info_from_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@FILE` | Файловый поток C, используемый операцией. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `comp` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_info_from_file ( FILE * f , int * x , int * y , int * comp )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_info_from_file`](../image.lm2#L76502):**

```lm2
image\stb\stbi_info_from_file(input_f input_x input_y input_comp)
```

**Реализация в заголовке:** [stb_image.h:7459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7459) · [Адаптер LMX: image.lm2:76493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76493)

Источник: [stb_image.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-565) · [Адаптер LMX: image.lm2:76493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76493)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:565 (stb: stbi_info_from_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-565) · [Адаптер LMX: image.lm2:76493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76493)


<a id="method-capi_12797a4bed6a8c3c"></a>
## `stbi_info_from_memory`

получить размеры и компоненты изображения без полного декодирования (старый API)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @stbi_uc` | Закодированные байты изображения, передаваемые из памяти. † |
| `len` | `int` | Длина закодированных входных данных изображения в байтах. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `comp` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_info_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * comp )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_info_from_memory`](../image.lm2#L77249):**

```lm2
image\stb\stbi_info_from_memory(input_buffer input_len input_x input_y input_comp)
```

**Реализация в заголовке:** [stb_image.h:7518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7518) · [Адаптер LMX: image.lm2:77237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77237)

Источник: [stb_image.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-557) · [Адаптер LMX: image.lm2:77237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77237) · [stb_image.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-558) · [Адаптер LMX: image.lm2:77237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77237) · [stb_image.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-558) · [Адаптер LMX: image.lm2:77237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77237)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:558 (stb: stbi_info_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-558) · [Адаптер LMX: image.lm2:77237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77237)


<a id="method-capi_3889ece2565c1dea"></a>
## `stbi_is_16_bit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_is_16_bit ( char const * filename )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_is_16_bit`](../image.lm2#L75881):**

```lm2
image\stb\stbi_is_16_bit(input_filename)
```

**Реализация в заголовке:** [stb_image.h:7495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7495) · [Адаптер LMX: image.lm2:75876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75876)

Источник: [stb_image.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-566) · [Адаптер LMX: image.lm2:75876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75876)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:566 (stb: stbi_is_16_bit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-566) · [Адаптер LMX: image.lm2:75876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75876)


<a id="method-capi_d373e22fe50229ee"></a>
## `stbi_is_16_bit_from_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `clbk` | `const: @stbi_io_callbacks` | Обработчики, предоставляющие входные данные декодеру изображения. † |
| `user` | `@` | Контекст приложения, передаваемый обработчикам декодирования изображения. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_is_16_bit_from_callbacks ( stbi_io_callbacks const * clbk , void * user )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_is_16_bit_from_callbacks`](../image.lm2#L77118):**

```lm2
image\stb\stbi_is_16_bit_from_callbacks(input_clbk input_user)
```

**Реализация в заголовке:** [stb_image.h:7558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7558) · [Адаптер LMX: image.lm2:77111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77111)

Источник: [stb_image.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-561) · [Адаптер LMX: image.lm2:77111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77111)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:561 (stb: stbi_is_16_bit_from_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-561) · [Адаптер LMX: image.lm2:77111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77111)


<a id="method-capi_6360e5466c592f45"></a>
## `stbi_is_16_bit_from_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@FILE` | Файловый поток C, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_is_16_bit_from_file ( FILE * f )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_is_16_bit_from_file`](../image.lm2#L78101):**

```lm2
image\stb\stbi_is_16_bit_from_file(input_f)
```

**Реализация в заголовке:** [stb_image.h:7505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7505) · [Адаптер LMX: image.lm2:78096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78096)

Источник: [stb_image.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-567) · [Адаптер LMX: image.lm2:78096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78096)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:567 (stb: stbi_is_16_bit_from_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-567) · [Адаптер LMX: image.lm2:78096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78096)


<a id="method-capi_8bff1819179428f3"></a>
## `stbi_is_16_bit_from_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @stbi_uc` | Закодированные байты изображения, передаваемые из памяти. † |
| `len` | `int` | Длина закодированных входных данных изображения в байтах. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_is_16_bit_from_memory ( stbi_uc const * buffer , int len )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_is_16_bit_from_memory`](../image.lm2#L77215):**

```lm2
image\stb\stbi_is_16_bit_from_memory(input_buffer input_len)
```

**Реализация в заголовке:** [stb_image.h:7549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7549) · [Адаптер LMX: image.lm2:77208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77208)

Источник: [stb_image.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-560) · [Адаптер LMX: image.lm2:77208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77208) · [stb_image.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-560) · [Адаптер LMX: image.lm2:77208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77208)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:560 (stb: stbi_is_16_bit_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-560) · [Адаптер LMX: image.lm2:77208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77208)


<a id="method-capi_5957a98128561320"></a>
## `stbi_is_hdr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_is_hdr ( char const * filename )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_is_hdr`](../image.lm2#L75886):**

```lm2
image\stb\stbi_is_hdr(input_filename)
```

<a id="worked-capi_5957a98128561320"></a>
**Пример на LMX · `stbi_is_hdr`**

Сохраним ответ `stbi_is_hdr` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0, flag := image\stb\stbi_is_hdr(filename)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация в заголовке:** [stb_image.h:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1592) · [Адаптер LMX: image.lm2:75876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75876)

Источник: [stb_image.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-523) · [Адаптер LMX: image.lm2:75876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75876)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:523 (stb: stbi_is_hdr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-523) · [Адаптер LMX: image.lm2:75876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75876)


<a id="method-capi_8b9b91bed27dff0c"></a>
## `stbi_is_hdr_from_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `clbk` | `const: @stbi_io_callbacks` | Обработчики, предоставляющие входные данные декодеру изображения. † |
| `user` | `@` | Контекст приложения, передаваемый обработчикам декодирования изображения. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_is_hdr_from_callbacks ( stbi_io_callbacks const * clbk , void * user )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_is_hdr_from_callbacks`](../image.lm2#L77124):**

```lm2
image\stb\stbi_is_hdr_from_callbacks(input_clbk input_user)
```

**Реализация в заголовке:** [stb_image.h:1619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1619) · [Адаптер LMX: image.lm2:77111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77111)

Источник: [stb_image.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-520) · [Адаптер LMX: image.lm2:77111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77111)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:520 (stb: stbi_is_hdr_from_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-520) · [Адаптер LMX: image.lm2:77111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77111)


<a id="method-capi_aab5484293591037"></a>
## `stbi_is_hdr_from_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@FILE` | Файловый поток C, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_is_hdr_from_file ( FILE * f )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_is_hdr_from_file`](../image.lm2#L78106):**

```lm2
image\stb\stbi_is_hdr_from_file(input_f)
```

**Реализация в заголовке:** [stb_image.h:1603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1603) · [Адаптер LMX: image.lm2:78096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78096)

Источник: [stb_image.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-524) · [Адаптер LMX: image.lm2:78096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78096)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:524 (stb: stbi_is_hdr_from_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-524) · [Адаптер LMX: image.lm2:78096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78096)


<a id="method-capi_8b38869fa315f23e"></a>
## `stbi_is_hdr_from_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @stbi_uc` | Закодированные байты изображения, передаваемые из памяти. † |
| `len` | `int` | Длина закодированных входных данных изображения в байтах. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_is_hdr_from_memory ( stbi_uc const * buffer , int len )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_is_hdr_from_memory`](../image.lm2#L77221):**

```lm2
image\stb\stbi_is_hdr_from_memory(input_buffer input_len)
```

**Реализация в заголовке:** [stb_image.h:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1578) · [Адаптер LMX: image.lm2:77208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77208)

Источник: [stb_image.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-521) · [Адаптер LMX: image.lm2:77208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77208) · [stb_image.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-521) · [Адаптер LMX: image.lm2:77208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77208)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:521 (stb: stbi_is_hdr_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-521) · [Адаптер LMX: image.lm2:77208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77208)


<a id="method-capi_e788f47e5c5540ce"></a>
## `stbi_ldr_to_hdr_gamma`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gamma` | `float` | Параметр гаммы для преобразования значений HDR/LDR. † |

```c
STBIDEF void stbi_ldr_to_hdr_gamma ( float gamma )
```

**Нативный результат:** `void`.

**Форма вызова [`stbi_ldr_to_hdr_gamma`](../image.lm2#L75921):**

```lm2
image\stb\stbi_ldr_to_hdr_gamma(input_gamma)
```

**Реализация в заголовке:** [stb_image.h:1638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1638) · [Адаптер LMX: image.lm2:75912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75912)

Источник: [stb_image.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-515) · [Адаптер LMX: image.lm2:75912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75912)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:515 (stb: stbi_ldr_to_hdr_gamma)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-515) · [Адаптер LMX: image.lm2:75912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75912)


<a id="method-capi_73d10a9ddf44a605"></a>
## `stbi_ldr_to_hdr_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `scale` | `float` | Множитель преобразования значений HDR/LDR. † |

```c
STBIDEF void stbi_ldr_to_hdr_scale ( float scale )
```

**Нативный результат:** `void`.

**Форма вызова [`stbi_ldr_to_hdr_scale`](../image.lm2#L75934):**

```lm2
image\stb\stbi_ldr_to_hdr_scale(input_scale)
```

**Реализация в заголовке:** [stb_image.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1639) · [Адаптер LMX: image.lm2:75925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75925)

Источник: [stb_image.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-516) · [Адаптер LMX: image.lm2:75925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75925)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:516 (stb: stbi_ldr_to_hdr_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-516) · [Адаптер LMX: image.lm2:75925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75925)


<a id="method-capi_ef4d228ee73a8300"></a>
## `stbi_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@stbi_uc`.

```c
STBIDEF stbi_uc * stbi_load ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Нативный результат:** `stbi_uc *`.

**Форма вызова [`stbi_load`](../image.lm2#L76366):**

```lm2
image\stb\stbi_load(input_filename input_x input_y input_channels_in_file input_desired_channels)
```

**Реализация в заголовке:** [stb_image.h:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1424) · [Адаптер LMX: image.lm2:76355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76355)

Источник: [stb_image.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-469) · [Адаптер LMX: image.lm2:76355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76355)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:469 (stb: stbi_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-469) · [Адаптер LMX: image.lm2:76355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76355)


<a id="method-capi_f3d1c88d30a1d8ac"></a>
## `stbi_load_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@stbi_us`.

```c
STBIDEF stbi_us * stbi_load_16 ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Нативный результат:** `stbi_us *`.

**Форма вызова [`stbi_load_16`](../image.lm2#L76381):**

```lm2
image\stb\stbi_load_16(input_filename input_x input_y input_channels_in_file input_desired_channels)
```

**Реализация в заголовке:** [stb_image.h:1454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1454) · [Адаптер LMX: image.lm2:76370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76370)

Источник: [stb_image.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-491) · [Адаптер LMX: image.lm2:76370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76370)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:491 (stb: stbi_load_16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-491) · [Адаптер LMX: image.lm2:76370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76370)


<a id="method-capi_52b404e7dfec095c"></a>
## `stbi_load_16_from_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `clbk` | `const: @stbi_io_callbacks` | Обработчики, предоставляющие входные данные декодеру изображения. † |
| `user` | `@` | Контекст приложения, передаваемый обработчикам декодирования изображения. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@stbi_us`.

```c
STBIDEF stbi_us * stbi_load_16_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Нативный результат:** `stbi_us *`.

**Форма вызова [`stbi_load_16_from_callbacks`](../image.lm2#L77203):**

```lm2
image\stb\stbi_load_16_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
```

**Реализация в заголовке:** [stb_image.h:1474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1474) · [Адаптер LMX: image.lm2:77190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77190)

Источник: [stb_image.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-488) · [Адаптер LMX: image.lm2:77190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77190)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:488 (stb: stbi_load_16_from_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-488) · [Адаптер LMX: image.lm2:77190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77190)


<a id="method-capi_1a22a48a124f22b0"></a>
## `stbi_load_16_from_memory`

/////////////////////////////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @stbi_uc` | Закодированные байты изображения, передаваемые из памяти. † |
| `len` | `int` | Длина закодированных входных данных изображения в байтах. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@stbi_us`.

```c
STBIDEF stbi_us * stbi_load_16_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Нативный результат:** `stbi_us *`.

**Форма вызова [`stbi_load_16_from_memory`](../image.lm2#L77304):**

```lm2
image\stb\stbi_load_16_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
```

<details>
<summary>Подробности из документации библиотеки</summary>

16-bit на канал интерфейс

</details>

**Реализация в заголовке:** [stb_image.h:1467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1467) · [Адаптер LMX: image.lm2:77290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77290)

Источник: [stb_image.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-482) · [Адаптер LMX: image.lm2:77290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77290) · [stb_image.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-487) · [Адаптер LMX: image.lm2:77290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77290) · [stb_image.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-487) · [Адаптер LMX: image.lm2:77290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77290)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:487 (stb: stbi_load_16_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-487) · [Адаптер LMX: image.lm2:77290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77290)


<a id="method-capi_63f4398042afd023"></a>
## `stbi_load_from_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `clbk` | `const: @stbi_io_callbacks` | Обработчики, предоставляющие входные данные декодеру изображения. † |
| `user` | `@` | Контекст приложения, передаваемый обработчикам декодирования изображения. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@stbi_uc`.

```c
STBIDEF stbi_uc * stbi_load_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Нативный результат:** `stbi_uc *`.

**Форма вызова [`stbi_load_from_callbacks`](../image.lm2#L77186):**

```lm2
image\stb\stbi_load_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
```

**Реализация в заголовке:** [stb_image.h:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1491) · [Адаптер LMX: image.lm2:77173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77173)

Источник: [stb_image.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-466) · [Адаптер LMX: image.lm2:77173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77173)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:466 (stb: stbi_load_from_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-466) · [Адаптер LMX: image.lm2:77173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77173)


<a id="method-capi_89715e7a5d12f9cc"></a>
## `stbi_load_from_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@FILE` | Файловый поток C, используемый операцией. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@stbi_uc`.

```c
STBIDEF stbi_uc * stbi_load_from_file ( FILE * f , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Нативный результат:** `stbi_uc *`.

**Форма вызова [`stbi_load_from_file`](../image.lm2#L76533):**

```lm2
image\stb\stbi_load_from_file(input_f input_x input_y input_channels_in_file input_desired_channels)
```

**Реализация в заголовке:** [stb_image.h:1434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1434) · [Адаптер LMX: image.lm2:76522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76522)

Источник: [stb_image.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-470) · [Адаптер LMX: image.lm2:76522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76522)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:470 (stb: stbi_load_from_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-470) · [Адаптер LMX: image.lm2:76522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76522)


<a id="method-capi_93e91ba8166864dd"></a>
## `stbi_load_from_file_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@FILE` | Файловый поток C, используемый операцией. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@stbi_us`.

```c
STBIDEF stbi_us * stbi_load_from_file_16 ( FILE * f , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Нативный результат:** `stbi_us *`.

**Форма вызова [`stbi_load_from_file_16`](../image.lm2#L76548):**

```lm2
image\stb\stbi_load_from_file_16(input_f input_x input_y input_channels_in_file input_desired_channels)
```

**Реализация в заголовке:** [stb_image.h:1444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1444) · [Адаптер LMX: image.lm2:76537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76537)

Источник: [stb_image.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-492) · [Адаптер LMX: image.lm2:76537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76537)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:492 (stb: stbi_load_from_file_16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-492) · [Адаптер LMX: image.lm2:76537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76537)


<a id="method-capi_063ce5573bf961ee"></a>
## `stbi_load_from_memory`

/////////////////////////////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @stbi_uc` | Закодированные байты изображения, передаваемые из памяти. † |
| `len` | `int` | Длина закодированных входных данных изображения в байтах. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@stbi_uc`.

```c
STBIDEF stbi_uc * stbi_load_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Нативный результат:** `stbi_uc *`.

**Форма вызова [`stbi_load_from_memory`](../image.lm2#L77286):**

```lm2
image\stb\stbi_load_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
```

<details>
<summary>Подробности из документации библиотеки</summary>

8-bit на канал интерфейс

</details>

**Реализация в заголовке:** [stb_image.h:1484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1484) · [Адаптер LMX: image.lm2:77272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77272)

Источник: [stb_image.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-460) · [Адаптер LMX: image.lm2:77272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77272) · [stb_image.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-465) · [Адаптер LMX: image.lm2:77272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77272) · [stb_image.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-465) · [Адаптер LMX: image.lm2:77272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77272)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:465 (stb: stbi_load_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-465) · [Адаптер LMX: image.lm2:77272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77272)


<a id="method-capi_b5b10c442ca2b571"></a>
## `stbi_load_gif_from_memory`

для stbi_load_from_file pointer файла остается сразу после изображения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @stbi_uc` | Закодированные байты изображения, передаваемые из памяти. † |
| `len` | `int` | Длина закодированных входных данных изображения в байтах. † |
| `delays` | `@@int` | Массив результата для длительностей показа декодированных кадров GIF. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `z` | `@int` | Место возврата количества декодированных кадров GIF. † |
| `comp` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `req_comp` | `int` | Запрошенное число каналов декодированного изображения. † |

**Тип результата LMX:** `@stbi_uc`.

```c
STBIDEF stbi_uc * stbi_load_gif_from_memory ( stbi_uc const * buffer , int len , int * * delays , int * x , int * y , int * z , int * comp , int req_comp )
```

**Нативный результат:** `stbi_uc *`.

**Форма вызова [`stbi_load_gif_from_memory`](../image.lm2#L77326):**

```lm2
image\stb\stbi_load_gif_from_memory(input_buffer input_len input_delays input_x input_y input_z input_comp input_req_comp)
```

**Реализация в заголовке:** [stb_image.h:1502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1502) · [Адаптер LMX: image.lm2:77309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77309)

Источник: [stb_image.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-471) · [Адаптер LMX: image.lm2:77309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77309) · [stb_image.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-475) · [Адаптер LMX: image.lm2:77309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77309) · [stb_image.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-475) · [Адаптер LMX: image.lm2:77309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77309)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:475 (stb: stbi_load_gif_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-475) · [Адаптер LMX: image.lm2:77309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77309)


<a id="method-capi_e47d197b591ac2dc"></a>
## `stbi_loadf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@float`.

```c
STBIDEF float * stbi_loadf ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Нативный результат:** `float *`.

**Форма вызова [`stbi_loadf`](../image.lm2#L76351):**

```lm2
image\stb\stbi_loadf(input_filename input_x input_y input_channels_in_file input_desired_channels)
```

**Реализация в заголовке:** [stb_image.h:1551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1551) · [Адаптер LMX: image.lm2:76340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76340)

Источник: [stb_image.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-504) · [Адаптер LMX: image.lm2:76340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76340)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:504 (stb: stbi_loadf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-504) · [Адаптер LMX: image.lm2:76340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76340)


<a id="method-capi_16e530e2fafb691d"></a>
## `stbi_loadf_from_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `clbk` | `const: @stbi_io_callbacks` | Обработчики, предоставляющие входные данные декодеру изображения. † |
| `user` | `@` | Контекст приложения, передаваемый обработчикам декодирования изображения. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@float`.

```c
STBIDEF float * stbi_loadf_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Нативный результат:** `float *`.

**Форма вызова [`stbi_loadf_from_callbacks`](../image.lm2#L77169):**

```lm2
image\stb\stbi_loadf_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
```

**Реализация в заголовке:** [stb_image.h:1540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1540) · [Адаптер LMX: image.lm2:77156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77156)

Источник: [stb_image.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-501) · [Адаптер LMX: image.lm2:77156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77156)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:501 (stb: stbi_loadf_from_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-501) · [Адаптер LMX: image.lm2:77156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77156)


<a id="method-capi_8e39fc20fea207ce"></a>
## `stbi_loadf_from_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@FILE` | Файловый поток C, используемый операцией. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@float`.

```c
STBIDEF float * stbi_loadf_from_file ( FILE * f , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Нативный результат:** `float *`.

**Форма вызова [`stbi_loadf_from_file`](../image.lm2#L76518):**

```lm2
image\stb\stbi_loadf_from_file(input_f input_x input_y input_channels_in_file input_desired_channels)
```

**Реализация в заголовке:** [stb_image.h:1561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1561) · [Адаптер LMX: image.lm2:76507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76507)

Источник: [stb_image.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-505) · [Адаптер LMX: image.lm2:76507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76507)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:505 (stb: stbi_loadf_from_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-505) · [Адаптер LMX: image.lm2:76507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76507)


<a id="method-capi_2ecb151984dd9342"></a>
## `stbi_loadf_from_memory`

/////////////////////////////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @stbi_uc` | Закодированные байты изображения, передаваемые из памяти. † |
| `len` | `int` | Длина закодированных входных данных изображения в байтах. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@float`.

```c
STBIDEF float * stbi_loadf_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Нативный результат:** `float *`.

**Форма вызова [`stbi_loadf_from_memory`](../image.lm2#L77268):**

```lm2
image\stb\stbi_loadf_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
```

<details>
<summary>Подробности из документации библиотеки</summary>

float-поканальный интерфейс

</details>

**Реализация в заголовке:** [stb_image.h:1533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1533) · [Адаптер LMX: image.lm2:77254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77254)

Источник: [stb_image.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-495) · [Адаптер LMX: image.lm2:77254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77254) · [stb_image.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-500) · [Адаптер LMX: image.lm2:77254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77254) · [stb_image.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-500) · [Адаптер LMX: image.lm2:77254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77254)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:500 (stb: stbi_loadf_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-500) · [Адаптер LMX: image.lm2:77254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77254)


<a id="method-capi_f6a8bf57c199493f"></a>
## `stbi_set_flip_vertically_on_load`

переверните изображение по вертикали, чтобы первый пиксель в выходном array был внизу слева

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flag_true_if_should_flip` | `int` | Признак вертикального переворота декодированных изображений. † |

```c
STBIDEF void stbi_set_flip_vertically_on_load ( int flag_true_if_should_flip )
```

**Нативный результат:** `void`.

**Форма вызова [`stbi_set_flip_vertically_on_load`](../image.lm2#L75958):**

```lm2
image\stb\stbi_set_flip_vertically_on_load(input_flag_true_if_should_flip)
```

**Реализация в заголовке:** [stb_image.h:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1179) · [Адаптер LMX: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75953)

Источник: [stb_image.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-581) · [Адаптер LMX: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75953) · [stb_image.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-582) · [Адаптер LMX: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75953) · [stb_image.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-582) · [Адаптер LMX: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75953)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:582 (stb: stbi_set_flip_vertically_on_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-582) · [Адаптер LMX: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75953)


<a id="method-capi_8aaf4d9f0d959019"></a>
## `stbi_set_flip_vertically_on_load_thread`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flag_true_if_should_flip` | `int` | Признак вертикального переворота декодированных изображений. † |

```c
STBIDEF void stbi_set_flip_vertically_on_load_thread ( int flag_true_if_should_flip )
```

**Нативный результат:** `void`.

**Форма вызова [`stbi_set_flip_vertically_on_load_thread`](../image.lm2#L75963):**

```lm2
image\stb\stbi_set_flip_vertically_on_load_thread(input_flag_true_if_should_flip)
```

**Реализация в заголовке:** [stb_image.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1189) · [Адаптер LMX: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75953)

Источник: [stb_image.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-589) · [Адаптер LMX: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75953) · [stb_image.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-589) · [Адаптер LMX: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75953)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:589 (stb: stbi_set_flip_vertically_on_load_thread)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-589) · [Адаптер LMX: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75953)


<a id="method-capi_fe812cfdf83974c7"></a>
## `stbi_set_unpremultiply_on_load`

для format изображений, в которых явно указано, что у них предварительно умножена альфа, мы просто возвращаем цвета, хранящиеся в файле. установите этот flag, чтобы принудительно отменить предварительное умножение. результаты не определены, если переполнение без предварительного умножения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flag_true_if_should_unpremultiply` | `int` | Признак восстановления цветовых каналов, предварительно умноженных на альфа, при загрузке. † |

```c
STBIDEF void stbi_set_unpremultiply_on_load ( int flag_true_if_should_unpremultiply )
```

**Нативный результат:** `void`.

**Форма вызова [`stbi_set_unpremultiply_on_load`](../image.lm2#L75974):**

```lm2
image\stb\stbi_set_unpremultiply_on_load(input_flag_true_if_should_unpremultiply)
```

**Реализация в заголовке:** [stb_image.h:5077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-5077) · [Адаптер LMX: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75967)

Источник: [stb_image.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-572) · [Адаптер LMX: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75967) · [stb_image.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-575) · [Адаптер LMX: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75967) · [stb_image.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-575) · [Адаптер LMX: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75967)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:575 (stb: stbi_set_unpremultiply_on_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-575) · [Адаптер LMX: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75967)


<a id="method-capi_ef438d1748b09964"></a>
## `stbi_set_unpremultiply_on_load_thread`

как указано выше, но применяется только к изображениям, загруженным в thread, вызывающий function. Эта function доступна только в том случае, если ваш compiler поддерживает локальные переменные thread; вызов его не сможет связать, если ваш compiler этого не сделает

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flag_true_if_should_unpremultiply` | `int` | Признак восстановления цветовых каналов, предварительно умноженных на альфа, при загрузке. † |

```c
STBIDEF void stbi_set_unpremultiply_on_load_thread ( int flag_true_if_should_unpremultiply )
```

**Нативный результат:** `void`.

**Форма вызова [`stbi_set_unpremultiply_on_load_thread`](../image.lm2#L75983):**

```lm2
image\stb\stbi_set_unpremultiply_on_load_thread(input_flag_true_if_should_unpremultiply)
```

**Реализация в заголовке:** [stb_image.h:5094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-5094) · [Адаптер LMX: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75967)

Источник: [stb_image.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-584) · [Адаптер LMX: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75967) · [stb_image.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-587) · [Адаптер LMX: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75967) · [stb_image.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-587) · [Адаптер LMX: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75967)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:587 (stb: stbi_set_unpremultiply_on_load_thread)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-587) · [Адаптер LMX: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75967)


<a id="method-capi_e7dac00cd0de75cd"></a>
## `stbi_write_bmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @` | Пиксели изображения, передаваемые записывателю изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_bmp ( char const * filename , int w , int h , int comp , const void * data )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_bmp`](../image.lm2#L76162):**

```lm2
image\stb\stbi_write_bmp(input_filename input_w input_h input_comp input_data)
```

**Реализация в заголовке:** [stb_image_write.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-624) · [Адаптер LMX: image.lm2:76151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76151)

Источник: [stb_image_write.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-199) · [Адаптер LMX: image.lm2:76151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76151)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_fe87935f800455ea"></a>
## `stbi_write_bmp_strided`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_bmp_strided ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_bmp_strided`](../image.lm2#L76207):**

```lm2
image\stb\stbi_write_bmp_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
```

**Реализация в заголовке:** [stb_image_write.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-613) · [Адаптер LMX: image.lm2:76194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76194)

Источник: [stb_image_write.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-204) · [Адаптер LMX: image.lm2:76194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76194)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_196ddfa85b99d7ce"></a>
## `stbi_write_bmp_strided_to_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `@stbi_write_func` | Обработчик, получающий закодированные данные изображения. † |
| `context` | `@` | Контекст приложения, передаваемый обработчику записи изображения. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_bmp_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_bmp_strided_to_func`](../image.lm2#L77432):**

```lm2
image\stb\stbi_write_bmp_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
```

**Реализация в заголовке:** [stb_image_write.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:77417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77417)

Источник: [stb_image_write.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-222) · [Адаптер LMX: image.lm2:77417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77417)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_135b6d9467943518"></a>
## `stbi_write_bmp_to_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `@stbi_write_func` | Обработчик, получающий закодированные данные изображения. † |
| `context` | `@` | Контекст приложения, передаваемый обработчику записи изображения. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @` | Пиксели изображения, передаваемые записывателю изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_bmp_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_bmp_to_func`](../image.lm2#L77382):**

```lm2
image\stb\stbi_write_bmp_to_func(input_func input_context input_w input_h input_comp input_data)
```

**Реализация в заголовке:** [stb_image_write.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-607) · [Адаптер LMX: image.lm2:77369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77369)

Источник: [stb_image_write.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-217) · [Адаптер LMX: image.lm2:77369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77369)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_3abea94ea4efe8b4"></a>
## `stbi_write_hdr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @float` | Пиксели изображения, передаваемые записывателю изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_hdr ( char const * filename , int w , int h , int comp , const float * data )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_hdr`](../image.lm2#L76128):**

```lm2
image\stb\stbi_write_hdr(input_filename input_w input_h input_comp input_data)
```

**Реализация в заголовке:** [stb_image_write.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-972) · [Адаптер LMX: image.lm2:76117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76117)

Источник: [stb_image_write.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-201) · [Адаптер LMX: image.lm2:76117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76117)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_2150fc436d2c35e5"></a>
## `stbi_write_hdr_strided`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @float` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_hdr_strided ( char const * filename , int w , int h , int comp , const float * data , ptrdiff_t stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_hdr_strided`](../image.lm2#L76146):**

```lm2
image\stb\stbi_write_hdr_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
```

**Реализация в заголовке:** [stb_image_write.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-961) · [Адаптер LMX: image.lm2:76133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76133)

Источник: [stb_image_write.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-206) · [Адаптер LMX: image.lm2:76133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76133)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_168e7d846adbfff3"></a>
## `stbi_write_hdr_strided_to_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `@stbi_write_func` | Обработчик, получающий закодированные данные изображения. † |
| `context` | `@` | Контекст приложения, передаваемый обработчику записи изображения. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @float` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_hdr_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const float * data , ptrdiff_t stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_hdr_strided_to_func`](../image.lm2#L77364):**

```lm2
image\stb\stbi_write_hdr_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
```

**Реализация в заголовке:** [stb_image_write.h:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-946) · [Адаптер LMX: image.lm2:77349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77349)

Источник: [stb_image_write.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-224) · [Адаптер LMX: image.lm2:77349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77349)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_10df3bd1855df4b9"></a>
## `stbi_write_hdr_to_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `@stbi_write_func` | Обработчик, получающий закодированные данные изображения. † |
| `context` | `@` | Контекст приложения, передаваемый обработчику записи изображения. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @float` | Пиксели изображения, передаваемые записывателю изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_hdr_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const float * data )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_hdr_to_func`](../image.lm2#L77344):**

```lm2
image\stb\stbi_write_hdr_to_func(input_func input_context input_w input_h input_comp input_data)
```

**Реализация в заголовке:** [stb_image_write.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-954) · [Адаптер LMX: image.lm2:77331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77331)

Источник: [stb_image_write.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-219) · [Адаптер LMX: image.lm2:77331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77331)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4ce20466e35d80b5"></a>
## `stbi_write_jpg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `x` | `int` | Ширина исходного изображения JPEG в пикселях. † |
| `y` | `int` | Высота исходного изображения JPEG в пикселях. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @` | Пиксели изображения, передаваемые записывателю изображения. † |
| `quality` | `int` | Запрошенное качество кодирования JPEG. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_jpg ( char const * filename , int x , int y , int comp , const void * data , int quality )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_jpg`](../image.lm2#L76189):**

```lm2
image\stb\stbi_write_jpg(input_filename input_x input_y input_comp input_data input_quality)
```

**Реализация в заголовке:** [stb_image_write.h:1825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1825) · [Адаптер LMX: image.lm2:76176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76176)

Источник: [stb_image_write.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-202) · [Адаптер LMX: image.lm2:76176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76176) · [stb_image_write.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-202) · [Адаптер LMX: image.lm2:76176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76176)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_51941b5f51f8bb98"></a>
## `stbi_write_jpg_strided`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `x` | `int` | Ширина исходного изображения JPEG в пикселях. † |
| `y` | `int` | Высота исходного изображения JPEG в пикселях. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |
| `quality` | `int` | Запрошенное качество кодирования JPEG. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_jpg_strided ( char const * filename , int x , int y , int comp , const void * data , ptrdiff_t stride_in_bytes , int quality )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_jpg_strided`](../image.lm2#L76247):**

```lm2
image\stb\stbi_write_jpg_strided(input_filename input_x input_y input_comp input_data input_stride_in_bytes input_quality)
```

**Реализация в заголовке:** [stb_image_write.h:1814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1814) · [Адаптер LMX: image.lm2:76232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76232)

Источник: [stb_image_write.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-207) · [Адаптер LMX: image.lm2:76232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76232) · [stb_image_write.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-207) · [Адаптер LMX: image.lm2:76232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76232)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_a74df54f1ea5e88f"></a>
## `stbi_write_jpg_strided_to_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `@stbi_write_func` | Обработчик, получающий закодированные данные изображения. † |
| `context` | `@` | Контекст приложения, передаваемый обработчику записи изображения. † |
| `x` | `int` | Ширина исходного изображения JPEG в пикселях. † |
| `y` | `int` | Высота исходного изображения JPEG в пикселях. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |
| `quality` | `int` | Запрошенное качество кодирования JPEG. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_jpg_strided_to_func ( stbi_write_func * func , void * context , int x , int y , int comp , const void * data , ptrdiff_t stride_in_bytes , int quality )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_jpg_strided_to_func`](../image.lm2#L77476):**

```lm2
image\stb\stbi_write_jpg_strided_to_func(input_func input_context input_x input_y input_comp input_data input_stride_in_bytes input_quality)
```

**Реализация в заголовке:** [stb_image_write.h:1800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1800) · [Адаптер LMX: image.lm2:77459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77459)

Источник: [stb_image_write.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-225) · [Адаптер LMX: image.lm2:77459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77459) · [stb_image_write.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-225) · [Адаптер LMX: image.lm2:77459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77459)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_0882fbcc24af6f94"></a>
## `stbi_write_jpg_to_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `@stbi_write_func` | Обработчик, получающий закодированные данные изображения. † |
| `context` | `@` | Контекст приложения, передаваемый обработчику записи изображения. † |
| `x` | `int` | Ширина исходного изображения JPEG в пикселях. † |
| `y` | `int` | Высота исходного изображения JPEG в пикселях. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @` | Пиксели изображения, передаваемые записывателю изображения. † |
| `quality` | `int` | Запрошенное качество кодирования JPEG. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_jpg_to_func ( stbi_write_func * func , void * context , int x , int y , int comp , const void * data , int quality )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_jpg_to_func`](../image.lm2#L77412):**

```lm2
image\stb\stbi_write_jpg_to_func(input_func input_context input_x input_y input_comp input_data input_quality)
```

**Реализация в заголовке:** [stb_image_write.h:1808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1808) · [Адаптер LMX: image.lm2:77397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77397)

Источник: [stb_image_write.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-220) · [Адаптер LMX: image.lm2:77397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77397) · [stb_image_write.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-220) · [Адаптер LMX: image.lm2:77397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77397)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_76cc157f49b4c6ed"></a>
## `stbi_write_png`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_png ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_png`](../image.lm2#L76217):**

```lm2
image\stb\stbi_write_png(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
```

**Реализация в заголовке:** [stb_image_write.h:1403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1403) · [Адаптер LMX: image.lm2:76194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76194)

Источник: [stb_image_write.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-198) · [Адаптер LMX: image.lm2:76194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76194)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_cd058da881dd03c8"></a>
## `stbi_write_png_to_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `@stbi_write_func` | Обработчик, получающий закодированные данные изображения. † |
| `context` | `@` | Контекст приложения, передаваемый обработчику записи изображения. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_png_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_png_to_func`](../image.lm2#L77443):**

```lm2
image\stb\stbi_write_png_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
```

**Реализация в заголовке:** [stb_image_write.h:1419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1419) · [Адаптер LMX: image.lm2:77417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77417)

Источник: [stb_image_write.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-216) · [Адаптер LMX: image.lm2:77417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77417)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_0148f501eb511ee9"></a>
## `stbi_write_tga`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @` | Пиксели изображения, передаваемые записывателю изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_tga ( char const * filename , int w , int h , int comp , const void * data )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_tga`](../image.lm2#L76171):**

```lm2
image\stb\stbi_write_tga(input_filename input_w input_h input_comp input_data)
```

**Реализация в заголовке:** [stb_image_write.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-737) · [Адаптер LMX: image.lm2:76151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76151)

Источник: [stb_image_write.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-200) · [Адаптер LMX: image.lm2:76151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76151)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_2f0fb5a827958057"></a>
## `stbi_write_tga_strided`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_tga_strided ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_tga_strided`](../image.lm2#L76227):**

```lm2
image\stb\stbi_write_tga_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
```

**Реализация в заголовке:** [stb_image_write.h:726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-726) · [Адаптер LMX: image.lm2:76194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76194)

Источник: [stb_image_write.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-205) · [Адаптер LMX: image.lm2:76194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76194)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4ab832acd61d92df"></a>
## `stbi_write_tga_strided_to_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `@stbi_write_func` | Обработчик, получающий закодированные данные изображения. † |
| `context` | `@` | Контекст приложения, передаваемый обработчику записи изображения. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_tga_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_tga_strided_to_func`](../image.lm2#L77454):**

```lm2
image\stb\stbi_write_tga_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
```

**Реализация в заголовке:** [stb_image_write.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-712) · [Адаптер LMX: image.lm2:77417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77417)

Источник: [stb_image_write.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-223) · [Адаптер LMX: image.lm2:77417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77417)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_d19eab730276fe09"></a>
## `stbi_write_tga_to_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `@stbi_write_func` | Обработчик, получающий закодированные данные изображения. † |
| `context` | `@` | Контекст приложения, передаваемый обработчику записи изображения. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const: @` | Пиксели изображения, передаваемые записывателю изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_tga_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_tga_to_func`](../image.lm2#L77392):**

```lm2
image\stb\stbi_write_tga_to_func(input_func input_context input_w input_h input_comp input_data)
```

**Реализация в заголовке:** [stb_image_write.h:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-720) · [Адаптер LMX: image.lm2:77369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77369)

Источник: [stb_image_write.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-218) · [Адаптер LMX: image.lm2:77369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77369)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_a9e633ae3dc3039a"></a>
## `stbi_zlib_decode_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obuffer` | `@char` | Целевой буфер распакованных байтов. † |
| `olen` | `int` | Вместимость целевого буфера распаковки. † |
| `ibuffer` | `const: @char` | Входные сжатые байты zlib или чистого DEFLATE. † |
| `ilen` | `int` | Длина сжатых входных данных в байтах. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_zlib_decode_buffer ( char * obuffer , int olen , const char * ibuffer , int ilen )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_zlib_decode_buffer`](../image.lm2#L76883):**

```lm2
image\stb\stbi_zlib_decode_buffer(input_obuffer input_olen input_ibuffer input_ilen)
```

Источник: [stb_image.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-596) · [Адаптер LMX: image.lm2:76872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76872) · [stb_image.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-596) · [Адаптер LMX: image.lm2:76872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76872)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:596 (stb: stbi_zlib_decode_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-596) · [Адаптер LMX: image.lm2:76872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76872)


<a id="method-capi_6769853cc17a587f"></a>
## `stbi_zlib_decode_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @char` | Входные сжатые байты zlib или чистого DEFLATE. † |
| `len` | `int` | Длина сжатых входных данных в байтах. † |
| `outlen` | `@int` | Место возврата количества распакованных байтов. † |

**Тип результата LMX:** `@char`.

```c
STBIDEF char * stbi_zlib_decode_malloc ( const char * buffer , int len , int * outlen )
```

**Нативный результат:** `char *`.

**Форма вызова [`stbi_zlib_decode_malloc`](../image.lm2#L76294):**

```lm2
image\stb\stbi_zlib_decode_malloc(input_buffer input_len input_outlen)
```

Источник: [stb_image.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-595) · [Адаптер LMX: image.lm2:76285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76285) · [stb_image.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-595) · [Адаптер LMX: image.lm2:76285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76285)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:595 (stb: stbi_zlib_decode_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-595) · [Адаптер LMX: image.lm2:76285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76285)


<a id="method-capi_ea955e0063a4c42e"></a>
## `stbi_zlib_decode_malloc_guesssize`

Клиент ZLIB — используется PNG, доступен для других целей.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @char` | Входные сжатые байты zlib или чистого DEFLATE. † |
| `len` | `int` | Длина сжатых входных данных в байтах. † |
| `initial_size` | `int` | Начальный размер выделения для растущего буфера распаковки. † |
| `outlen` | `@int` | Место возврата количества распакованных байтов. † |

**Тип результата LMX:** `@char`.

```c
STBIDEF char * stbi_zlib_decode_malloc_guesssize ( const char * buffer , int len , int initial_size , int * outlen )
```

**Нативный результат:** `char *`.

**Форма вызова [`stbi_zlib_decode_malloc_guesssize`](../image.lm2#L76263):**

```lm2
image\stb\stbi_zlib_decode_malloc_guesssize(input_buffer input_len input_initial_size input_outlen)
```

<a id="worked-capi_ea955e0063a4c42e"></a>
**Пример на LMX · `stbi_zlib_decode_malloc_guesssize`**

Сохраним адрес, возвращённый `stbi_zlib_decode_malloc_guesssize`, и проверим его перед обращением к данным.

```lm2
@char: address := image\stb\stbi_zlib_decode_malloc_guesssize(buffer len initial_size outlen)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [stb_image.h:4600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-4600) · [Адаптер LMX: image.lm2:76252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76252)

Источник: [stb_image.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-591) · [Адаптер LMX: image.lm2:76252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76252) · [stb_image.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-593) · [Адаптер LMX: image.lm2:76252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76252) · [stb_image.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-593) · [Адаптер LMX: image.lm2:76252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76252)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:593 (stb: stbi_zlib_decode_malloc_guesssize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-593) · [Адаптер LMX: image.lm2:76252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76252)


<a id="method-capi_c66a0c5218e9642b"></a>
## `stbi_zlib_decode_malloc_guesssize_headerflag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @char` | Входные сжатые байты zlib или чистого DEFLATE. † |
| `len` | `int` | Длина сжатых входных данных в байтах. † |
| `initial_size` | `int` | Начальный размер выделения для растущего буфера распаковки. † |
| `outlen` | `@int` | Место возврата количества распакованных байтов. † |
| `parse_header` | `int` | Признак разбора заголовка zlib вокруг потока DEFLATE. † |

**Тип результата LMX:** `@char`.

```c
STBIDEF char * stbi_zlib_decode_malloc_guesssize_headerflag ( const char * buffer , int len , int initial_size , int * outlen , int parse_header )
```

**Нативный результат:** `char *`.

**Форма вызова [`stbi_zlib_decode_malloc_guesssize_headerflag`](../image.lm2#L76280):**

```lm2
image\stb\stbi_zlib_decode_malloc_guesssize_headerflag(input_buffer input_len input_initial_size input_outlen input_parse_header)
```

**Реализация в заголовке:** [stb_image.h:4621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-4621) · [Адаптер LMX: image.lm2:76268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76268)

Источник: [stb_image.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-594) · [Адаптер LMX: image.lm2:76268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76268) · [stb_image.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-594) · [Адаптер LMX: image.lm2:76268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76268)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:594 (stb: stbi_zlib_decode_malloc_guesssize_headerflag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-594) · [Адаптер LMX: image.lm2:76268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76268)


<a id="method-capi_8762bef6a229dccd"></a>
## `stbi_zlib_decode_noheader_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obuffer` | `@char` | Целевой буфер распакованных байтов. † |
| `olen` | `int` | Вместимость целевого буфера распаковки. † |
| `ibuffer` | `const: @char` | Входные сжатые байты zlib или чистого DEFLATE. † |
| `ilen` | `int` | Длина сжатых входных данных в байтах. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_zlib_decode_noheader_buffer ( char * obuffer , int olen , const char * ibuffer , int ilen )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_zlib_decode_noheader_buffer`](../image.lm2#L76891):**

```lm2
image\stb\stbi_zlib_decode_noheader_buffer(input_obuffer input_olen input_ibuffer input_ilen)
```

**Реализация в заголовке:** [stb_image.h:4664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-4664) · [Адаптер LMX: image.lm2:76872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76872)

Источник: [stb_image.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:76872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76872) · [stb_image.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:76872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76872)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:599 (stb: stbi_zlib_decode_noheader_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:76872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76872)


<a id="method-capi_c9689ef6f7256d9e"></a>
## `stbi_zlib_decode_noheader_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @char` | Входные сжатые байты zlib или чистого DEFLATE. † |
| `len` | `int` | Длина сжатых входных данных в байтах. † |
| `outlen` | `@int` | Место возврата количества распакованных байтов. † |

**Тип результата LMX:** `@char`.

```c
STBIDEF char * stbi_zlib_decode_noheader_malloc ( const char * buffer , int len , int * outlen )
```

**Нативный результат:** `char *`.

**Форма вызова [`stbi_zlib_decode_noheader_malloc`](../image.lm2#L76301):**

```lm2
image\stb\stbi_zlib_decode_noheader_malloc(input_buffer input_len input_outlen)
```

Источник: [stb_image.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-598) · [Адаптер LMX: image.lm2:76285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76285) · [stb_image.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-598) · [Адаптер LMX: image.lm2:76285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76285)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:598 (stb: stbi_zlib_decode_noheader_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-598) · [Адаптер LMX: image.lm2:76285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76285)


<a id="method-capi_3af6b0963c29cc16"></a>
## `stbir_build_samplers`

===============================================================

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |

**Тип результата LMX:** `int`.

```c
STBIRDEF int stbir_build_samplers ( STBIR_RESIZE * resize )
```

**Нативный результат:** `int`.

**Форма вызова [`stbir_build_samplers`](../image.lm2#L78126):**

```lm2
image\stb\stbir_build_samplers(input_resize)
```

<a id="worked-capi_3af6b0963c29cc16"></a>
**Пример на LMX · `stbir_build_samplers`**

Сверим ответ `stbir_build_samplers` с контрольным значением `expected` того же типа.

```lm2
int: observed := image\stb\stbir_build_samplers(resize), matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

=========================================================== Вы можете вызвать build_samplers, чтобы предварительно построить все внутренние данные, которые нам нужны для повторной выборки.
Затем, если вы вызовете resize_extended много раз с одним и тем же размером, вы заплатите стоимость только один раз.
Если вы позвоните build_samplers, в конечном итоге вам придется позвонить free_samplers.
--------------------------------

При этом создаются сэмплеры и выполняется одно распределение.

</details>

**Реализация в заголовке:** [stb_image_resize2.h:10019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10019) · [Адаптер LMX: image.lm2:78120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78120)

Источник: [stb_image_resize2.h:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-746) · [Адаптер LMX: image.lm2:78120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78120) · [stb_image_resize2.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-757) · [Адаптер LMX: image.lm2:78120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78120)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_0153428a8ff2c4e0"></a>
## `stbir_build_samplers_with_splits`

=========================================================== Используйте эти function для многопоточности. 1) Сначала вы вызываете stbir_build_samplers_with_splits в main thread 2) Затем stbir_resize_extended_split в каждом thread 3) stbir_free_samplers , когда это делается в main thread --------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `try_splits` | `int` | Запрошенное число частей работы, учитываемое при построении фильтров изменения размера. † |

**Тип результата LMX:** `int`.

```c
STBIRDEF int stbir_build_samplers_with_splits ( STBIR_RESIZE * resize , int try_splits )
```

**Нативный результат:** `int`.

**Форма вызова [`stbir_build_samplers_with_splits`](../image.lm2#L76680):**

```lm2
image\stb\stbir_build_samplers_with_splits(input_resize input_try_splits)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это создаст сэмплеры для потоковой обработки.
Вы можете указать количество thread, которые хотите использовать (try_splits).
Он возвращает количество разбиений (thread), с помощью которых вы можете его вызвать.
Это может быть меньше: когда изображение не может быть разделено таким количеством способов или когда оценка сборки говорит, что большее количество thread не поможет.

</details>

**Реализация в заголовке:** [stb_image_resize2.h:10003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10003) · [Адаптер LMX: image.lm2:76670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76670)

Источник: [stb_image_resize2.h:768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-768) · [Адаптер LMX: image.lm2:76670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76670) · [stb_image_resize2.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-781) · [Адаптер LMX: image.lm2:76670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76670) · [stb_image_resize2.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-781) · [Адаптер LMX: image.lm2:76670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76670)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4aef9a118ed58a70"></a>
## `stbir_free_samplers`

Вы должны позвонить сюда, если вы звоните stbir_build_samplers или stbir_build_samplers_with_splits.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |

```c
STBIRDEF void stbir_free_samplers ( STBIR_RESIZE * resize )
```

**Нативный результат:** `void`.

**Форма вызова [`stbir_free_samplers`](../image.lm2#L78140):**

```lm2
image\stb\stbir_free_samplers(input_resize)
```

**Реализация в заголовке:** [stb_image_resize2.h:9993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9993) · [Адаптер LMX: image.lm2:78135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78135)

Источник: [stb_image_resize2.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-759) · [Адаптер LMX: image.lm2:78135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78135) · [stb_image_resize2.h:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-760) · [Адаптер LMX: image.lm2:78135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78135)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_b014bfb1105a2983"></a>
## `stbir_resize`

средний API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input_pixels` | `const: @` | Пиксельные данные обрабатываемого изображения. † |
| `input_w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `input_h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `input_stride_in_bytes` | `stbir_int64` | Расстояние в байтах между соседними строками изображения. † |
| `output_pixels` | `@` | Пиксельные данные обрабатываемого изображения. † |
| `output_w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `output_h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `output_stride_in_bytes` | `stbir_int64` | Расстояние в байтах между соседними строками изображения. † |
| `pixel_layout` | `stbir_pixel_layout` | Порядок каналов и размещение альфа-компоненты пикселей. † |
| `data_type` | `stbir_datatype` | Числовое представление каждой компоненты пикселя. † |
| `edge` | `stbir_edge` | Режим обработки границ при пересчёте изображения. † |
| `filter` | `stbir_filter` | Фильтр пересчёта при изменении размера. † |

**Тип результата LMX:** `@`.

```c
STBIRDEF void * stbir_resize ( const void * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , void * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_layout , stbir_datatype data_type , stbir_edge edge , stbir_filter filter )
```

**Нативный результат:** `void *`.

**Форма вызова [`stbir_resize`](../image.lm2#L76474):**

```lm2
image\stb\stbir_resize(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_layout input_data_type input_edge input_filter)
```

**Реализация в заголовке:** [stb_image_resize2.h:10186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10186) · [Адаптер LMX: image.lm2:76448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76448)

Источник: [stb_image_resize2.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-601) · [Адаптер LMX: image.lm2:76448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76448) · [stb_image_resize2.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-602) · [Адаптер LMX: image.lm2:76448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76448) · [stb_image_resize2.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-602) · [Адаптер LMX: image.lm2:76448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76448)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1188ed2139a37eec"></a>
## `stbir_resize_build_profile_info`

используйте после вызова stbir_resize_extended (или stbir_build_samplers или stbir_build_samplers_with_splits)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out_info` | `@STBIR_PROFILE_INFO` | Структура результата с временными или профильными данными изменения размера. † |
| `resize` | `const: @STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |

```c
STBIRDEF void stbir_resize_build_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize )
```

**Нативный результат:** `void`.

**Форма вызова [`stbir_resize_build_profile_info`](../image.lm2#L76587):**

```lm2
image\stb\stbir_resize_build_profile_info(input_out_info input_resize)
```

**Реализация в заголовке:** [stb_image_resize2.h:10198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10198) · [Адаптер LMX: image.lm2:76580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76580)

Источник: [stb_image_resize2.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-875) · [Адаптер LMX: image.lm2:76580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76580) · [stb_image_resize2.h:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-876) · [Адаптер LMX: image.lm2:76580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76580) · [stb_image_resize2.h:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-876) · [Адаптер LMX: image.lm2:76580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76580)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_e256e4651278c9a2"></a>
## `stbir_resize_extended`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |

**Тип результата LMX:** `int`.

```c
STBIRDEF int stbir_resize_extended ( STBIR_RESIZE * resize )
```

**Нативный результат:** `int`.

**Форма вызова [`stbir_resize_extended`](../image.lm2#L78131):**

```lm2
image\stb\stbir_resize_extended(input_resize)
```

<a id="worked-capi_e256e4651278c9a2"></a>
**Пример на LMX · `stbir_resize_extended`**

Сверим ответ `stbir_resize_extended` с контрольным значением `expected` того же типа.

```lm2
int: observed := image\stb\stbir_resize_extended(resize), matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация в заголовке:** [stb_image_resize2.h:10024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10024) · [Адаптер LMX: image.lm2:78120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78120)

Источник: [stb_image_resize2.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-765) · [Адаптер LMX: image.lm2:78120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78120)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_815bd6999038b718"></a>
## `stbir_resize_extended_profile_info`

использовать после вызова stbir_resize_extended

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out_info` | `@STBIR_PROFILE_INFO` | Структура результата с временными или профильными данными изменения размера. † |
| `resize` | `const: @STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |

```c
STBIRDEF void stbir_resize_extended_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize )
```

**Нативный результат:** `void`.

**Форма вызова [`stbir_resize_extended_profile_info`](../image.lm2#L76594):**

```lm2
image\stb\stbir_resize_extended_profile_info(input_out_info input_resize)
```

**Реализация в заголовке:** [stb_image_resize2.h:10250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10250) · [Адаптер LMX: image.lm2:76580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76580)

Источник: [stb_image_resize2.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-878) · [Адаптер LMX: image.lm2:76580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76580) · [stb_image_resize2.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-879) · [Адаптер LMX: image.lm2:76580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76580) · [stb_image_resize2.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-879) · [Адаптер LMX: image.lm2:76580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76580)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_03897341e6f0702f"></a>
## `stbir_resize_extended_split`

Эта function выполняет разделение изменения размера (вы вызываете эту function для каждого разделения в нескольких thread). Разделение — это часть выходного пиксельного пространства изменения размера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `split_start` | `int` | Индекс первой обрабатываемой части изменения размера. † |
| `split_count` | `int` | Количество последовательных обрабатываемых частей изменения размера. † |

**Тип результата LMX:** `int`.

```c
STBIRDEF int stbir_resize_extended_split ( STBIR_RESIZE * resize , int split_start , int split_count )
```

**Нативный результат:** `int`.

**Форма вызова [`stbir_resize_extended_split`](../image.lm2#L76695):**

```lm2
image\stb\stbir_resize_extended_split(input_resize input_split_start input_split_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обратите внимание, что вы должны вызвать stbir_build_samplers_with_splits перед stbir_resize_extended_split!

Обычно вы всегда будете называть stbir_resize_extended_split с split_start как thread_index и "1" для split_count.
Но если у вас возникла странная ситуация, когда вам MIGHT нужны thread 8, а иногда только thread 4, вы можете использовать 0,2,4,6  для split_start и использовать "2" для split_count каждый раз, чтобы превратиться в Изменение размера резьбы 4. (Это необычно).

</details>

**Реализация в заголовке:** [stb_image_resize2.h:10062](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10062) · [Адаптер LMX: image.lm2:76685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76685)

Источник: [stb_image_resize2.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-783) · [Адаптер LMX: image.lm2:76685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76685) · [stb_image_resize2.h:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-794) · [Адаптер LMX: image.lm2:76685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76685) · [stb_image_resize2.h:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-794) · [Адаптер LMX: image.lm2:76685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76685)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_ff6fed144300de9e"></a>
## `stbir_resize_float_linear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input_pixels` | `const: @float` | Пиксельные данные обрабатываемого изображения. † |
| `input_w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `input_h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `input_stride_in_bytes` | `stbir_int64` | Расстояние в байтах между соседними строками изображения. † |
| `output_pixels` | `@float` | Пиксельные данные обрабатываемого изображения. † |
| `output_w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `output_h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `output_stride_in_bytes` | `stbir_int64` | Расстояние в байтах между соседними строками изображения. † |
| `pixel_type` | `stbir_pixel_layout` | Порядок каналов и размещение альфа-компоненты пикселей. † |

**Тип результата LMX:** `@float`.

```c
STBIRDEF float * stbir_resize_float_linear ( const float * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , float * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_type )
```

**Нативный результат:** `float *`.

**Форма вызова [`stbir_resize_float_linear`](../image.lm2#L76405):**

```lm2
image\stb\stbir_resize_float_linear(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_type)
```

**Реализация в заголовке:** [stb_image_resize2.h:10176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10176) · [Адаптер LMX: image.lm2:76386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76386)

Источник: [stb_image_resize2.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-549) · [Адаптер LMX: image.lm2:76386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76386) · [stb_image_resize2.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-549) · [Адаптер LMX: image.lm2:76386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76386)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1fe61da615a9aed5"></a>
## `stbir_resize_init`

API расширенной сложности

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `input_pixels` | `const: @` | Пиксельные данные обрабатываемого изображения. † |
| `input_w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `input_h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `input_stride_in_bytes` | `stbir_int64` | Stride может быть zero |
| `output_pixels` | `@` | Пиксельные данные обрабатываемого изображения. † |
| `output_w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `output_h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `output_stride_in_bytes` | `stbir_int64` | Stride может быть zero |
| `pixel_layout` | `stbir_pixel_layout` | Порядок каналов и размещение альфа-компоненты пикселей. † |
| `data_type` | `stbir_datatype` | Числовое представление каждой компоненты пикселя. † |

```c
STBIRDEF void stbir_resize_init ( STBIR_RESIZE * resize , const void * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , void * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_layout , stbir_datatype data_type )
```

**Нативный результат:** `void`.

**Форма вызова [`stbir_resize_init`](../image.lm2#L76637):**

```lm2
image\stb\stbir_resize_init(input_resize input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_layout input_data_type)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Во-первых, вы всегда должны вызывать stbir_resize_init в structure изменения размера перед любыми другими вызовами!

</details>

**Реализация в заголовке:** [stb_image_resize2.h:9731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9731) · [Адаптер LMX: image.lm2:76614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76614)

Источник: [stb_image_resize2.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-684) · [Адаптер LMX: image.lm2:76614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76614) · [stb_image_resize2.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-688) · [Адаптер LMX: image.lm2:76614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76614) · [stb_image_resize2.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-688) · [Адаптер LMX: image.lm2:76614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76614) · [stb_image_resize2.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-689) · [Адаптер LMX: image.lm2:76614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76614) · [stb_image_resize2.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-690) · [Адаптер LMX: image.lm2:76614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76614)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_8fb79974020cb91d"></a>
## `stbir_resize_split_profile_info`

использовать после вызова stbir_resize_extended_split

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out_info` | `@STBIR_PROFILE_INFO` | Структура результата с временными или профильными данными изменения размера. † |
| `resize` | `const: @STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `split_start` | `int` | Индекс первой обрабатываемой части изменения размера. † |
| `split_num` | `int` | Индекс части изменения размера, для которой запрашивается профиль. † |

```c
STBIRDEF void stbir_resize_split_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize , int split_start , int split_num )
```

**Нативный результат:** `void`.

**Форма вызова [`stbir_resize_split_profile_info`](../image.lm2#L76609):**

```lm2
image\stb\stbir_resize_split_profile_info(input_out_info input_resize input_split_start input_split_num)
```

**Реализация в заголовке:** [stb_image_resize2.h:10212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10212) · [Адаптер LMX: image.lm2:76599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76599)

Источник: [stb_image_resize2.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-881) · [Адаптер LMX: image.lm2:76599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76599) · [stb_image_resize2.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-882) · [Адаптер LMX: image.lm2:76599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76599) · [stb_image_resize2.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-882) · [Адаптер LMX: image.lm2:76599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76599)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1819c98f201f7a77"></a>
## `stbir_resize_uint8_linear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input_pixels` | `const: @uchar` | Пиксельные данные обрабатываемого изображения. † |
| `input_w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `input_h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `input_stride_in_bytes` | `stbir_int64` | Расстояние в байтах между соседними строками изображения. † |
| `output_pixels` | `@uchar` | Пиксельные данные обрабатываемого изображения. † |
| `output_w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `output_h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `output_stride_in_bytes` | `stbir_int64` | Расстояние в байтах между соседними строками изображения. † |
| `pixel_type` | `stbir_pixel_layout` | Порядок каналов и размещение альфа-компоненты пикселей. † |

**Тип результата LMX:** `@uchar`.

```c
STBIRDEF unsigned char * stbir_resize_uint8_linear ( const unsigned char * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , unsigned char * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_type )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`stbir_resize_uint8_linear`](../image.lm2#L76429):**

```lm2
image\stb\stbir_resize_uint8_linear(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_type)
```

**Реализация в заголовке:** [stb_image_resize2.h:10157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10157) · [Адаптер LMX: image.lm2:76410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76410)

Источник: [stb_image_resize2.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-545) · [Адаптер LMX: image.lm2:76410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76410) · [stb_image_resize2.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-545) · [Адаптер LMX: image.lm2:76410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76410)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_3d54da49d518a8c2"></a>
## `stbir_resize_uint8_srgb`

=========================================================== Простое-сложное API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input_pixels` | `const: @uchar` | Пиксельные данные обрабатываемого изображения. † |
| `input_w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `input_h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `input_stride_in_bytes` | `stbir_int64` | Расстояние в байтах между соседними строками изображения. † |
| `output_pixels` | `@uchar` | Пиксельные данные обрабатываемого изображения. † |
| `output_w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `output_h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `output_stride_in_bytes` | `stbir_int64` | Расстояние в байтах между соседними строками изображения. † |
| `pixel_type` | `stbir_pixel_layout` | Порядок каналов и размещение альфа-компоненты пикселей. † |

**Тип результата LMX:** `@uchar`.

```c
STBIRDEF unsigned char * stbir_resize_uint8_srgb ( const unsigned char * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , unsigned char * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_type )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`stbir_resize_uint8_srgb`](../image.lm2#L76443):**

```lm2
image\stb\stbir_resize_uint8_srgb(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_type)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если output_pixels равен NULL (0), , то мы выделим buffer и вернем его вам.
--------------------------------

</details>

**Реализация в заголовке:** [stb_image_resize2.h:10166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10166) · [Адаптер LMX: image.lm2:76410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76410)

Источник: [stb_image_resize2.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-535) · [Адаптер LMX: image.lm2:76410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76410) · [stb_image_resize2.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-541) · [Адаптер LMX: image.lm2:76410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76410) · [stb_image_resize2.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-541) · [Адаптер LMX: image.lm2:76410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76410)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_08200c0bdf2b84ca"></a>
## `stbir_set_buffer_ptrs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `input_pixels` | `const: @` | Пиксельные данные обрабатываемого изображения. † |
| `input_stride_in_bytes` | `stbir_int64` | Расстояние в байтах между соседними строками изображения. † |
| `output_pixels` | `@` | Пиксельные данные обрабатываемого изображения. † |
| `output_stride_in_bytes` | `stbir_int64` | Расстояние в байтах между соседними строками изображения. † |

```c
STBIRDEF void stbir_set_buffer_ptrs ( STBIR_RESIZE * resize , const void * input_pixels , stbir_int64 input_stride_in_bytes , void * output_pixels , stbir_int64 output_stride_in_bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`stbir_set_buffer_ptrs`](../image.lm2#L76654):**

```lm2
image\stb\stbir_set_buffer_ptrs(input_resize input_input_pixels input_input_stride_in_bytes input_output_pixels input_output_stride_in_bytes)
```

**Реализация в заголовке:** [stb_image_resize2.h:9777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9777) · [Адаптер LMX: image.lm2:76642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76642)

Источник: [stb_image_resize2.h:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-700) · [Адаптер LMX: image.lm2:76642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76642)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_a51dff097f65b289"></a>
## `stbir_set_datatypes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `input_type` | `stbir_datatype` | Числовое представление компонент исходных пикселей. † |
| `output_type` | `stbir_datatype` | Числовое представление компонент целевых пикселей. † |

```c
STBIRDEF void stbir_set_datatypes ( STBIR_RESIZE * resize , stbir_datatype input_type , stbir_datatype output_type )
```

**Нативный результат:** `void`.

**Форма вызова [`stbir_set_datatypes`](../image.lm2#L76797):**

```lm2
image\stb\stbir_set_datatypes(input_resize input_input_type input_output_type)
```

**Реализация в заголовке:** [stb_image_resize2.h:9750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9750) · [Адаптер LMX: image.lm2:76790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76790)

Источник: [stb_image_resize2.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-697) · [Адаптер LMX: image.lm2:76790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76790) · [stb_image_resize2.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-697) · [Адаптер LMX: image.lm2:76790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76790)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_a507970306830b55"></a>
## `stbir_set_edgemodes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `horizontal_edge` | `stbir_edge` | Режим обработки границ вдоль горизонтальной оси изображения. † |
| `vertical_edge` | `stbir_edge` | Режим обработки границ вдоль вертикальной оси изображения. † |

**Тип результата LMX:** `int`.

```c
STBIRDEF int stbir_set_edgemodes ( STBIR_RESIZE * resize , stbir_edge horizontal_edge , stbir_edge vertical_edge )
```

**Нативный результат:** `int`.

**Форма вызова [`stbir_set_edgemodes`](../image.lm2#L76810):**

```lm2
image\stb\stbir_set_edgemodes(input_resize input_horizontal_edge input_vertical_edge)
```

**Реализация в заголовке:** [stb_image_resize2.h:9788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9788) · [Адаптер LMX: image.lm2:76802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76802)

Источник: [stb_image_resize2.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-710) · [Адаптер LMX: image.lm2:76802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76802) · [stb_image_resize2.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-710) · [Адаптер LMX: image.lm2:76802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76802)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_807d4f994d675e39"></a>
## `stbir_set_filter_callbacks`

Старая версия callback фильтра (для обратной совместимости) — для нового кода используйте stbir_set_filter_callbacks_new.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `horizontal_filter` | `@stbir__kernel_callback` | Горизонтальный фильтр пересчёта или его функция обратного вызова. † |
| `horizontal_support` | `@stbir__support_callback` | Функция, определяющая область поддержки горизонтального фильтра. † |
| `vertical_filter` | `@stbir__kernel_callback` | Вертикальный фильтр пересчёта или его функция обратного вызова. † |
| `vertical_support` | `@stbir__support_callback` | Функция, определяющая область поддержки вертикального фильтра. † |

**Тип результата LMX:** `int`.

```c
STBIRDEF int stbir_set_filter_callbacks ( STBIR_RESIZE * resize , stbir__kernel_callback * horizontal_filter , stbir__support_callback * horizontal_support , stbir__kernel_callback * vertical_filter , stbir__support_callback * vertical_support )
```

**Нативный результат:** `int`.

**Форма вызова [`stbir_set_filter_callbacks`](../image.lm2#L76772):**

```lm2
image\stb\stbir_set_filter_callbacks(input_resize input_horizontal_filter input_horizontal_support input_vertical_filter input_vertical_support)
```

**Реализация в заголовке:** [stb_image_resize2.h:9824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9824) · [Адаптер LMX: image.lm2:76757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76757)

Источник: [stb_image_resize2.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-734) · [Адаптер LMX: image.lm2:76757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76757) · [stb_image_resize2.h:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-735) · [Адаптер LMX: image.lm2:76757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76757) · [stb_image_resize2.h:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-735) · [Адаптер LMX: image.lm2:76757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76757)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_dcf819341bbba78a"></a>
## `stbir_set_filter_callbacks_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `horizontal_filter` | `@stbir__kernel_callback_new` | Горизонтальный фильтр пересчёта или его функция обратного вызова. † |
| `horizontal_support` | `@stbir__support_callback_new` | Функция, определяющая область поддержки горизонтального фильтра. † |
| `horizontal_radius` | `@stbir__radius_callback_new` | Радиус поддержки горизонтального фильтра. † |
| `vertical_filter` | `@stbir__kernel_callback_new` | Вертикальный фильтр пересчёта или его функция обратного вызова. † |
| `vertical_support` | `@stbir__support_callback_new` | Функция, определяющая область поддержки вертикального фильтра. † |
| `vertical_radius` | `@stbir__radius_callback_new` | Радиус поддержки вертикального фильтра. † |

**Тип результата LMX:** `int`.

```c
STBIRDEF int stbir_set_filter_callbacks_new ( STBIR_RESIZE * resize , stbir__kernel_callback_new * horizontal_filter , stbir__support_callback_new * horizontal_support , stbir__radius_callback_new * horizontal_radius , stbir__kernel_callback_new * vertical_filter , stbir__support_callback_new * vertical_support , stbir__radius_callback_new * vertical_radius )
```

**Нативный результат:** `int`.

**Форма вызова [`stbir_set_filter_callbacks_new`](../image.lm2#L76752):**

```lm2
image\stb\stbir_set_filter_callbacks_new(input_resize input_horizontal_filter input_horizontal_support input_horizontal_radius input_vertical_filter input_vertical_support input_vertical_radius)
```

**Реализация в заголовке:** [stb_image_resize2.h:9804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9804) · [Адаптер LMX: image.lm2:76735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76735)

Источник: [stb_image_resize2.h:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-732) · [Адаптер LMX: image.lm2:76735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76735) · [stb_image_resize2.h:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-732) · [Адаптер LMX: image.lm2:76735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76735)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_d5f73500c85f6c54"></a>
## `stbir_set_filters`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `horizontal_filter` | `stbir_filter` | Горизонтальный фильтр пересчёта или его функция обратного вызова. † |
| `vertical_filter` | `stbir_filter` | Вертикальный фильтр пересчёта или его функция обратного вызова. † |

**Тип результата LMX:** `int`.

```c
STBIRDEF int stbir_set_filters ( STBIR_RESIZE * resize , stbir_filter horizontal_filter , stbir_filter vertical_filter )
```

**Нативный результат:** `int`.

**Форма вызова [`stbir_set_filters`](../image.lm2#L76823):**

```lm2
image\stb\stbir_set_filters(input_resize input_horizontal_filter input_vertical_filter)
```

**Реализация в заголовке:** [stb_image_resize2.h:9796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9796) · [Адаптер LMX: image.lm2:76815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76815)

Источник: [stb_image_resize2.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-712) · [Адаптер LMX: image.lm2:76815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76815) · [stb_image_resize2.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-712) · [Адаптер LMX: image.lm2:76815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76815)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_a8fd8a9c6520e220"></a>
## `stbir_set_input_subrect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `s0` | `stbir_real` | Нормализованная координата левой границы исходной области изображения. † |
| `t0` | `stbir_real` | Нормализованная координата верхней границы исходной области изображения. † |
| `s1` | `stbir_real` | Нормализованная координата правой границы исходной области изображения. † |
| `t1` | `stbir_real` | Нормализованная координата нижней границы исходной области изображения. † |

**Тип результата LMX:** `int`.

```c
STBIRDEF int stbir_set_input_subrect ( STBIR_RESIZE * resize , stbir_real s0 , stbir_real t0 , stbir_real s1 , stbir_real t1 )
```

**Нативный результат:** `int`.

**Форма вызова [`stbir_set_input_subrect`](../image.lm2#L76851):**

```lm2
image\stb\stbir_set_input_subrect(input_resize input_s0 input_t0 input_s1 input_t1)
```

**Реализация в заголовке:** [stb_image_resize2.h:9856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9856) · [Адаптер LMX: image.lm2:76841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76841)

Источник: [stb_image_resize2.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-738) · [Адаптер LMX: image.lm2:76841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76841) · [stb_image_resize2.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-738) · [Адаптер LMX: image.lm2:76841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76841)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_763d5770bb2dd361"></a>
## `stbir_set_non_pm_alpha_speed_over_quality`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `non_pma_alpha_speed_over_quality` | `int` | Признак предпочтения скорости качеству при пересчёте альфа без предварительного умножения. † |

**Тип результата LMX:** `int`.

```c
STBIRDEF int stbir_set_non_pm_alpha_speed_over_quality ( STBIR_RESIZE * resize , int non_pma_alpha_speed_over_quality )
```

**Нативный результат:** `int`.

**Форма вызова [`stbir_set_non_pm_alpha_speed_over_quality`](../image.lm2#L76666):**

```lm2
image\stb\stbir_set_non_pm_alpha_speed_over_quality(input_resize input_non_pma_alpha_speed_over_quality)
```

**Реализация в заголовке:** [stb_image_resize2.h:9849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9849) · [Адаптер LMX: image.lm2:76659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76659)

Источник: [stb_image_resize2.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-745) · [Адаптер LMX: image.lm2:76659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76659) · [stb_image_resize2.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-745) · [Адаптер LMX: image.lm2:76659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76659)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4aeb4be2ab780d7c"></a>
## `stbir_set_output_pixel_subrect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `subx` | `int` | Горизонтальное начало подобласти пикселей. † |
| `suby` | `int` | Вертикальное начало подобласти пикселей. † |
| `subw` | `int` | Ширина подобласти пикселей. † |
| `subh` | `int` | Высота подобласти пикселей. † |

**Тип результата LMX:** `int`.

```c
STBIRDEF int stbir_set_output_pixel_subrect ( STBIR_RESIZE * resize , int subx , int suby , int subw , int subh )
```

**Нативный результат:** `int`.

**Форма вызова [`stbir_set_output_pixel_subrect`](../image.lm2#L76710):**

```lm2
image\stb\stbir_set_output_pixel_subrect(input_resize input_subx input_suby input_subw input_subh)
```

**Реализация в заголовке:** [stb_image_resize2.h:9876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9876) · [Адаптер LMX: image.lm2:76700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76700)

Источник: [stb_image_resize2.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-739) · [Адаптер LMX: image.lm2:76700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76700) · [stb_image_resize2.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-739) · [Адаптер LMX: image.lm2:76700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76700)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_9be0ea0f30ac903e"></a>
## `stbir_set_pixel_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `input_cb` | `@stbir_input_callback` | Функция предоставления исходных пикселей. † |
| `output_cb` | `@stbir_output_callback` | Функция получения пересчитанных выходных пикселей. † |

```c
STBIRDEF void stbir_set_pixel_callbacks ( STBIR_RESIZE * resize , stbir_input_callback * input_cb , stbir_output_callback * output_cb )
```

**Нативный результат:** `void`.

**Форма вызова [`stbir_set_pixel_callbacks`](../image.lm2#L76785):**

```lm2
image\stb\stbir_set_pixel_callbacks(input_resize input_input_cb input_output_cb)
```

**Реализация в заголовке:** [stb_image_resize2.h:9758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9758) · [Адаптер LMX: image.lm2:76777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76777)

Источник: [stb_image_resize2.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-698) · [Адаптер LMX: image.lm2:76777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76777) · [stb_image_resize2.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-698) · [Адаптер LMX: image.lm2:76777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76777)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_f73351b628826de0"></a>
## `stbir_set_pixel_layouts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `input_pixel_layout` | `stbir_pixel_layout` | Порядок каналов исходных пикселей. † |
| `output_pixel_layout` | `stbir_pixel_layout` | Порядок каналов целевых пикселей. † |

**Тип результата LMX:** `int`.

```c
STBIRDEF int stbir_set_pixel_layouts ( STBIR_RESIZE * resize , stbir_pixel_layout input_pixel_layout , stbir_pixel_layout output_pixel_layout )
```

**Нативный результат:** `int`.

**Форма вызова [`stbir_set_pixel_layouts`](../image.lm2#L76836):**

```lm2
image\stb\stbir_set_pixel_layouts(input_resize input_input_pixel_layout input_output_pixel_layout)
```

**Реализация в заголовке:** [stb_image_resize2.h:9840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9840) · [Адаптер LMX: image.lm2:76828](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76828)

Источник: [stb_image_resize2.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-709) · [Адаптер LMX: image.lm2:76828](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76828) · [stb_image_resize2.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-709) · [Адаптер LMX: image.lm2:76828](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76828)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_99465efdbabc57e8"></a>
## `stbir_set_pixel_subrect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `subx` | `int` | Горизонтальное начало подобласти пикселей. † |
| `suby` | `int` | Вертикальное начало подобласти пикселей. † |
| `subw` | `int` | Ширина подобласти пикселей. † |
| `subh` | `int` | Высота подобласти пикселей. † |

**Тип результата LMX:** `int`.

```c
STBIRDEF int stbir_set_pixel_subrect ( STBIR_RESIZE * resize , int subx , int suby , int subw , int subh )
```

**Нативный результат:** `int`.

**Форма вызова [`stbir_set_pixel_subrect`](../image.lm2#L76719):**

```lm2
image\stb\stbir_set_pixel_subrect(input_resize input_subx input_suby input_subw input_subh)
```

**Реализация в заголовке:** [stb_image_resize2.h:9891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9891) · [Адаптер LMX: image.lm2:76700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76700)

Источник: [stb_image_resize2.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-737) · [Адаптер LMX: image.lm2:76700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76700) · [stb_image_resize2.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-737) · [Адаптер LMX: image.lm2:76700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76700)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_cd86b3d562392281"></a>
## `stbir_set_user_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
STBIRDEF void stbir_set_user_data ( STBIR_RESIZE * resize , void * user_data )
```

**Нативный результат:** `void`.

**Форма вызова [`stbir_set_user_data`](../image.lm2#L76730):**

```lm2
image\stb\stbir_set_user_data(input_resize input_user_data)
```

**Реализация в заголовке:** [stb_image_resize2.h:9770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9770) · [Адаптер LMX: image.lm2:76724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76724)

Источник: [stb_image_resize2.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-699) · [Адаптер LMX: image.lm2:76724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76724)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_75c40c0af4d9dd45"></a>
## `stbiw_convert_wchar_to_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@char` | Целевой байтовый буфер UTF-8. † |
| `bufferlen` | `size_t` | Длина или размер данных, на которые ссылается `buffer`. † |
| `input` | `const: @wchar_t` | Входные данные, используемые операцией. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbiw_convert_wchar_to_utf8 ( char * buffer , size_t bufferlen , const wchar_t * input )
```

**Нативный результат:** `int`.

**Форма вызова [`stbiw_convert_wchar_to_utf8`](../image.lm2#L76912):**

```lm2
image\stb\stbiw_convert_wchar_to_utf8(input_buffer input_bufferlen input_input)
```

<a id="worked-capi_75c40c0af4d9dd45"></a>
**Пример на LMX · `stbiw_convert_wchar_to_utf8`**

Сверим ответ `stbiw_convert_wchar_to_utf8` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := image\stb\stbiw_convert_wchar_to_utf8(buffer bufferlen input)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация в заголовке:** [stb_image_write.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-338) · [Адаптер LMX: image.lm2:76896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76896)

Источник: [stb_image_write.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-210) · [Адаптер LMX: image.lm2:76896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76896) · [stb_image_write.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-210) · [Адаптер LMX: image.lm2:76896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76896)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_8ef482fd5e940770"></a>
## `stbrp_init_target`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@stbrp_context` | Контекст упаковки прямоугольников в заданную область. † |
| `width` | `int` | Ширина целевой области упаковки прямоугольников. † |
| `height` | `int` | Высота целевой области упаковки прямоугольников. † |
| `nodes` | `@stbrp_node` | Рабочие узлы упаковщика прямоугольников. † |
| `num_nodes` | `int` | Количество элементов `nodes`. † |

```c
STBRP_DEF void stbrp_init_target ( stbrp_context * context , int width , int height , stbrp_node * nodes , int num_nodes )
```

**Нативный результат:** `void`.

**Форма вызова [`stbrp_init_target`](../image.lm2#L77517):**

```lm2
image\stb\stbrp_init_target(input_context input_width input_height input_nodes input_num_nodes)
```

**Реализация в заголовке — варианты исходников:** [stb_rect_pack.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-262) · [Адаптер LMX: image.lm2:77506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77506) · [stb_truetype.h:4032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4032) · [Адаптер LMX: image.lm2:77506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77506)

Источник: [stb_rect_pack.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-131) · [Адаптер LMX: image.lm2:77506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77506) · [stb_rect_pack.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-131) · [Адаптер LMX: image.lm2:77506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77506)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_7089a08a9068cff7"></a>
## `stbrp_pack_rects`

В основном для внутреннего использования, но это максимальное поддерживаемое значение координат.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@stbrp_context` | Контекст упаковки прямоугольников в заданную область. † |
| `rects` | `@stbrp_rect` | Массив прямоугольников для размещения в целевой области. † |
| `num_rects` | `int` | Количество элементов `rects`. † |

**Тип результата LMX:** `int`.

```c
STBRP_DEF int stbrp_pack_rects ( stbrp_context * context , stbrp_rect * rects , int num_rects )
```

**Нативный результат:** `int`.

**Форма вызова [`stbrp_pack_rects`](../image.lm2#L77532):**

```lm2
image\stb\stbrp_pack_rects(input_context input_rects input_num_rects)
```

**Реализация в заголовке — варианты исходников:** [stb_rect_pack.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-547) · [Адаптер LMX: image.lm2:77522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77522) · [stb_truetype.h:4043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4043) · [Адаптер LMX: image.lm2:77522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77522)

Источник: [stb_rect_pack.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-89) · [Адаптер LMX: image.lm2:77522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77522) · [stb_rect_pack.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-91) · [Адаптер LMX: image.lm2:77522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77522) · [stb_rect_pack.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-91) · [Адаптер LMX: image.lm2:77522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77522)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="scenario-stb-pack-atlas"></a>
**Уложить прямоугольники в атлас текстур**

Уложим два квадрата 4×4 и два прямоугольника 8×2 в атлас 8×8. Для работы упаковщику предоставим восемь узлов временного состояния.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/image.lm2"

StbPackAtlas:
    return: int
    run:
        image\stb\stbrp_context: context
        [8]image\stb\stbrp_node: nodes
        [4]image\stb\stbrp_rect: items
        int: i := 0
        while: i < 4
            items[i]\id := i
            items[i]\w := 4
            items[i]\h := 4
            if: i >= 2
                items[i]\w := 8
                items[i]\h := 2
            i += 1
        image\stbrp_init_target(@context 8 8 @nodes[0] 8)
        if: image\stbrp_pack_rects(@context @items[0] 4) != 1
            return: 1
        i := 0
        while: i < 4
            if: items[i]\was_packed = 0 || items[i]\x + items[i]\w > 8 || items[i]\y + items[i]\h > 8
                return: 1
            int: j := 0
            while: j < i
                int: separate := items[i]\x + items[i]\w <= items[j]\x || items[j]\x + items[j]\w <= items[i]\x || items[i]\y + items[i]\h <= items[j]\y || items[j]\y + items[j]\h <= items[i]\y
                if: separate = 0
                    return: 1
                j += 1
            i += 1
        Standard\puts("stb-pack-atlas: ok")
        return: 0
```

Все четыре элемента получают координаты внутри атласа. Проверка каждой пары подтверждает, что их области не пересекаются.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fstb-pack-atlas.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fstb-pack-atlas.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_cc91fb9034ef88a5"></a>
## `stbrp_setup_allow_out_of_mem`

Инициализировать упаковщик прямоугольников, чтобы: упаковать прямоугольник размером 'width' на 'height' по размерам, используя временное storage, предоставляемое array 'nodes' длиной 'num_nodes'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@stbrp_context` | Контекст упаковки прямоугольников в заданную область. † |
| `allow_out_of_mem` | `int` | Разрешение неуспеха упаковки при недостатке рабочих узлов вместо квантования ширин. † |

```c
STBRP_DEF void stbrp_setup_allow_out_of_mem ( stbrp_context * context , int allow_out_of_mem )
```

**Нативный результат:** `void`.

**Форма вызова [`stbrp_setup_allow_out_of_mem`](../image.lm2#L77489):**

```lm2
image\stb\stbrp_setup_allow_out_of_mem(input_context input_allow_out_of_mem)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вы должны вызывать эту function каждый раз, когда начинаете упаковывать новую цель.

function "shutdown" нет. memory 'nodes' должна оставаться действительной для следующего вызова (или вызовов) stbrp_pack_rects(), но может быть освобождена после завершения вызова (или вызовов).

Примечание. Чтобы гарантировать наилучшие результаты, выполните одно из следующих действий:
1. убедитесь, что 'num_nodes' >= 'width'
 или 2. вызовите stbrp_allow_out_of_mem(), определенный ниже с помощью 'allow_out_of_mem = 1'

Если вы не выполните ни одно из вышеперечисленных действий, ширина будет квантована до кратных малых целых чисел, чтобы гарантировать, что алгоритму не исчерпается временная memory.

Если вы сделаете #2, то будет использоваться неквантованный алгоритм, но у алгоритма может не хватить временной memory, и он не сможет упаковать некоторые прямоугольники.

</details>

**Реализация в заголовке:** [stb_rect_pack.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-242) · [Адаптер LMX: image.lm2:77481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77481)

Источник: [stb_rect_pack.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-132) · [Адаптер LMX: image.lm2:77481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77481) · [stb_rect_pack.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-152) · [Адаптер LMX: image.lm2:77481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77481) · [stb_rect_pack.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-152) · [Адаптер LMX: image.lm2:77481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77481)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_00aefcbf38860088"></a>
## `stbrp_setup_heuristic`

При необходимости вызовите эту function после инициализации, но перед выполнением какой-либо упаковки, чтобы изменить обработку сценария нехватки временной memory, описанного выше. Если вы снова вызовете init, оно будет сброшено до значения по умолчанию (false).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@stbrp_context` | Контекст упаковки прямоугольников в заданную область. † |
| `heuristic` | `int` | Используемый алгоритм выбора при упаковке прямоугольников. † |

```c
STBRP_DEF void stbrp_setup_heuristic ( stbrp_context * context , int heuristic )
```

**Нативный результат:** `void`.

**Форма вызова [`stbrp_setup_heuristic`](../image.lm2#L77501):**

```lm2
image\stb\stbrp_setup_heuristic(input_context input_heuristic)
```

<a id="worked-capi_00aefcbf38860088"></a>
**Пример на LMX · `stbrp_setup_heuristic`**

Вызовем `stbrp_setup_heuristic` только при изменении настроек.

```lm2
if: settingsChanged
    image\stb\stbrp_setup_heuristic(context heuristic)
    settingsChanged := 0
```

При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

**Реализация в заголовке:** [stb_rect_pack.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-230) · [Адаптер LMX: image.lm2:77493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77493)

Источник: [stb_rect_pack.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-153) · [Адаптер LMX: image.lm2:77493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77493) · [stb_rect_pack.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-158) · [Адаптер LMX: image.lm2:77493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77493) · [stb_rect_pack.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-158) · [Адаптер LMX: image.lm2:77493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77493)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_c2548970fa8dcf88"></a>
## `stbsp_set_separators`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `comma` | `char` | Символ разделителя групп цифр. † |
| `period` | `char` | Символ десятичного разделителя. † |

```c
extern void stbsp_set_separators ( char comma , char period )
```

**Нативный результат:** `void`.

**Форма вызова [`stbsp_set_separators`](../text.lm2#L9516):**

```lm2
text\stb\stbsp_set_separators(input_comma input_period)
```

**Реализация в заголовке:** [stb_sprintf.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-274) · [Адаптер LMX: text.lm2:9511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9511)

Источник: [stb_sprintf.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-214) · [Адаптер LMX: text.lm2:9511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9511) · [stb_sprintf.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-274) · [Адаптер LMX: text.lm2:9511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9511)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_756a3c9aeecce38b"></a>
## `stbsp_snprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | Целевой или промежуточный буфер форматированного текста. † |
| `count` | `int` | Максимальный размер выходного буфера ограниченного форматирования. † |
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
extern int stbsp_snprintf ( char * buf , int count , char const * fmt , ... ) __attribute__ ( ( format ( printf , 3 , 4 ) ) )
```

**Нативный результат:** `int`.

**Форма вызова `stbsp_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [stb_sprintf.h:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1460) · [Описание LMX: base_stb.lmx:1500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=ru#line-1500)

Источник: [stb_sprintf.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-211) · [Описание LMX: base_stb.lmx:1500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=ru#line-1500) · [stb_sprintf.h:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1460) · [Описание LMX: base_stb.lmx:1500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=ru#line-1500)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_92920780d2264111"></a>
## `stbsp_sprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | Целевой или промежуточный буфер форматированного текста. † |
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
extern int stbsp_sprintf ( char * buf , char const * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

**Нативный результат:** `int`.

**Форма вызова `stbsp_sprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [stb_sprintf.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1376) · [Описание LMX: base_stb.lmx:1501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=ru#line-1501)

Источник: [stb_sprintf.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-210) · [Описание LMX: base_stb.lmx:1501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=ru#line-1501) · [stb_sprintf.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1376) · [Описание LMX: base_stb.lmx:1501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=ru#line-1501)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4f546e3a07ae66df"></a>
## `stbsp_vsnprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | Целевой или промежуточный буфер форматированного текста. † |
| `count` | `int` | Максимальный размер выходного буфера ограниченного форматирования. † |
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
extern int stbsp_vsnprintf ( char * buf , int count , char const * fmt , va_list va )
```

**Нативный результат:** `int`.

**Форма вызова [`stbsp_vsnprintf`](../text.lm2#L9564):**

```lm2
text\stb\stbsp_vsnprintf(input_buf input_count input_fmt input_va)
```

**Реализация в заголовке:** [stb_sprintf.h:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1430) · [Адаптер LMX: text.lm2:9553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9553)

Источник: [stb_sprintf.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-209) · [Адаптер LMX: text.lm2:9553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9553) · [stb_sprintf.h:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1430) · [Адаптер LMX: text.lm2:9553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9553)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_559c22560b0d2966"></a>
## `stbsp_vsprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | Целевой или промежуточный буфер форматированного текста. † |
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
extern int stbsp_vsprintf ( char * buf , char const * fmt , va_list va )
```

**Нативный результат:** `int`.

**Форма вызова [`stbsp_vsprintf`](../text.lm2#L9548):**

```lm2
text\stb\stbsp_vsprintf(input_buf input_fmt input_va)
```

**Реализация в заголовке:** [stb_sprintf.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1472) · [Адаптер LMX: text.lm2:9539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9539)

Источник: [stb_sprintf.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-208) · [Адаптер LMX: text.lm2:9539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9539) · [stb_sprintf.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1472) · [Адаптер LMX: text.lm2:9539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9539)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_c77a61bc6bff860e"></a>
## `stbsp_vsprintfcb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `callback` | `@STBSP_SPRINTFCB` | Функция обратного вызова, принимающая готовые фрагменты форматированного текста. † |
| `user` | `@` | Пользовательский контекст функции форматированного вывода. † |
| `buf` | `@char` | Целевой или промежуточный буфер форматированного текста. † |
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
extern int stbsp_vsprintfcb ( STBSP_SPRINTFCB * callback , void * user , char * buf , char const * fmt , va_list va )
```

**Нативный результат:** `int`.

**Форма вызова [`stbsp_vsprintfcb`](../text.lm2#L9534):**

```lm2
text\stb\stbsp_vsprintfcb(input_callback input_user input_buf input_fmt input_va)
```

**Реализация в заголовке:** [stb_sprintf.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-349) · [Адаптер LMX: text.lm2:9521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9521)

Источник: [stb_sprintf.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-213) · [Адаптер LMX: text.lm2:9521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9521) · [stb_sprintf.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-349) · [Адаптер LMX: text.lm2:9521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9521)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_715d3351c35f2904"></a>
## `stbte_action`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `act` | `enum_stbte_action` | Идентификатор выполняемого действия редактора. † |

```c
extern void stbte_action ( stbte_tilemap * tm , enum stbte_action act )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_action`](../image.lm2#L77561):**

```lm2
image\stb\stbte_action(input_tm input_act)
```

**Реализация в заголовке:** [stb_tilemap_editor.h:4083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4083) · [Адаптер LMX: image.lm2:77555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77555)

Источник: [stb_tilemap_editor.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-438) · [Адаптер LMX: image.lm2:77555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77555) · [stb_tilemap_editor.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-438) · [Адаптер LMX: image.lm2:77555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77555)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_dabac9fe3dccbdce"></a>
## `stbte_clear_map`

устанавливает размеры уровня, переопределяет предыдущие значения stbte_create_map() или все, что изменил пользователь

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |

```c
extern void stbte_clear_map ( stbte_tilemap * tm )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_clear_map`](../image.lm2#L78212):**

```lm2
image\stb\stbte_clear_map(input_tm)
```

**Реализация в заголовке:** [stb_tilemap_editor.h:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1213) · [Адаптер LMX: image.lm2:78207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78207)

Источник: [stb_tilemap_editor.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-467) · [Адаптер LMX: image.lm2:78207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78207) · [stb_tilemap_editor.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-470) · [Адаптер LMX: image.lm2:78207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78207)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_511292a4e83e5d18"></a>
## `stbte_create_map`

/////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `map_x` | `int` | Начальная ширина карты в ячейках плиток. † |
| `map_y` | `int` | Начальная высота карты в ячейках плиток. † |
| `map_layers` | `int` | Количество слоёв карты плиток. † |
| `spacing_x` | `int` | Расстояние между плитками по оси x. † |
| `spacing_y` | `int` | Расстояние между плитками по оси y. † |
| `max_tiles` | `int` | Максимальное количество определений плиток редактора. † |

**Тип результата LMX:** `@stbte_tilemap`.

```c
extern stbte_tilemap * stbte_create_map ( int map_x , int map_y , int map_layers , int spacing_x , int spacing_y , int max_tiles )
```

**Нативный результат:** `stbte_tilemap *`.

**Форма вызова [`stbte_create_map`](../image.lm2#L76016):**

```lm2
image\stb\stbte_create_map(input_map_x input_map_y input_map_layers input_spacing_x input_spacing_y input_max_tiles)
```

<details>
<summary>Подробности из документации библиотеки</summary>

создание

</details>

**Реализация в заголовке:** [stb_tilemap_editor.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1007) · [Адаптер LMX: image.lm2:76005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76005)

Источник: [stb_tilemap_editor.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-362) · [Адаптер LMX: image.lm2:76005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76005) · [stb_tilemap_editor.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-367) · [Адаптер LMX: image.lm2:76005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76005) · [stb_tilemap_editor.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-367) · [Адаптер LMX: image.lm2:76005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76005)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4fb3a4259d2c5406"></a>
## `stbte_define_tile`

создать редактируемую тайловую карту map_x : размеры карты по горизонтали (пользователь может изменить это в редакторе), <= STBTE_MAX_TILEMAP_X map_y : размеры карты по вертикали (пользователь может изменить это в редакторе) <= STBTE_MAX_TILEMAP_Y map_layers : количество слоев для использования (фиксированное), <= STBTE_MAX_LAYERS spacing_x : начальное горизонтальное расстояние между левыми краями фрагментов карты в stb_tilemap_editor пикселей spacing_y : начальное вертикальное расстояние между верхними краями фрагментов карты в пикселях stb_tilemap_editor max_tiles : максимальное количество фрагментов, которые можно определить

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `id` | `ushort` | Идентификатор плитки, регистрируемой или выбираемой операцией. † |
| `layermask` | `uint` | Битовая маска слоёв карты, на которых разрешена плитка. † |
| `category` | `const: @char` | Категория палитры, назначаемая плитке. † |

```c
extern void stbte_define_tile ( stbte_tilemap * tm , unsigned short id , unsigned int layermask , const char * category )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_define_tile`](../image.lm2#L77794):**

```lm2
image\stb\stbte_define_tile(input_tm input_id input_layermask input_category)
```

<details>
<summary>Подробности из документации библиотеки</summary>

создать редактируемую тайловую карту map_x : размеры карты по горизонтали (пользователь может изменить это в редакторе), <= STBTE_MAX_TILEMAP_X map_y : размеры карты по вертикали (пользователь может изменить это в редакторе) <= STBTE_MAX_TILEMAP_Y map_layers : количество слоев для использования (фиксированное), <= STBTE_MAX_LAYERS spacing_x : начальное горизонтальное расстояние между левыми краями фрагментов карты в stb_tilemap_editor пикселей spacing_y : начальное вертикальное расстояние между верхними краями фрагментов карты в пикселях stb_tilemap_editor max_tiles : максимальное количество фрагментов, которые можно определить

Если недостаточно memory, возвращается NULL.

</details>

**Реализация в заголовке:** [stb_tilemap_editor.h:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1102) · [Адаптер LMX: image.lm2:77780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77780)

Источник: [stb_tilemap_editor.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-368) · [Адаптер LMX: image.lm2:77780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77780) · [stb_tilemap_editor.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-378) · [Адаптер LMX: image.lm2:77780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77780) · [stb_tilemap_editor.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-378) · [Адаптер LMX: image.lm2:77780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77780)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_806236b1268dae8d"></a>
## `stbte_draw`

вызовите это один раз, чтобы установить размер; если вы измените размер, вызовите его снова

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |

```c
extern void stbte_draw ( stbte_tilemap * tm )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_draw`](../image.lm2#L78218):**

```lm2
image\stb\stbte_draw(input_tm)
```

<details>
<summary>Подробности из документации библиотеки</summary>

//////

каждый frame

</details>

**Реализация в заголовке:** [stb_tilemap_editor.h:4053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4053) · [Адаптер LMX: image.lm2:78207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78207)

Источник: [stb_tilemap_editor.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-388) · [Адаптер LMX: image.lm2:78207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78207) · [stb_tilemap_editor.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-396) · [Адаптер LMX: image.lm2:78207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78207)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_a7605ed409c7cf0d"></a>
## `stbte_get_dimensions`

/////////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `max_x` | `@int` | Место возврата размера карты плиток по оси x. † |
| `max_y` | `@int` | Место возврата размера карты плиток по оси y. † |

```c
extern void stbte_get_dimensions ( stbte_tilemap * tm , int * max_x , int * max_y )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_get_dimensions`](../image.lm2#L77763):**

```lm2
image\stb\stbte_get_dimensions(input_tm input_max_x input_max_y)
```

<details>
<summary>Подробности из документации библиотеки</summary>

сохранить/загрузить

format файла редактора не существует. Вам придется сохранять и загружать данные самостоятельно с помощью следующих function. Вы также можете использовать эти function для получения данных для непосредственной генерации уровней в игровом format. (Но сначала обязательно сохраните! Вы также можете периодически выполнять автоматическое сохранение во временный файл и т. д. и т. п.)

</details>

**Реализация в заголовке:** [stb_tilemap_editor.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1135) · [Адаптер LMX: image.lm2:77755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77755)

Источник: [stb_tilemap_editor.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-440) · [Адаптер LMX: image.lm2:77755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77755) · [stb_tilemap_editor.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-451) · [Адаптер LMX: image.lm2:77755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77755) · [stb_tilemap_editor.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-451) · [Адаптер LMX: image.lm2:77755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77755)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_af3317934b98a7f6"></a>
## `stbte_get_link`

получить array свойств, связанный с плиткой по координатам x,y. это array чисел с плавающей запятой длиной STBTE_MAX_PROPERTIES; вам нужно интерпретировать слоты в соответствии с выбранной вами семантикой

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `x` | `int` | Координата ячейки карты плиток по оси x. † |
| `y` | `int` | Координата ячейки карты плиток по оси y. † |
| `destx` | `@int` | Место возврата координаты x связанной ячейки. † |
| `desty` | `@int` | Место возврата координаты y связанной ячейки. † |

```c
extern void stbte_get_link ( stbte_tilemap * tm , int x , int y , int * destx , int * desty )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_get_link`](../image.lm2#L77750):**

```lm2
image\stb\stbte_get_link(input_tm input_x input_y input_destx input_desty)
```

**Реализация в заголовке:** [stb_tilemap_editor.h:1157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1157) · [Адаптер LMX: image.lm2:77738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77738)

Источник: [stb_tilemap_editor.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-459) · [Адаптер LMX: image.lm2:77738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77738) · [stb_tilemap_editor.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-463) · [Адаптер LMX: image.lm2:77738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77738) · [stb_tilemap_editor.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-463) · [Адаптер LMX: image.lm2:77738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77738)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4a0d48d8520c0ff9"></a>
## `stbte_get_properties`

возвращает array коротких фрагментов длиной 'map_layers'. каждое короткое замыкание представляет собой одно из значений tile_id из define_tile или STBTE_EMPTY.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `x` | `int` | Координата ячейки карты плиток по оси x. † |
| `y` | `int` | Координата ячейки карты плиток по оси y. † |

**Тип результата LMX:** `@float`.

```c
extern float * stbte_get_properties ( stbte_tilemap * tm , int x , int y )
```

**Нативный результат:** `float *`.

**Форма вызова [`stbte_get_properties`](../image.lm2#L77615):**

```lm2
image\stb\stbte_get_properties(input_tm input_x input_y)
```

**Реализация в заголовке:** [stb_tilemap_editor.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1149) · [Адаптер LMX: image.lm2:77605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77605)

Источник: [stb_tilemap_editor.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-455) · [Адаптер LMX: image.lm2:77605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77605) · [stb_tilemap_editor.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-458) · [Адаптер LMX: image.lm2:77605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77605) · [stb_tilemap_editor.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-458) · [Адаптер LMX: image.lm2:77605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77605)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_2c4cadb7c10b5f9c"></a>
## `stbte_get_tile`

получить размеры уровня, так как пользователь может их менять

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `x` | `int` | Координата ячейки карты плиток по оси x. † |
| `y` | `int` | Координата ячейки карты плиток по оси y. † |

**Тип результата LMX:** `@short`.

```c
extern short * stbte_get_tile ( stbte_tilemap * tm , int x , int y )
```

**Нативный результат:** `short *`.

**Форма вызова [`stbte_get_tile`](../image.lm2#L77628):**

```lm2
image\stb\stbte_get_tile(input_tm input_x input_y)
```

**Реализация в заголовке:** [stb_tilemap_editor.h:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1141) · [Адаптер LMX: image.lm2:77619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77619)

Источник: [stb_tilemap_editor.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-452) · [Адаптер LMX: image.lm2:77619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77619) · [stb_tilemap_editor.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-454) · [Адаптер LMX: image.lm2:77619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77619) · [stb_tilemap_editor.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-454) · [Адаптер LMX: image.lm2:77619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77619)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_5fc3b37f804d5b6f"></a>
## `stbte_mouse_button`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `x` | `int` | Координата мыши по оси x в координатах редактора. † |
| `y` | `int` | Координата мыши по оси y в координатах редактора. † |
| `right` | `int` | Признак события правой кнопки мыши. † |
| `down` | `int` | Признак нажатия кнопки мыши. † |
| `shifted` | `int` | Признак активного модификатора Shift при вводе в редактор. † |
| `scrollkey` | `int` | Признак активного модификатора прокрутки редактора. † |

```c
extern void stbte_mouse_button ( stbte_tilemap * tm , int x , int y , int right , int down , int shifted , int scrollkey )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_mouse_button`](../image.lm2#L77716):**

```lm2
image\stb\stbte_mouse_button(input_tm input_x input_y input_right input_down input_shifted input_scrollkey)
```

**Реализация в заголовке:** [stb_tilemap_editor.h:4067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4067) · [Адаптер LMX: image.lm2:77705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77705)

Источник: [stb_tilemap_editor.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-411) · [Адаптер LMX: image.lm2:77705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77705) · [stb_tilemap_editor.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-411) · [Адаптер LMX: image.lm2:77705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77705)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4d8c6aeb7b46cccf"></a>
## `stbte_mouse_move`

в противном случае подключите их явно:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `x` | `int` | Координата мыши по оси x в координатах редактора. † |
| `y` | `int` | Координата мыши по оси y в координатах редактора. † |
| `shifted` | `int` | Признак активного модификатора Shift при вводе в редактор. † |
| `scrollkey` | `int` | Признак активного модификатора прокрутки редактора. † |

```c
extern void stbte_mouse_move ( stbte_tilemap * tm , int x , int y , int shifted , int scrollkey )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_mouse_move`](../image.lm2#L77700):**

```lm2
image\stb\stbte_mouse_move(input_tm input_x input_y input_shifted input_scrollkey)
```

**Реализация в заголовке:** [stb_tilemap_editor.h:4059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4059) · [Адаптер LMX: image.lm2:77690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77690)

Источник: [stb_tilemap_editor.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-409) · [Адаптер LMX: image.lm2:77690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77690) · [stb_tilemap_editor.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-410) · [Адаптер LMX: image.lm2:77690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77690) · [stb_tilemap_editor.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-410) · [Адаптер LMX: image.lm2:77690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77690)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_f6f9ee0790aaa186"></a>
## `stbte_mouse_sdl`

/////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `sdl_event` | `const: @` | Событие ввода SDL, преобразуемое во ввод редактора. † |
| `xscale` | `float` | Масштаб координат x мыши SDL. † |
| `yscale` | `float` | Масштаб координат y мыши SDL. † |
| `xoffset` | `int` | Смещение преобразованных координат x мыши. † |
| `yoffset` | `int` | Смещение преобразованных координат y мыши. † |

```c
extern void stbte_mouse_sdl ( stbte_tilemap * tm , const void * sdl_event , float xscale , float yscale , int xoffset , int yoffset )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_mouse_sdl`](../image.lm2#L77550):**

```lm2
image\stb\stbte_mouse_sdl(input_tm input_sdl_event input_xscale input_yscale input_xoffset input_yoffset)
```

<details>
<summary>Подробности из документации библиотеки</summary>

пользовательский ввод

если вы используете SDL, вызовите следующую function для SDL_MOUSEMOTION, SDL_MOUSEBUTTONDOWN, SDL_MOUSEBUTTONUP, SDL_MOUSEWHEEL;
. Преобразование позволяет масштабировать координаты мыши SDL до координат stb_tilemap_editor.

</details>

**Реализация в заголовке:** [stb_tilemap_editor.h:4114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4114) · [Адаптер LMX: image.lm2:77537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77537)

Источник: [stb_tilemap_editor.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-400) · [Адаптер LMX: image.lm2:77537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77537) · [stb_tilemap_editor.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-407) · [Адаптер LMX: image.lm2:77537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77537) · [stb_tilemap_editor.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-407) · [Адаптер LMX: image.lm2:77537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77537)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_6d06964fb6fff5d4"></a>
## `stbte_mouse_wheel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `x` | `int` | Координата мыши по оси x в координатах редактора. † |
| `y` | `int` | Координата мыши по оси y в координатах редактора. † |
| `vscroll` | `int` | Величина вертикальной прокрутки колёсиком мыши. † |

```c
extern void stbte_mouse_wheel ( stbte_tilemap * tm , int x , int y , int vscroll )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_mouse_wheel`](../image.lm2#L77641):**

```lm2
image\stb\stbte_mouse_wheel(input_tm input_x input_y input_vscroll)
```

**Реализация в заголовке:** [stb_tilemap_editor.h:4078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4078) · [Адаптер LMX: image.lm2:77633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77633)

Источник: [stb_tilemap_editor.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-412) · [Адаптер LMX: image.lm2:77633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77633) · [stb_tilemap_editor.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-412) · [Адаптер LMX: image.lm2:77633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77633)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_9588c99fd0c14ae8"></a>
## `stbte_set_background_tile`

установить ссылку, идущую от x,y к destx,desty. чтобы принудительно отключить ссылку, используйте destx=desty=-1

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `id` | `short` | Идентификатор плитки, регистрируемой или выбираемой операцией. † |

```c
extern void stbte_set_background_tile ( stbte_tilemap * tm , short id )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_background_tile`](../image.lm2#L77775):**

```lm2
image\stb\stbte_set_background_tile(input_tm input_id)
```

<details>
<summary>Подробности из документации библиотеки</summary>

/////

необязательно

</details>

**Реализация в заголовке:** [stb_tilemap_editor.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1067) · [Адаптер LMX: image.lm2:77768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77768)

Источник: [stb_tilemap_editor.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-481) · [Адаптер LMX: image.lm2:77768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77768) · [stb_tilemap_editor.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-489) · [Адаптер LMX: image.lm2:77768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77768) · [stb_tilemap_editor.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-489) · [Адаптер LMX: image.lm2:77768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77768)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_ec07c5eec417aa7c"></a>
## `stbte_set_dimensions`

возвращает array шорт map_layers. каждое короткое замыкание представляет собой одно из значений tile_id из define_tile или STBTE_EMPTY.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `max_x` | `int` | Новый размер карты плиток по оси x. † |
| `max_y` | `int` | Новый размер карты плиток по оси y. † |

```c
extern void stbte_set_dimensions ( stbte_tilemap * tm , int max_x , int max_y )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_dimensions`](../image.lm2#L77601):**

```lm2
image\stb\stbte_set_dimensions(input_tm input_max_x input_max_y)
```

**Реализация в заголовке:** [stb_tilemap_editor.h:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1203) · [Адаптер LMX: image.lm2:77592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77592)

Источник: [stb_tilemap_editor.h:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1200) · [Адаптер LMX: image.lm2:77592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77592) · [stb_tilemap_editor.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-466) · [Адаптер LMX: image.lm2:77592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77592) · [stb_tilemap_editor.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-466) · [Адаптер LMX: image.lm2:77592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77592)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4df59943f9f126f7"></a>
## `stbte_set_display`

вызовите это несколько раз для каждого тайла, чтобы установить определения тайла в редактируемую карту тайлов tm : карта тайлов, созданная stbte_create_map id : уникальный идентификатор для каждого тайла, 0 <= id < 32768 Layermask : bitmask, на каких слоях разрешена плитка: 1 = слой 0, 255 = Слои 0..7 (Обратите внимание, что на экране редактор нумерует слои от 1, а не от 0) слой 0 — самый дальний назад, слой 1 — прямо перед слоем 0 и т. д. Категория: к какой категории относится эта плитка сгруппированы в

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x0` | `int` | Значение минимальной координаты x прямоугольника экрана редактора. † |
| `y0` | `int` | Значение минимальной координаты y прямоугольника экрана редактора. † |
| `x1` | `int` | Значение максимальной координаты x прямоугольника экрана редактора. † |
| `y1` | `int` | Значение максимальной координаты y прямоугольника экрана редактора. † |

```c
extern void stbte_set_display ( int x0 , int y0 , int x1 , int y1 )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_display`](../image.lm2#L76080):**

```lm2
image\stb\stbte_set_display(input_x0 input_y0 input_x1 input_y1)
```

**Реализация в заголовке:** [stb_tilemap_editor.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1094) · [Адаптер LMX: image.lm2:76069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76069)

Источник: [stb_tilemap_editor.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-379) · [Адаптер LMX: image.lm2:76069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76069) · [stb_tilemap_editor.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-387) · [Адаптер LMX: image.lm2:76069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76069) · [stb_tilemap_editor.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-387) · [Адаптер LMX: image.lm2:76069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76069)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_d7c89bc5cab91b33"></a>
## `stbte_set_layername`

вызовите это, чтобы установить интервал между фрагментами карты и интервал между фрагментами палитры. если вы измените масштаб отображения, вызовите его еще раз (например, вы можете реализовать масштабирование карты самостоятельно)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `layer` | `int` | Слой карты плиток, выбранный операцией. † |
| `layername` | `const: @char` | Отображаемое имя слоя карты плиток. † |

```c
extern void stbte_set_layername ( stbte_tilemap * tm , int layer , const char * layername )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_layername`](../image.lm2#L77587):**

```lm2
image\stb\stbte_set_layername(input_tm input_layer input_layername)
```

**Реализация в заголовке:** [stb_tilemap_editor.h:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1123) · [Адаптер LMX: image.lm2:77577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77577)

Источник: [stb_tilemap_editor.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-498) · [Адаптер LMX: image.lm2:77577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77577) · [stb_tilemap_editor.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-501) · [Адаптер LMX: image.lm2:77577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77577) · [stb_tilemap_editor.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-501) · [Адаптер LMX: image.lm2:77577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77577)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1191b307ec9adde5"></a>
## `stbte_set_link`

установите значение n-го слота плитки в координатах x,y

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `x` | `int` | Координата ячейки карты плиток по оси x. † |
| `y` | `int` | Координата ячейки карты плиток по оси y. † |
| `destx` | `int` | Координата целевой связанной ячейки по оси x. † |
| `desty` | `int` | Координата целевой связанной ячейки по оси y. † |

```c
extern void stbte_set_link ( stbte_tilemap * tm , int x , int y , int destx , int desty )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_link`](../image.lm2#L77686):**

```lm2
image\stb\stbte_set_link(input_tm input_x input_y input_destx input_desty)
```

**Реализация в заголовке:** [stb_tilemap_editor.h:1190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1190) · [Адаптер LMX: image.lm2:77676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77676)

Источник: [stb_tilemap_editor.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-478) · [Адаптер LMX: image.lm2:77676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77676) · [stb_tilemap_editor.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-480) · [Адаптер LMX: image.lm2:77676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77676) · [stb_tilemap_editor.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-480) · [Адаптер LMX: image.lm2:77676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77676)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_e09398c2769cea36"></a>
## `stbte_set_property`

плитка — это ваш tile_id из define_tile или STBTE_EMPTY

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `x` | `int` | Координата ячейки карты плиток по оси x. † |
| `y` | `int` | Координата ячейки карты плиток по оси y. † |
| `n` | `int` | Индекс изменяемого свойства плитки. † |
| `val` | `float` | Новое значение выбранного свойства плитки. † |

```c
extern void stbte_set_property ( stbte_tilemap * tm , int x , int y , int n , float val )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_property`](../image.lm2#L77657):**

```lm2
image\stb\stbte_set_property(input_tm input_x input_y input_n input_val)
```

**Реализация в заголовке:** [stb_tilemap_editor.h:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1174) · [Адаптер LMX: image.lm2:77646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77646)

Источник: [stb_tilemap_editor.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-475) · [Адаптер LMX: image.lm2:77646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77646) · [stb_tilemap_editor.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-477) · [Адаптер LMX: image.lm2:77646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77646) · [stb_tilemap_editor.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-477) · [Адаптер LMX: image.lm2:77646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77646)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_eeac7db476c9d225"></a>
## `stbte_set_sidewidths`

выбирает плитку для заполнения нижнего слоя и используется для очистки нижних плиток; должен быть таким же ID, что и

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `left` | `int` | Ширина левой боковой панели редактора. † |
| `right` | `int` | Признак события правой кнопки мыши. † |

```c
extern void stbte_set_sidewidths ( int left , int right )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_sidewidths`](../image.lm2#L76001):**

```lm2
image\stb\stbte_set_sidewidths(input_left input_right)
```

<a id="worked-capi_eeac7db476c9d225"></a>
**Пример на LMX · `stbte_set_sidewidths`**

Вызовем `stbte_set_sidewidths` только при изменении настроек.

```lm2
if: settingsChanged
    image\stb\stbte_set_sidewidths(left right)
    settingsChanged := 0
```

При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

**Реализация в заголовке:** [stb_tilemap_editor.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1088) · [Адаптер LMX: image.lm2:75995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75995)

Источник: [stb_tilemap_editor.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-490) · [Адаптер LMX: image.lm2:75995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75995) · [stb_tilemap_editor.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-493) · [Адаптер LMX: image.lm2:75995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75995) · [stb_tilemap_editor.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-493) · [Адаптер LMX: image.lm2:75995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75995)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_05f69fb1070ac321"></a>
## `stbte_set_spacing`

вызовите это один раз, чтобы установить ширину левой и правой стороны. не вызывайте его снова, поскольку пользователь может его изменить

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `spacing_x` | `int` | Расстояние между плитками по оси x. † |
| `spacing_y` | `int` | Расстояние между плитками по оси y. † |
| `palette_spacing_x` | `int` | Расстояние между плитками палитры по оси x. † |
| `palette_spacing_y` | `int` | Расстояние между плитками палитры по оси y. † |

```c
extern void stbte_set_spacing ( stbte_tilemap * tm , int spacing_x , int spacing_y , int palette_spacing_x , int palette_spacing_y )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_spacing`](../image.lm2#L77672):**

```lm2
image\stb\stbte_set_spacing(input_tm input_spacing_x input_spacing_y input_palette_spacing_x input_palette_spacing_y)
```

**Реализация в заголовке:** [stb_tilemap_editor.h:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1080) · [Адаптер LMX: image.lm2:77662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77662)

Источник: [stb_tilemap_editor.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-494) · [Адаптер LMX: image.lm2:77662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77662) · [stb_tilemap_editor.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-497) · [Адаптер LMX: image.lm2:77662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77662) · [stb_tilemap_editor.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-497) · [Адаптер LMX: image.lm2:77662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77662)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_8b7857ec52df51c1"></a>
## `stbte_set_tile`

очищает карту, включая регион за пределами определенного региона, поэтому, если пользователь развернет карту, он не увидит там мусора

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `x` | `int` | Координата ячейки карты плиток по оси x. † |
| `y` | `int` | Координата ячейки карты плиток по оси y. † |
| `layer` | `int` | Слой карты плиток, выбранный операцией. † |
| `tile` | `short` | Идентификатор плитки, записываемый в выбранную ячейку карты. † |

```c
extern void stbte_set_tile ( stbte_tilemap * tm , int x , int y , int layer , signed short tile )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_tile`](../image.lm2#L77733):**

```lm2
image\stb\stbte_set_tile(input_tm input_x input_y input_layer input_tile)
```

**Реализация в заголовке:** [stb_tilemap_editor.h:1230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1230) · [Адаптер LMX: image.lm2:77721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77721)

Источник: [stb_tilemap_editor.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-471) · [Адаптер LMX: image.lm2:77721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77721) · [stb_tilemap_editor.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-474) · [Адаптер LMX: image.lm2:77721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77721) · [stb_tilemap_editor.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-474) · [Адаптер LMX: image.lm2:77721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77721)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_a6f92922be9c6daf"></a>
## `stbte_tick`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `time_in_seconds_since_last_frame` | `float` | Время после предыдущего кадра редактора в секундах. † |

```c
extern void stbte_tick ( stbte_tilemap * tm , float time_in_seconds_since_last_frame )
```

**Нативный результат:** `void`.

**Форма вызова [`stbte_tick`](../image.lm2#L77572):**

```lm2
image\stb\stbte_tick(input_tm input_time_in_seconds_since_last_frame)
```

**Реализация в заголовке:** [stb_tilemap_editor.h:4106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4106) · [Адаптер LMX: image.lm2:77566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77566)

Источник: [stb_tilemap_editor.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-398) · [Адаптер LMX: image.lm2:77566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77566) · [stb_tilemap_editor.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-398) · [Адаптер LMX: image.lm2:77566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77566)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_31c1b15144c8f4fd"></a>
## `stbtt_BakeFontBitmap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uchar` | Байты шрифта TrueType/OpenType или коллекции шрифтов. † |
| `offset` | `int` | Расположение font (для обычного .ttf используйте offset=0) |
| `pixel_height` | `float` | Высота font в pixels |
| `pixels` | `@uchar` | Целевой растр оттенков серого для атласа шрифта. † |
| `pw` | `int` | Ширина растра атласа глифов. † |
| `ph` | `int` | Bitmap для заполнения |
| `first_char` | `int` | Кодовая точка Unicode первого символа диапазона. † |
| `num_chars` | `int` | Characters для bake |
| `chardata` | `@stbtt_bakedchar` | Записи метрик глифов и их размещения в атласе для подготовленных символов. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_BakeFontBitmap ( const unsigned char * data , int offset , float pixel_height , unsigned char * pixels , int pw , int ph , int first_char , int num_chars , stbtt_bakedchar * chardata )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_BakeFontBitmap`](../text.lm2#L1812):**

```lm2
text\font\stb\stbtt_BakeFontBitmap(input_data input_offset input_pixel_height input_pixels input_pw input_ph input_first_char input_num_chars input_chardata)
```

**Реализация в заголовке:** [stb_truetype.h:5179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5179) · [Адаптер LMX: text.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1794)

Источник: [stb_truetype.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-537) · [Адаптер LMX: text.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1794) · [stb_truetype.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-537) · [Адаптер LMX: text.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1794) · [stb_truetype.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-540) · [Адаптер LMX: text.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1794) · [stb_truetype.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-539) · [Адаптер LMX: text.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1794) · [stb_truetype.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-538) · [Адаптер LMX: text.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1794)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:537 (stb: stbtt_BakeFontBitmap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-537) · [Адаптер LMX: text.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1794)


<a id="method-capi_ba1ec8be22fdecc7"></a>
## `stbtt_CompareUTF8toUTF16_bigendian`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `const: @char` | Строка UTF-8, используемая первым операндом сравнения. † |
| `len1` | `int` | Длина строки UTF-8 в байтах. † |
| `s2` | `const: @char` | Строка UTF-16 с порядком байтов от старшего к младшему, используемая вторым операндом сравнения. † |
| `len2` | `int` | Длина данных UTF-16 в байтах. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_CompareUTF8toUTF16_bigendian ( const char * s1 , int len1 , const char * s2 , int len2 )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_CompareUTF8toUTF16_bigendian`](../text.lm2#L1738):**

```lm2
text\font\stb\stbtt_CompareUTF8toUTF16_bigendian(input_s1 input_len1 input_s2 input_len2)
```

**Реализация в заголовке:** [stb_truetype.h:5206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5206) · [Адаптер LMX: text.lm2:1727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1727)

Источник: [stb_truetype.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1049) · [Адаптер LMX: text.lm2:1727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1727) · [stb_truetype.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1049) · [Адаптер LMX: text.lm2:1727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1727)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:1049 (stb: stbtt_CompareUTF8toUTF16_bigendian)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1049) · [Адаптер LMX: text.lm2:1727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1727)


<a id="method-capi_7ce163514c6fa80a"></a>
## `stbtt_FindGlyphIndex`

Учитывая offset в файле, определяющем шрифт, эта function создает необходимую кэшированную информацию для остальной части системы. Вы должны выделить stbtt_fontinfo самостоятельно, а stbtt_InitFont заполнит его. Вам не нужно делать ничего особенного, чтобы освободить его, поскольку содержимое представляет собой чистые данные без каких-либо дополнительных structure данных. Возвращает 0 в случае сбоя.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `unicode_codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_FindGlyphIndex ( const stbtt_fontinfo * info , int unicode_codepoint )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_FindGlyphIndex`](../text.lm2#L2040):**

```lm2
text\font\stb\stbtt_FindGlyphIndex(input_info input_unicode_codepoint)
```

<details>
<summary>Подробности из документации библиотеки</summary>

///////////////////////////////////////////////////////////////////////////

CHARACTER TO GLYPH-INDEX CONVERSION

</details>

**Реализация в заголовке:** [stb_truetype.h:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1525) · [Адаптер LMX: text.lm2:2029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2029)

Источник: [stb_truetype.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-738) · [Адаптер LMX: text.lm2:2029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2029) · [stb_truetype.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-749) · [Адаптер LMX: text.lm2:2029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2029)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:749 (stb: stbtt_FindGlyphIndex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-749) · [Адаптер LMX: text.lm2:2029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2029)


<a id="method-capi_1d388d4ec20cd9ff"></a>
## `stbtt_FindMatchingFont`

Эти function вычисляют дискретизированное field SDF для одного символа, подходящее для хранения в одноканальной texture, выборки с билинейной фильтрацией и тестирования на соответствие значению, превышающему некоторый порог, для создания масштабируемых шрифтов. info -- масштаб шрифта -- управляет размером результирующего растрового изображения SDF так же, как при создании обычного растрового глифа/кодовой точки -- символ для создания SDF для заполнения -- дополнительные "pixels" вокруг символа, которые заполняются расстоянием до символа (не 0), что позволяет использовать такие эффекты, как битовые контуры onedge_value -- значение 0-255  для проверки SDF для восстановления символа (т.е. изоконтура символа) pixel_dist_scale -- на какое значение должен увеличиться SDF при перемещении на один SDF "pixel"  от края (на 0..255 scale), если положительный, > onedge_value находится внутри; если отрицательное значение, < onedge_value находится внутри width,height -- выходная высота и ширина растрового изображения SDF (включая заполнение) xoff,yoff -- выходное начало символа, return value -- двумерный array byte 0..255, width*высота в размере

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fontdata` | `const: @uchar` | Байты шрифта TrueType/OpenType или коллекции шрифтов. † |
| `name` | `const: @char` | Имя шрифта для поиска в данных шрифтов. † |
| `flags` | `int` | Флаги начертания, ограничивающие поиск по имени шрифта. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_FindMatchingFont ( const unsigned char * fontdata , const char * name , int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_FindMatchingFont`](../text.lm2#L1756):**

```lm2
text\font\stb\stbtt_FindMatchingFont(input_fontdata input_name input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эти function вычисляют дискретизированное field SDF для одного символа, подходящее для хранения в одноканальной texture, выборки с билинейной фильтрацией и тестирования на соответствие значению, превышающему некоторый порог, для создания масштабируемых шрифтов. info -- масштаб шрифта -- управляет размером результирующего растрового изображения SDF так же, как при создании обычного растрового глифа/кодовой точки -- символ для создания SDF для заполнения -- дополнительные "pixels" вокруг символа, которые заполняются расстоянием до символа (не 0), что позволяет использовать такие эффекты, как битовые контуры onedge_value -- значение 0-255  для проверки SDF для восстановления символа (т.е. изоконтура символа) pixel_dist_scale -- на какое значение должен увеличиться SDF при перемещении на один SDF "pixel"  от края (на 0..255 scale), если положительный, > onedge_value находится внутри; если отрицательное значение, < onedge_value находится внутри width,height -- выходная высота и ширина растрового изображения SDF (включая заполнение) xoff,yoff -- выходное начало символа, return value -- двумерный array byte 0..255, width*высота в размере

pixel_dist_scale и onedge_value — это масштаб и offset, которые позволяют оптимально использовать ограниченный 0..255  для вашего приложения, жертвуя точностью и спецэффектами. Значения SDF вне диапазона 0..255 a ограничиваются значением 0..255.

Пример:
Scale = stbtt_ScaleForPixelHeight(22)
padding = 5
onedge_value = 180
pixel_dist_scale = 180/5.0 = 36.0

Это создаст растровое изображение SDF, в котором высота символа составляет около 22 пикселей, а высота всего растрового изображения — около 22+5+5=32  пикселей. Чтобы создать фигуру с заливкой, выберите SDF в каждом пикселе и заполните пиксель, если значение SDF больше или равно 180/255. (. На самом деле вам понадобится сглаживание, что выходит за рамки этого примера.) Кроме того, вы можете вычислить контуры offset (например, для обводки границы символа внутри и снаружи или только снаружи).

Например, чтобы заполнить вне символа до пикселей 3 SDF
, вы должны сравнить его с (180-36.0*3)/255 = 72/255. . Вышеуказанный выбор переменных отображает диапазон от пикселей 5 вне формы до пикселей 2 внутри формы до 0..255; . Это предназначено в первую очередь только для применения внешних эффектов (внутренний диапазон необходим для обеспечения правильного сглаживание шрифта *меньших* размеров)

function вычисляет SDF аналитически для каждого пикселя SDF, а не, например,
создание растрового изображения с более высоким разрешением и его аппроксимация. Теоретически качество должно быть максимально высоким для SDF такого размера и представления, но неясно, верно ли это на практике (возможно, создание растрового изображения с более высоким разрешением и вычисления на его основе могут предотвратить выпадение).

Алгоритм вообще не был оптимизирован, поэтому ожидайте, что он будет медленным при вычислении большого количества символов или очень больших размеров.

////////////////////////////////////////////////////////////////////////////

Ищем правильный шрифт...

Вам действительно следует просто решить эту проблему в автономном режиме, сохранить свои собственные таблицы.
что это за шрифт, и не пытайтесь получить это из файла .ttf.
Это потому, что извлечь его из файла .ttf очень сложно, потому что имена в файле могут появляться во многих возможных кодировках, на многих возможных языках и, например, если вам нужно сравнение без учета регистра, детали этого зависят от кодировки и языка сложным образом (фактически недостаточно указано в truetype, но также гигантское).

Но использовать предоставленные function можно двумя возможными способами:
stbtt_FindMatchingFont() будет использовать *чувствительные к регистру* сравнения имен в кодировке Unicode, чтобы попытаться найти нужный вам шрифт; вы можете запустить это перед вызовом stbtt_InitFont()

stbtt_GetFontNameString() , что позволит вам самостоятельно получить любые string из файла и выполнить их собственные сравнения.
Сначала вам нужно было вызвать stbtt_InitFont().

</details>

**Реализация в заголовке:** [stb_truetype.h:5201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5201) · [Адаптер LMX: text.lm2:1743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1743)

Источник: [stb_truetype.h:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-967) · [Адаптер LMX: text.lm2:1743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1743) · [stb_truetype.h:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1038) · [Адаптер LMX: text.lm2:1743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1743) · [stb_truetype.h:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1038) · [Адаптер LMX: text.lm2:1743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1743)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:1038 (stb: stbtt_FindMatchingFont)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1038) · [Адаптер LMX: text.lm2:1743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1743)


<a id="method-capi_34837e5b78113425"></a>
## `stbtt_FindSVGDoc`

освобождает данные, выделенные выше

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `gl` | `int` | Индекс глифа, для которого запрашивается SVG-документ. † |

**Тип результата LMX:** `@uchar`.

```c
STBTT_DEF unsigned char * stbtt_FindSVGDoc ( const stbtt_fontinfo * info , int gl )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`stbtt_FindSVGDoc`](../text.lm2#L2014):**

```lm2
text\font\stb\stbtt_FindSVGDoc(input_info input_gl)
```

**Реализация в заголовке:** [stb_truetype.h:2790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2790) · [Адаптер LMX: text.lm2:2006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2006)

Источник: [stb_truetype.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-875) · [Адаптер LMX: text.lm2:2006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2006) · [stb_truetype.h:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-877) · [Адаптер LMX: text.lm2:2006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2006) · [stb_truetype.h:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-877) · [Адаптер LMX: text.lm2:2006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2006)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:877 (stb: stbtt_FindSVGDoc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-877) · [Адаптер LMX: text.lm2:2006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2006)


<a id="method-capi_54f6f7d976b3da29"></a>
## `stbtt_FreeBitmap`

заполняет svg данными SVG персонажа. возвращает размер данных или 0, если SVG не найден.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bitmap` | `@uchar` | Освобождаемая ранее выделенная память растра или поля расстояний глифа. † |
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
STBTT_DEF void stbtt_FreeBitmap ( unsigned char * bitmap , void * userdata )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_FreeBitmap`](../text.lm2#L2763):**

```lm2
text\font\stb\stbtt_FreeBitmap(input_bitmap input_userdata)
```

<details>
<summary>Подробности из документации библиотеки</summary>

///////////////////////////////////////////////////////////////////////////

BITMAP RENDERING

</details>

**Реализация в заголовке:** [stb_truetype.h:3823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3823) · [Адаптер LMX: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756)

Источник: [stb_truetype.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-880) · [Адаптер LMX: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756) · [stb_truetype.h:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-888) · [Адаптер LMX: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756) · [stb_truetype.h:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-888) · [Адаптер LMX: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:888 (stb: stbtt_FreeBitmap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-888) · [Адаптер LMX: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756)


<a id="method-capi_b83cb527a23b4f75"></a>
## `stbtt_FreeSDF`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bitmap` | `@uchar` | Освобождаемая ранее выделенная память растра или поля расстояний глифа. † |
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
STBTT_DEF void stbtt_FreeSDF ( unsigned char * bitmap , void * userdata )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_FreeSDF`](../text.lm2#L2769):**

```lm2
text\font\stb\stbtt_FreeSDF(input_bitmap input_userdata)
```

**Реализация в заголовке:** [stb_truetype.h:4889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4889) · [Адаптер LMX: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756)

Источник: [stb_truetype.h:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-962) · [Адаптер LMX: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756) · [stb_truetype.h:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-962) · [Адаптер LMX: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:962 (stb: stbtt_FreeSDF)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-962) · [Адаптер LMX: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756)


<a id="method-capi_a1664a7c19edeba7"></a>
## `stbtt_FreeShape`

возвращает количество vertex и заполняет *vertices pointer на них, они выражены в координатах "unscaled"

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `vertices` | `@stbtt_vertex` | Освобождаемый ранее выделенный массив вершин контура глифа. † |

```c
STBTT_DEF void stbtt_FreeShape ( const stbtt_fontinfo * info , stbtt_vertex * vertices )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_FreeShape`](../text.lm2#L2416):**

```lm2
text\font\stb\stbtt_FreeShape(input_info input_vertices)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Форма представляет собой серию контуров. Каждый из них начинается с STBTT_moveto, затем состоит из серии смешанных сегментов STBTT_lineto и STBTT_curveto. Lineto рисует линию от предыдущей конечной точки до ее x,y; кривая to рисует квадратичную кривую Безье от предыдущей конечной точки до ее x,y, используя cx,cy в качестве контрольной точки Безье.

</details>

**Реализация в заголовке:** [stb_truetype.h:2785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2785) · [Адаптер LMX: text.lm2:2409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2409)

Источник: [stb_truetype.h:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-864) · [Адаптер LMX: text.lm2:2409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2409) · [stb_truetype.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-874) · [Адаптер LMX: text.lm2:2409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2409) · [stb_truetype.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-874) · [Адаптер LMX: text.lm2:2409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2409)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:874 (stb: stbtt_FreeShape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-874) · [Адаптер LMX: text.lm2:2409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2409)


<a id="method-capi_76c8c0417902bfe2"></a>
## `stbtt_GetBakedQuad`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chardata` | `const: @stbtt_bakedchar` | Записи метрик глифов и их размещения в атласе для подготовленных символов. † |
| `pw` | `int` | Ширина растра атласа глифов. † |
| `ph` | `int` | Те же данные, что выше |
| `char_index` | `int` | Character для отображения |
| `xpos` | `@float` | Текущая координата x текстового пера, обновляемая на величину продвижения глифа. † |
| `ypos` | `@float` | Pointers на текущую позицию в пространстве screen pixels |
| `q` | `@stbtt_aligned_quad` | Выход: quad для рисования |
| `opengl_fillrule` | `int` | Правило растеризации для выравнивания прямоугольника глифа по пикселям. † |

```c
STBTT_DEF void stbtt_GetBakedQuad ( const stbtt_bakedchar * chardata , int pw , int ph , int char_index , float * xpos , float * ypos , stbtt_aligned_quad * q , int opengl_fillrule )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetBakedQuad`](../text.lm2#L1833):**

```lm2
text\font\stb\stbtt_GetBakedQuad(input_chardata input_pw input_ph input_char_index input_xpos input_ypos input_q input_opengl_fillrule)
```

**Реализация в заголовке:** [stb_truetype.h:3974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3974) · [Адаптер LMX: text.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1817)

Источник: [stb_truetype.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-553) · [Адаптер LMX: text.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1817) · [stb_truetype.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-554) · [Адаптер LMX: text.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1817) · [stb_truetype.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-553) · [Адаптер LMX: text.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1817) · [stb_truetype.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-556) · [Адаптер LMX: text.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1817) · [stb_truetype.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-555) · [Адаптер LMX: text.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1817)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:553 (stb: stbtt_GetBakedQuad)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-553) · [Адаптер LMX: text.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1817)


<a id="method-capi_b2fcb8f5df8f3f61"></a>
## `stbtt_GetCodepointBitmap`

освобождает растровое изображение, расположенное ниже

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `scale_x` | `float` | Горизонтальный масштаб геометрии глифа. † |
| `scale_y` | `float` | Вертикальный масштаб геометрии глифа. † |
| `codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |
| `width` | `@int` | Место возврата ширины созданного изображения глифа. † |
| `height` | `@int` | Место возврата высоты созданного изображения глифа. † |
| `xoff` | `@int` | Горизонтальное смещение глифа или растрового изображения. † |
| `yoff` | `@int` | Вертикальное смещение глифа или растрового изображения. † |

**Тип результата LMX:** `@uchar`.

```c
STBTT_DEF unsigned char * stbtt_GetCodepointBitmap ( const stbtt_fontinfo * info , float scale_x , float scale_y , int codepoint , int * width , int * height , int * xoff , int * yoff )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`stbtt_GetCodepointBitmap`](../text.lm2#L1933):**

```lm2
text\font\stb\stbtt_GetCodepointBitmap(input_info input_scale_x input_scale_y input_codepoint input_width input_height input_xoff input_yoff)
```

**Реализация в заголовке:** [stb_truetype.h:3912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3912) · [Адаптер LMX: text.lm2:1917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1917)

Источник: [stb_truetype.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-889) · [Адаптер LMX: text.lm2:1917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1917) · [stb_truetype.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-891) · [Адаптер LMX: text.lm2:1917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1917) · [stb_truetype.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-891) · [Адаптер LMX: text.lm2:1917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1917)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:891 (stb: stbtt_GetCodepointBitmap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-891) · [Адаптер LMX: text.lm2:1917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1917)


<a id="method-capi_0fa04ae3cf9e49ac"></a>
## `stbtt_GetCodepointBitmapBox`

то же, что stbtt_MakeCodepointBitmapSubpixel, но выполняется предварительная фильтрация (см. stbtt_PackSetOversampling)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |
| `scale_x` | `float` | Горизонтальный масштаб геометрии глифа. † |
| `scale_y` | `float` | Вертикальный масштаб геометрии глифа. † |
| `ix0` | `@int` | Место возврата минимальной координаты x границ растра глифа. † |
| `iy0` | `@int` | Место возврата минимальной координаты y границ растра глифа. † |
| `ix1` | `@int` | Место возврата максимальной координаты x границ растра глифа. † |
| `iy1` | `@int` | Место возврата максимальной координаты y границ растра глифа. † |

```c
STBTT_DEF void stbtt_GetCodepointBitmapBox ( const stbtt_fontinfo * font , int codepoint , float scale_x , float scale_y , int * ix0 , int * iy0 , int * ix1 , int * iy1 )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetCodepointBitmapBox`](../text.lm2#L2131):**

```lm2
text\font\stb\stbtt_GetCodepointBitmapBox(input_font input_codepoint input_scale_x input_scale_y input_ix0 input_iy0 input_ix1 input_iy1)
```

**Реализация в заголовке:** [stb_truetype.h:2862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2862) · [Адаптер LMX: text.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2116)

Источник: [stb_truetype.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-915) · [Адаптер LMX: text.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2116) · [stb_truetype.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-918) · [Адаптер LMX: text.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2116) · [stb_truetype.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-918) · [Адаптер LMX: text.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2116)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:918 (stb: stbtt_GetCodepointBitmapBox)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-918) · [Адаптер LMX: text.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2116)


<a id="method-capi_abc6931c06e702cc"></a>
## `stbtt_GetCodepointBitmapBoxSubpixel`

получить bbox растрового изображения, центрированный вокруг начала координат глифа; поэтому ширина растрового изображения равна ix1-ix0, высота — iy1-iy0, а место для размещения растрового изображения в левом верхнем углу — (leftSideBearing*scale,iy0). (Обратите внимание, что растровое изображение использует y-увеличение вниз, а фигура использует y-увеличение вверх, поэтому CodepointBitmapBox и CodepointBox инвертируются.)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |
| `scale_x` | `float` | Горизонтальный масштаб геометрии глифа. † |
| `scale_y` | `float` | Вертикальный масштаб геометрии глифа. † |
| `shift_x` | `float` | Горизонтальное смещение глифа или растрового изображения. † |
| `shift_y` | `float` | Вертикальное смещение глифа или растрового изображения. † |
| `ix0` | `@int` | Место возврата минимальной координаты x границ растра глифа. † |
| `iy0` | `@int` | Место возврата минимальной координаты y границ растра глифа. † |
| `ix1` | `@int` | Место возврата максимальной координаты x границ растра глифа. † |
| `iy1` | `@int` | Место возврата максимальной координаты y границ растра глифа. † |

```c
STBTT_DEF void stbtt_GetCodepointBitmapBoxSubpixel ( const stbtt_fontinfo * font , int codepoint , float scale_x , float scale_y , float shift_x , float shift_y , int * ix0 , int * iy0 , int * ix1 , int * iy1 )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetCodepointBitmapBoxSubpixel`](../text.lm2#L2091):**

```lm2
text\font\stb\stbtt_GetCodepointBitmapBoxSubpixel(input_font input_codepoint input_scale_x input_scale_y input_shift_x input_shift_y input_ix0 input_iy0 input_ix1 input_iy1)
```

**Реализация в заголовке:** [stb_truetype.h:2857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2857) · [Адаптер LMX: text.lm2:2072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2072)

Источник: [stb_truetype.h:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-919) · [Адаптер LMX: text.lm2:2072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2072) · [stb_truetype.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-925) · [Адаптер LMX: text.lm2:2072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2072) · [stb_truetype.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-925) · [Адаптер LMX: text.lm2:2072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2072)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:925 (stb: stbtt_GetCodepointBitmapBoxSubpixel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-925) · [Адаптер LMX: text.lm2:2072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2072)


<a id="method-capi_45c81b55e7b4835b"></a>
## `stbtt_GetCodepointBitmapSubpixel`

выделяет достаточно большое одноканальное растровое изображение с разрешением 8 бит на пиксель и отображает в нем указанный символ/глиф в указанном масштабе со сглаживанием. 0 — без покрытия (прозрачный), 255 — полностью закрытый (непрозрачный). *width и *height заполняются шириной и высотой растрового изображения, которые хранятся слева направо и сверху вниз.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `scale_x` | `float` | Горизонтальный масштаб геометрии глифа. † |
| `scale_y` | `float` | Вертикальный масштаб геометрии глифа. † |
| `shift_x` | `float` | Горизонтальное смещение глифа или растрового изображения. † |
| `shift_y` | `float` | Вертикальное смещение глифа или растрового изображения. † |
| `codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |
| `width` | `@int` | Место возврата ширины созданного изображения глифа. † |
| `height` | `@int` | Место возврата высоты созданного изображения глифа. † |
| `xoff` | `@int` | Горизонтальное смещение глифа или растрового изображения. † |
| `yoff` | `@int` | Вертикальное смещение глифа или растрового изображения. † |

**Тип результата LMX:** `@uchar`.

```c
STBTT_DEF unsigned char * stbtt_GetCodepointBitmapSubpixel ( const stbtt_fontinfo * info , float scale_x , float scale_y , float shift_x , float shift_y , int codepoint , int * width , int * height , int * xoff , int * yoff )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`stbtt_GetCodepointBitmapSubpixel`](../text.lm2#L1891):**

```lm2
text\font\stb\stbtt_GetCodepointBitmapSubpixel(input_info input_scale_x input_scale_y input_shift_x input_shift_y input_codepoint input_width input_height input_xoff input_yoff)
```

<details>
<summary>Подробности из документации библиотеки</summary>

xoff/yoff — это offset в пикселях от начала координат глифа до верхнего левого угла растрового изображения.

</details>

**Реализация в заголовке:** [stb_truetype.h:3897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3897) · [Адаптер LMX: text.lm2:1871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1871)

Источник: [stb_truetype.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-892) · [Адаптер LMX: text.lm2:1871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1871) · [stb_truetype.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-900) · [Адаптер LMX: text.lm2:1871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1871) · [stb_truetype.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-900) · [Адаптер LMX: text.lm2:1871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1871)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:900 (stb: stbtt_GetCodepointBitmapSubpixel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-900) · [Адаптер LMX: text.lm2:1871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1871)


<a id="method-capi_9aac3fcb8f60a71b"></a>
## `stbtt_GetCodepointBox`

дополнительная сумма для добавления к значению 'advance' между ch1 и ch2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |
| `x0` | `@int` | Место возврата минимальной координаты x границ шрифта или глифа. † |
| `y0` | `@int` | Место возврата минимальной координаты y границ шрифта или глифа. † |
| `x1` | `@int` | Место возврата максимальной координаты x границ шрифта или глифа. † |
| `y1` | `@int` | Место возврата максимальной координаты y границ шрифта или глифа. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetCodepointBox ( const stbtt_fontinfo * info , int codepoint , int * x0 , int * y0 , int * x1 , int * y1 )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetCodepointBox`](../text.lm2#L2237):**

```lm2
text\font\stb\stbtt_GetCodepointBox(input_info input_codepoint input_x0 input_y0 input_x1 input_y1)
```

**Реализация в заголовке:** [stb_truetype.h:1687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1687) · [Адаптер LMX: text.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2224)

Источник: [stb_truetype.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-810) · [Адаптер LMX: text.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2224) · [stb_truetype.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-812) · [Адаптер LMX: text.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2224) · [stb_truetype.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-812) · [Адаптер LMX: text.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2224)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:812 (stb: stbtt_GetCodepointBox)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-812) · [Адаптер LMX: text.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2224)


<a id="method-capi_a9204f079e2ed5f9"></a>
## `stbtt_GetCodepointHMetrics`

положение и толщина подчеркивания, как определено в таблице "post".

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |
| `advanceWidth` | `@int` | Горизонтальное продвижение после глифа. † |
| `leftSideBearing` | `@int` | Расстояние от начала глифа до левой границы его контура. † |

```c
STBTT_DEF void stbtt_GetCodepointHMetrics ( const stbtt_fontinfo * info , int codepoint , int * advanceWidth , int * leftSideBearing )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetCodepointHMetrics`](../text.lm2#L2192):**

```lm2
text\font\stb\stbtt_GetCodepointHMetrics(input_info input_codepoint input_advanceWidth input_leftSideBearing)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает 1 в случае успеха (таблица присутствует), 0 в случае неудачи.

</details>

**Реализация в заголовке:** [stb_truetype.h:2714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2714) · [Адаптер LMX: text.lm2:2182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2182)

Источник: [stb_truetype.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-800) · [Адаптер LMX: text.lm2:2182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2182) · [stb_truetype.h:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-804) · [Адаптер LMX: text.lm2:2182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2182)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:804 (stb: stbtt_GetCodepointHMetrics)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-804) · [Адаптер LMX: text.lm2:2182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2182)


<a id="method-capi_113d407437c1314f"></a>
## `stbtt_GetCodepointKernAdvance`

leftSideBearing — это offset от текущего горизонтального положения до левого края символа. advanceWidth — это offset от текущего горизонтального положения до следующего горизонтального положения. Они выражаются в немасштабированных координатах.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `ch1` | `int` | Первая кодовая точка Unicode кернинговой пары. † |
| `ch2` | `int` | Вторая кодовая точка Unicode кернинговой пары. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetCodepointKernAdvance ( const stbtt_fontinfo * info , int ch1 , int ch2 )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetCodepointKernAdvance`](../text.lm2#L2165):**

```lm2
text\font\stb\stbtt_GetCodepointKernAdvance(input_info input_ch1 input_ch2)
```

**Реализация в заголовке:** [stb_truetype.h:2707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2707) · [Адаптер LMX: text.lm2:2154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2154)

Источник: [stb_truetype.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-805) · [Адаптер LMX: text.lm2:2154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2154) · [stb_truetype.h:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-809) · [Адаптер LMX: text.lm2:2154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2154) · [stb_truetype.h:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-809) · [Адаптер LMX: text.lm2:2154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2154)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:809 (stb: stbtt_GetCodepointKernAdvance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-809) · [Адаптер LMX: text.lm2:2154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2154)


<a id="method-capi_c81c40eb31d4d962"></a>
## `stbtt_GetCodepointSDF`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `scale` | `float` | Масштаб преобразования координат шрифта в пиксели поля расстояний. † |
| `codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |
| `padding` | `int` | Дополнительная граница вокруг поля расстояний глифа. † |
| `onedge_value` | `uchar` | Закодированное значение поля расстояний, соответствующее контуру глифа. † |
| `pixel_dist_scale` | `float` | Изменение закодированного значения SDF на пиксель знакового расстояния. † |
| `width` | `@int` | Место возврата ширины созданного изображения глифа. † |
| `height` | `@int` | Место возврата высоты созданного изображения глифа. † |
| `xoff` | `@int` | Горизонтальное смещение глифа или растрового изображения. † |
| `yoff` | `@int` | Вертикальное смещение глифа или растрового изображения. † |

**Тип результата LMX:** `@uchar`.

```c
STBTT_DEF unsigned char * stbtt_GetCodepointSDF ( const stbtt_fontinfo * info , float scale , int codepoint , int padding , unsigned char onedge_value , float pixel_dist_scale , int * width , int * height , int * xoff , int * yoff )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`stbtt_GetCodepointSDF`](../text.lm2#L1977):**

```lm2
text\font\stb\stbtt_GetCodepointSDF(input_info input_scale input_codepoint input_padding input_onedge_value input_pixel_dist_scale input_width input_height input_xoff input_yoff)
```

**Реализация в заголовке:** [stb_truetype.h:4884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4884) · [Адаптер LMX: text.lm2:1958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1958)

Источник: [stb_truetype.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-966) · [Адаптер LMX: text.lm2:1958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1958) · [stb_truetype.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-966) · [Адаптер LMX: text.lm2:1958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1958)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:966 (stb: stbtt_GetCodepointSDF)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-966) · [Адаптер LMX: text.lm2:1958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1958)


<a id="method-capi_3307e57ef7bbf927"></a>
## `stbtt_GetCodepointSVG`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `unicode_codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |
| `svg` | `const: @@char` | Место возврата данных SVG-документа глифа. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetCodepointSVG ( const stbtt_fontinfo * info , int unicode_codepoint , const char * * svg )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetCodepointSVG`](../text.lm2#L2067):**

```lm2
text\font\stb\stbtt_GetCodepointSVG(input_info input_unicode_codepoint input_svg)
```

**Реализация в заголовке:** [stb_truetype.h:2824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2824) · [Адаптер LMX: text.lm2:2058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2058)

Источник: [stb_truetype.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-878) · [Адаптер LMX: text.lm2:2058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2058) · [stb_truetype.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-878) · [Адаптер LMX: text.lm2:2058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2058)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:878 (stb: stbtt_GetCodepointSVG)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-878) · [Адаптер LMX: text.lm2:2058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2058)


<a id="method-capi_9a6724ce88b93923"></a>
## `stbtt_GetCodepointShape`

возвращает ненулевое значение, если для этого глифа ничего не нарисовано

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `unicode_codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |
| `vertices` | `@@stbtt_vertex` | Место возврата массива вершин контура глифа. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetCodepointShape ( const stbtt_fontinfo * info , int unicode_codepoint , stbtt_vertex * * vertices )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetCodepointShape`](../text.lm2#L2281):**

```lm2
text\font\stb\stbtt_GetCodepointShape(input_info input_unicode_codepoint input_vertices)
```

**Реализация в заголовке:** [stb_truetype.h:1635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1635) · [Адаптер LMX: text.lm2:2271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2271)

Источник: [stb_truetype.h:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-860) · [Адаптер LMX: text.lm2:2271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2271) · [stb_truetype.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-862) · [Адаптер LMX: text.lm2:2271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2271) · [stb_truetype.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-862) · [Адаптер LMX: text.lm2:2271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2271)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:862 (stb: stbtt_GetCodepointShape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-862) · [Адаптер LMX: text.lm2:2271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2271)


<a id="method-capi_0f3421ec8b0096aa"></a>
## `stbtt_GetFontBoundingBox`

аналогичен GetFontVMetrics, но возвращает значения "typographic" из таблицы OS/2  (специфично для файлов MS/Windows TTF).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `x0` | `@int` | Место возврата минимальной координаты x границ шрифта или глифа. † |
| `y0` | `@int` | Место возврата минимальной координаты y границ шрифта или глифа. † |
| `x1` | `@int` | Место возврата максимальной координаты x границ шрифта или глифа. † |
| `y1` | `@int` | Место возврата максимальной координаты y границ шрифта или глифа. † |

```c
STBTT_DEF void stbtt_GetFontBoundingBox ( const stbtt_fontinfo * info , int * x0 , int * y0 , int * x1 , int * y1 )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetFontBoundingBox`](../text.lm2#L2390):**

```lm2
text\font\stb\stbtt_GetFontBoundingBox(input_info input_x0 input_y0 input_x1 input_y1)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает 1 в случае успеха (таблица присутствует), 0 в случае неудачи.

</details>

**Реализация в заголовке:** [stb_truetype.h:2749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2749) · [Адаптер LMX: text.lm2:2379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2379)

Источник: [stb_truetype.h:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-791) · [Адаптер LMX: text.lm2:2379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2379) · [stb_truetype.h:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-796) · [Адаптер LMX: text.lm2:2379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2379) · [stb_truetype.h:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-796) · [Адаптер LMX: text.lm2:2379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2379)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:796 (stb: stbtt_GetFontBoundingBox)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-796) · [Адаптер LMX: text.lm2:2379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2379)


<a id="method-capi_3e5fd449fa1ed91d"></a>
## `stbtt_GetFontHMetrics`

восхождение — это координата над базовой линией, на которую простирается шрифт; спуск — это координата ниже базовой линии, на которую расширяется шрифт (т. е. обычно она отрицательна) lineGap — это расстояние между спуском одной строки и подъемом следующей строки... поэтому вам следует увеличить вертикальное положение на "*ascent - *descent + *lineGap", они выражены в немасштабированных координатах, поэтому вы должны умножить на коэффициент масштабирования для данного размера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `vertTypoAscender` | `@int` | Место возврата вертикальной типографской метрики верхнего выноса. † |
| `vertTypoDescender` | `@int` | Место возврата вертикальной типографской метрики нижнего выноса. † |
| `vertTypoLineGap` | `@int` | Место возврата вертикального типографского межстрочного интервала. † |

```c
STBTT_DEF void stbtt_GetFontHMetrics ( const stbtt_fontinfo * info , int * vertTypoAscender , int * vertTypoDescender , int * vertTypoLineGap )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetFontHMetrics`](../text.lm2#L2374):**

```lm2
text\font\stb\stbtt_GetFontHMetrics(input_info input_vertTypoAscender input_vertTypoDescender input_vertTypoLineGap)
```

**Реализация в заголовке:** [stb_truetype.h:2731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2731) · [Адаптер LMX: text.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2362)

Источник: [stb_truetype.h:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-780) · [Адаптер LMX: text.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2362) · [stb_truetype.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-787) · [Адаптер LMX: text.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2362) · [stb_truetype.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-787) · [Адаптер LMX: text.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2362)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:787 (stb: stbtt_GetFontHMetrics)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-787) · [Адаптер LMX: text.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2362)


<a id="method-capi_b7d3d3b0e0ccc2fa"></a>
## `stbtt_GetFontNameDefault`

возвращает string (которая может быть byte double с обратным порядком byte, например, для Юникода) и помещает длину в byte в *length.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `output_buffer` | `@char` | Целевой буфер выбранного имени шрифта по умолчанию. † |
| `output_buffer_len` | `size_t` | Длина или размер данных, на которые ссылается `output_buffer`. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetFontNameDefault ( const stbtt_fontinfo * font , char * output_buffer , size_t output_buffer_len )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetFontNameDefault`](../text.lm2#L2297):**

```lm2
text\font\stb\stbtt_GetFontNameDefault(input_font input_output_buffer input_output_buffer_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

некоторые значения идентификаторов приведены ниже; подробнее см. спецификацию truetype:
https://developer.apple.com/fonts/TrueType-Reference-Manual/RM06/Chap6name.html
http://www.microsoft.com/typography/otspec/name.htm

</details>

**Реализация в заголовке:** [stb_truetype.h:5041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5041) · [Адаптер LMX: text.lm2:2286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2286)

Источник: [stb_truetype.h:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1054) · [Адаптер LMX: text.lm2:2286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2286) · [stb_truetype.h:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1061) · [Адаптер LMX: text.lm2:2286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2286) · [stb_truetype.h:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1061) · [Адаптер LMX: text.lm2:2286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2286)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:1061 (stb: stbtt_GetFontNameDefault)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1061) · [Адаптер LMX: text.lm2:2286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2286)


<a id="method-capi_a7978dd191a94fd7"></a>
## `stbtt_GetFontNameString`

возвращает 1/0 , идентична ли первая string, интерпретируемая как utf8, второй string, интерпретируемой как utf16 с прямым порядком байтов... полезно для string из следующей функции

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `length` | `@int` | Место возврата длины выбранной записи имени шрифта в байтах. † |
| `platformID` | `int` | Идентификатор платформы для выбора записи имени шрифта. † |
| `encodingID` | `int` | Идентификатор кодировки для выбора записи имени шрифта. † |
| `languageID` | `int` | Идентификатор языка для выбора записи имени шрифта. † |
| `nameID` | `int` | Идентификатор категории записи имени. † |

**Тип результата LMX:** `const: @char`.

```c
STBTT_DEF const char * stbtt_GetFontNameString ( const stbtt_fontinfo * font , int * length , int platformID , int encodingID , int languageID , int nameID )
```

**Нативный результат:** `const char *`.

**Форма вызова [`stbtt_GetFontNameString`](../text.lm2#L2316):**

```lm2
text\font\stb\stbtt_GetFontNameString(input_font input_length input_platformID input_encodingID input_languageID input_nameID)
```

**Реализация в заголовке:** [stb_truetype.h:4946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4946) · [Адаптер LMX: text.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2302)

Источник: [stb_truetype.h:1050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1050) · [Адаптер LMX: text.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2302) · [stb_truetype.h:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1053) · [Адаптер LMX: text.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2302) · [stb_truetype.h:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1053) · [Адаптер LMX: text.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2302)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:1053 (stb: stbtt_GetFontNameString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1053) · [Адаптер LMX: text.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2302)


<a id="method-capi_a63cb12e8e481b00"></a>
## `stbtt_GetFontOffsetForIndex`

Эта function определит количество шрифтов в файле шрифтов. Файлы коллекции TrueType (.ttc) могут содержать несколько шрифтов, а файлы шрифтов TrueType (.ttf) содержат только один шрифт. Количество шрифтов можно использовать для индексации с помощью предыдущей function, где index находится в диапазоне от нуля до одного меньше, чем общее количество шрифтов. В случае возникновения ошибки возвращается -1.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uchar` | Байты шрифта TrueType/OpenType или коллекции шрифтов. † |
| `index` | `int` | Индекс шрифта во входной коллекции шрифтов. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetFontOffsetForIndex ( const unsigned char * data , int index )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetFontOffsetForIndex`](../text.lm2#L1772):**

```lm2
text\font\stb\stbtt_GetFontOffsetForIndex(input_data input_index)
```

**Реализация в заголовке:** [stb_truetype.h:5186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5186) · [Адаптер LMX: text.lm2:1761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1761)

Источник: [stb_truetype.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-702) · [Адаптер LMX: text.lm2:1761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1761) · [stb_truetype.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-708) · [Адаптер LMX: text.lm2:1761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1761) · [stb_truetype.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-708) · [Адаптер LMX: text.lm2:1761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1761)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:708 (stb: stbtt_GetFontOffsetForIndex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-708) · [Адаптер LMX: text.lm2:1761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1761)


<a id="method-capi_a8c582c985c251ae"></a>
## `stbtt_GetFontUnderlineMetrics`

ограничивающая рамка вокруг всех возможных символов

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `position` | `@int` | Место возврата положения подчёркивания шрифта. † |
| `thickness` | `@int` | Место возврата толщины подчёркивания шрифта. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetFontUnderlineMetrics ( const stbtt_fontinfo * info , int * position , int * thickness )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetFontUnderlineMetrics`](../text.lm2#L2330):**

```lm2
text\font\stb\stbtt_GetFontUnderlineMetrics(input_info input_position input_thickness)
```

**Реализация в заголовке:** [stb_truetype.h:2757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2757) · [Адаптер LMX: text.lm2:2321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2321)

Источник: [stb_truetype.h:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-797) · [Адаптер LMX: text.lm2:2321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2321) · [stb_truetype.h:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-799) · [Адаптер LMX: text.lm2:2321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2321) · [stb_truetype.h:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-799) · [Адаптер LMX: text.lm2:2321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2321)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:799 (stb: stbtt_GetFontUnderlineMetrics)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-799) · [Адаптер LMX: text.lm2:2321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2321)


<a id="method-capi_b0a4056c7052fe65"></a>
## `stbtt_GetFontVMetrics`

вычисляет коэффициент масштабирования для создания шрифта, размер EM которого сопоставлен с высотой 'pixels'. Вероятно, это то, что вычисляют традиционные API, но я не уверен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `ascent` | `@int` | Метрика высоты шрифта над базовой линией. † |
| `descent` | `@int` | Метрика глубины шрифта под базовой линией. † |
| `lineGap` | `@int` | Метрика дополнительного межстрочного интервала шрифта. † |

```c
STBTT_DEF void stbtt_GetFontVMetrics ( const stbtt_fontinfo * info , int * ascent , int * descent , int * lineGap )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetFontVMetrics`](../text.lm2#L2345):**

```lm2
text\font\stb\stbtt_GetFontVMetrics(input_info input_ascent input_descent input_lineGap)
```

**Реализация в заголовке:** [stb_truetype.h:2724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2724) · [Адаптер LMX: text.lm2:2335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2335)

Источник: [stb_truetype.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-775) · [Адаптер LMX: text.lm2:2335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2335) · [stb_truetype.h:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-779) · [Адаптер LMX: text.lm2:2335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:779 (stb: stbtt_GetFontVMetrics)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-779) · [Адаптер LMX: text.lm2:2335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2335)


<a id="method-capi_013af1b2b2453109"></a>
## `stbtt_GetFontVMetricsOS2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `typoAscent` | `@int` | Метрика высоты шрифта над базовой линией. † |
| `typoDescent` | `@int` | Метрика глубины шрифта под базовой линией. † |
| `typoLineGap` | `@int` | Метрика дополнительного межстрочного интервала шрифта. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetFontVMetricsOS2 ( const stbtt_fontinfo * info , int * typoAscent , int * typoDescent , int * typoLineGap )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetFontVMetricsOS2`](../text.lm2#L2358):**

```lm2
text\font\stb\stbtt_GetFontVMetricsOS2(input_info input_typoAscent input_typoDescent input_typoLineGap)
```

**Реализация в заголовке:** [stb_truetype.h:2738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2738) · [Адаптер LMX: text.lm2:2349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2349)

Источник: [stb_truetype.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-790) · [Адаптер LMX: text.lm2:2349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2349)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:790 (stb: stbtt_GetFontVMetricsOS2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-790) · [Адаптер LMX: text.lm2:2349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2349)


<a id="method-capi_fa89d79d6f8641eb"></a>
## `stbtt_GetGlyphBitmap`

то же, что stbtt_GetCodepointBitmapBox, но для персонажа можно указать субпиксельный сдвиг

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `scale_x` | `float` | Горизонтальный масштаб геометрии глифа. † |
| `scale_y` | `float` | Вертикальный масштаб геометрии глифа. † |
| `glyph` | `int` | Индекс глифа в шрифте. † |
| `width` | `@int` | Место возврата ширины созданного изображения глифа. † |
| `height` | `@int` | Место возврата высоты созданного изображения глифа. † |
| `xoff` | `@int` | Горизонтальное смещение глифа или растрового изображения. † |
| `yoff` | `@int` | Вертикальное смещение глифа или растрового изображения. † |

**Тип результата LMX:** `@uchar`.

```c
STBTT_DEF unsigned char * stbtt_GetGlyphBitmap ( const stbtt_fontinfo * info , float scale_x , float scale_y , int glyph , int * width , int * height , int * xoff , int * yoff )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`stbtt_GetGlyphBitmap`](../text.lm2#L1953):**

```lm2
text\font\stb\stbtt_GetGlyphBitmap(input_info input_scale_x input_scale_y input_glyph input_width input_height input_xoff input_yoff)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Следующие function эквивалентны вышеуказанным function, но работают с index глифов вместо кодовых точек Unicode (для эффективности)

</details>

**Реализация в заголовке:** [stb_truetype.h:3868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3868) · [Адаптер LMX: text.lm2:1937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1937)

Источник: [stb_truetype.h:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-926) · [Адаптер LMX: text.lm2:1937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1937) · [stb_truetype.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-931) · [Адаптер LMX: text.lm2:1937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1937) · [stb_truetype.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-931) · [Адаптер LMX: text.lm2:1937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1937)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:931 (stb: stbtt_GetGlyphBitmap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-931) · [Адаптер LMX: text.lm2:1937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1937)


<a id="method-capi_83c3387019b897ff"></a>
## `stbtt_GetGlyphBitmapBox`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `glyph` | `int` | Индекс глифа в шрифте. † |
| `scale_x` | `float` | Горизонтальный масштаб геометрии глифа. † |
| `scale_y` | `float` | Вертикальный масштаб геометрии глифа. † |
| `ix0` | `@int` | Место возврата минимальной координаты x границ растра глифа. † |
| `iy0` | `@int` | Место возврата минимальной координаты y границ растра глифа. † |
| `ix1` | `@int` | Место возврата максимальной координаты x границ растра глифа. † |
| `iy1` | `@int` | Место возврата максимальной координаты y границ растра глифа. † |

```c
STBTT_DEF void stbtt_GetGlyphBitmapBox ( const stbtt_fontinfo * font , int glyph , float scale_x , float scale_y , int * ix0 , int * iy0 , int * ix1 , int * iy1 )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetGlyphBitmapBox`](../text.lm2#L2149):**

```lm2
text\font\stb\stbtt_GetGlyphBitmapBox(input_font input_glyph input_scale_x input_scale_y input_ix0 input_iy0 input_ix1 input_iy1)
```

**Реализация в заголовке:** [stb_truetype.h:2852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2852) · [Адаптер LMX: text.lm2:2135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2135)

Источник: [stb_truetype.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-936) · [Адаптер LMX: text.lm2:2135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2135) · [stb_truetype.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-936) · [Адаптер LMX: text.lm2:2135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2135)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:936 (stb: stbtt_GetGlyphBitmapBox)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-936) · [Адаптер LMX: text.lm2:2135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2135)


<a id="method-capi_0b33d68b6dea4f41"></a>
## `stbtt_GetGlyphBitmapBoxSubpixel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `glyph` | `int` | Индекс глифа в шрифте. † |
| `scale_x` | `float` | Горизонтальный масштаб геометрии глифа. † |
| `scale_y` | `float` | Вертикальный масштаб геометрии глифа. † |
| `shift_x` | `float` | Горизонтальное смещение глифа или растрового изображения. † |
| `shift_y` | `float` | Вертикальное смещение глифа или растрового изображения. † |
| `ix0` | `@int` | Место возврата минимальной координаты x границ растра глифа. † |
| `iy0` | `@int` | Место возврата минимальной координаты y границ растра глифа. † |
| `ix1` | `@int` | Место возврата максимальной координаты x границ растра глифа. † |
| `iy1` | `@int` | Место возврата максимальной координаты y границ растра глифа. † |

```c
STBTT_DEF void stbtt_GetGlyphBitmapBoxSubpixel ( const stbtt_fontinfo * font , int glyph , float scale_x , float scale_y , float shift_x , float shift_y , int * ix0 , int * iy0 , int * ix1 , int * iy1 )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetGlyphBitmapBoxSubpixel`](../text.lm2#L2111):**

```lm2
text\font\stb\stbtt_GetGlyphBitmapBoxSubpixel(input_font input_glyph input_scale_x input_scale_y input_shift_x input_shift_y input_ix0 input_iy0 input_ix1 input_iy1)
```

**Реализация в заголовке:** [stb_truetype.h:2834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2834) · [Адаптер LMX: text.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2095)

Источник: [stb_truetype.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-937) · [Адаптер LMX: text.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2095) · [stb_truetype.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-937) · [Адаптер LMX: text.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2095)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:937 (stb: stbtt_GetGlyphBitmapBoxSubpixel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-937) · [Адаптер LMX: text.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2095)


<a id="method-capi_0e477a172496d271"></a>
## `stbtt_GetGlyphBitmapSubpixel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `scale_x` | `float` | Горизонтальный масштаб геометрии глифа. † |
| `scale_y` | `float` | Вертикальный масштаб геометрии глифа. † |
| `shift_x` | `float` | Горизонтальное смещение глифа или растрового изображения. † |
| `shift_y` | `float` | Вертикальное смещение глифа или растрового изображения. † |
| `glyph` | `int` | Индекс глифа в шрифте. † |
| `width` | `@int` | Место возврата ширины созданного изображения глифа. † |
| `height` | `@int` | Место возврата высоты созданного изображения глифа. † |
| `xoff` | `@int` | Горизонтальное смещение глифа или растрового изображения. † |
| `yoff` | `@int` | Вертикальное смещение глифа или растрового изображения. † |

**Тип результата LMX:** `@uchar`.

```c
STBTT_DEF unsigned char * stbtt_GetGlyphBitmapSubpixel ( const stbtt_fontinfo * info , float scale_x , float scale_y , float shift_x , float shift_y , int glyph , int * width , int * height , int * xoff , int * yoff )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`stbtt_GetGlyphBitmapSubpixel`](../text.lm2#L1912):**

```lm2
text\font\stb\stbtt_GetGlyphBitmapSubpixel(input_info input_scale_x input_scale_y input_shift_x input_shift_y input_glyph input_width input_height input_xoff input_yoff)
```

**Реализация в заголовке:** [stb_truetype.h:3828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3828) · [Адаптер LMX: text.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1895)

Источник: [stb_truetype.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-932) · [Адаптер LMX: text.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1895) · [stb_truetype.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-932) · [Адаптер LMX: text.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1895)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:932 (stb: stbtt_GetGlyphBitmapSubpixel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-932) · [Адаптер LMX: text.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1895)


<a id="method-capi_92af9fea25f18ebb"></a>
## `stbtt_GetGlyphBox`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `glyph_index` | `int` | Индекс глифа в шрифте. † |
| `x0` | `@int` | Место возврата минимальной координаты x границ шрифта или глифа. † |
| `y0` | `@int` | Место возврата минимальной координаты y границ шрифта или глифа. † |
| `x1` | `@int` | Место возврата максимальной координаты x границ шрифта или глифа. † |
| `y1` | `@int` | Место возврата максимальной координаты y границ шрифта или глифа. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetGlyphBox ( const stbtt_fontinfo * info , int glyph_index , int * x0 , int * y0 , int * x1 , int * y1 )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetGlyphBox`](../text.lm2#L2253):**

```lm2
text\font\stb\stbtt_GetGlyphBox(input_info input_glyph_index input_x0 input_y0 input_x1 input_y1)
```

**Реализация в заголовке:** [stb_truetype.h:1671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1671) · [Адаптер LMX: text.lm2:2241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2241)

Источник: [stb_truetype.h:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-818) · [Адаптер LMX: text.lm2:2241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2241) · [stb_truetype.h:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-818) · [Адаптер LMX: text.lm2:2241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2241)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:818 (stb: stbtt_GetGlyphBox)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-818) · [Адаптер LMX: text.lm2:2241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2241)


<a id="method-capi_489d9036355a66ef"></a>
## `stbtt_GetGlyphHMetrics`

Получает ограничивающую рамку видимой части глифа в немасштабированных координатах.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `glyph_index` | `int` | Индекс глифа в шрифте. † |
| `advanceWidth` | `@int` | Горизонтальное продвижение после глифа. † |
| `leftSideBearing` | `@int` | Расстояние от начала глифа до левой границы его контура. † |

```c
STBTT_DEF void stbtt_GetGlyphHMetrics ( const stbtt_fontinfo * info , int glyph_index , int * advanceWidth , int * leftSideBearing )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetGlyphHMetrics`](../text.lm2#L2219):**

```lm2
text\font\stb\stbtt_GetGlyphHMetrics(input_info input_glyph_index input_advanceWidth input_leftSideBearing)
```

**Реализация в заголовке:** [stb_truetype.h:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2363) · [Адаптер LMX: text.lm2:2209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2209)

Источник: [stb_truetype.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-813) · [Адаптер LMX: text.lm2:2209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2209) · [stb_truetype.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-815) · [Адаптер LMX: text.lm2:2209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2209)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:815 (stb: stbtt_GetGlyphHMetrics)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-815) · [Адаптер LMX: text.lm2:2209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2209)


<a id="method-capi_c72f68e197285ca7"></a>
## `stbtt_GetGlyphKernAdvance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `glyph1` | `int` | Первый индекс глифа кернинговой пары. † |
| `glyph2` | `int` | Второй индекс глифа кернинговой пары. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetGlyphKernAdvance ( const stbtt_fontinfo * info , int glyph1 , int glyph2 )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetGlyphKernAdvance`](../text.lm2#L2177):**

```lm2
text\font\stb\stbtt_GetGlyphKernAdvance(input_info input_glyph1 input_glyph2)
```

**Реализация в заголовке:** [stb_truetype.h:2694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2694) · [Адаптер LMX: text.lm2:2169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2169)

Источник: [stb_truetype.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-817) · [Адаптер LMX: text.lm2:2169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2169) · [stb_truetype.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-817) · [Адаптер LMX: text.lm2:2169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2169)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:817 (stb: stbtt_GetGlyphKernAdvance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-817) · [Адаптер LMX: text.lm2:2169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2169)


<a id="method-capi_46c1e3194b691975"></a>
## `stbtt_GetGlyphSDF`

освобождает растровое изображение SDF, расположенное ниже

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `scale` | `float` | Масштаб преобразования координат шрифта в пиксели поля расстояний. † |
| `glyph` | `int` | Индекс глифа в шрифте. † |
| `padding` | `int` | Дополнительная граница вокруг поля расстояний глифа. † |
| `onedge_value` | `uchar` | Закодированное значение поля расстояний, соответствующее контуру глифа. † |
| `pixel_dist_scale` | `float` | Изменение закодированного значения SDF на пиксель знакового расстояния. † |
| `width` | `@int` | Место возврата ширины созданного изображения глифа. † |
| `height` | `@int` | Место возврата высоты созданного изображения глифа. † |
| `xoff` | `@int` | Горизонтальное смещение глифа или растрового изображения. † |
| `yoff` | `@int` | Вертикальное смещение глифа или растрового изображения. † |

**Тип результата LMX:** `@uchar`.

```c
STBTT_DEF unsigned char * stbtt_GetGlyphSDF ( const stbtt_fontinfo * info , float scale , int glyph , int padding , unsigned char onedge_value , float pixel_dist_scale , int * width , int * height , int * xoff , int * yoff )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`stbtt_GetGlyphSDF`](../text.lm2#L2001):**

```lm2
text\font\stb\stbtt_GetGlyphSDF(input_info input_scale input_glyph input_padding input_onedge_value input_pixel_dist_scale input_width input_height input_xoff input_yoff)
```

**Реализация в заголовке:** [stb_truetype.h:4692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4692) · [Адаптер LMX: text.lm2:1981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1981)

Источник: [stb_truetype.h:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-963) · [Адаптер LMX: text.lm2:1981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1981) · [stb_truetype.h:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-965) · [Адаптер LMX: text.lm2:1981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1981) · [stb_truetype.h:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-965) · [Адаптер LMX: text.lm2:1981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1981)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:965 (stb: stbtt_GetGlyphSDF)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-965) · [Адаптер LMX: text.lm2:1981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1981)


<a id="method-capi_796693376c813002"></a>
## `stbtt_GetGlyphSVG`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `gl` | `int` | Индекс глифа, для которого запрашивается SVG-документ. † |
| `svg` | `const: @@char` | Место возврата данных SVG-документа глифа. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetGlyphSVG ( const stbtt_fontinfo * info , int gl , const char * * svg )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetGlyphSVG`](../text.lm2#L2054):**

```lm2
text\font\stb\stbtt_GetGlyphSVG(input_info input_gl input_svg)
```

**Реализация в заголовке:** [stb_truetype.h:2807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2807) · [Адаптер LMX: text.lm2:2045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2045)

Источник: [stb_truetype.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-879) · [Адаптер LMX: text.lm2:2045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2045) · [stb_truetype.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-879) · [Адаптер LMX: text.lm2:2045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2045)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:879 (stb: stbtt_GetGlyphSVG)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-879) · [Адаптер LMX: text.lm2:2045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2045)


<a id="method-capi_9a81821d53cfb931"></a>
## `stbtt_GetGlyphShape`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `glyph_index` | `int` | Индекс глифа в шрифте. † |
| `vertices` | `@@stbtt_vertex` | Место возврата массива вершин контура глифа. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetGlyphShape ( const stbtt_fontinfo * info , int glyph_index , stbtt_vertex * * vertices )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetGlyphShape`](../text.lm2#L2267):**

```lm2
text\font\stb\stbtt_GetGlyphShape(input_info input_glyph_index input_vertices)
```

**Реализация в заголовке:** [stb_truetype.h:2355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2355) · [Адаптер LMX: text.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2258)

Источник: [stb_truetype.h:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-863) · [Адаптер LMX: text.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2258) · [stb_truetype.h:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-863) · [Адаптер LMX: text.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2258)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:863 (stb: stbtt_GetGlyphShape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-863) · [Адаптер LMX: text.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2258)


<a id="method-capi_461d6ab56b748f98"></a>
## `stbtt_GetGlyphVMetrics`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `glyph_index` | `int` | Индекс глифа в шрифте. † |
| `advanceHeight` | `@int` | Место возврата вертикального продвижения глифа. † |
| `topSideBearing` | `@int` | Место возврата верхнего бокового поля глифа. † |

```c
STBTT_DEF void stbtt_GetGlyphVMetrics ( const stbtt_fontinfo * info , int glyph_index , int * advanceHeight , int * topSideBearing )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetGlyphVMetrics`](../text.lm2#L2205):**

```lm2
text\font\stb\stbtt_GetGlyphVMetrics(input_info input_glyph_index input_advanceHeight input_topSideBearing)
```

**Реализация в заголовке:** [stb_truetype.h:2375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2375) · [Адаптер LMX: text.lm2:2196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2196)

Источник: [stb_truetype.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-816) · [Адаптер LMX: text.lm2:2196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2196) · [stb_truetype.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-816) · [Адаптер LMX: text.lm2:2196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2196)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:816 (stb: stbtt_GetGlyphVMetrics)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-816) · [Адаптер LMX: text.lm2:2196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2196)


<a id="method-capi_005b33f77b8b2ad4"></a>
## `stbtt_GetKerningTable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `table` | `@stbtt_kerningentry` | Целевой массив записей кернинговых пар шрифта. † |
| `table_length` | `int` | Длина или размер данных, на которые ссылается `table`. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetKerningTable ( const stbtt_fontinfo * info , stbtt_kerningentry * table , int table_length )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetKerningTable`](../text.lm2#L2404):**

```lm2
text\font\stb\stbtt_GetKerningTable(input_info input_table input_table_length)
```

**Реализация в заголовке:** [stb_truetype.h:2396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2396) · [Адаптер LMX: text.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2395)

Источник: [stb_truetype.h:829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-829) · [Адаптер LMX: text.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2395) · [stb_truetype.h:829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-829) · [Адаптер LMX: text.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2395)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:829 (stb: stbtt_GetKerningTable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-829) · [Адаптер LMX: text.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2395)


<a id="method-capi_188da48024c3241a"></a>
## `stbtt_GetKerningTableLength`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetKerningTableLength ( const stbtt_fontinfo * info )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetKerningTableLength`](../text.lm2#L2779):**

```lm2
text\font\stb\stbtt_GetKerningTableLength(input_info)
```

<a id="worked-capi_188da48024c3241a"></a>
**Пример на LMX · `stbtt_GetKerningTableLength`**

Сравним результат `stbtt_GetKerningTableLength` с порогом 16, включая саму границу.

```lm2
int:
    measured := text\font\stb\stbtt_GetKerningTableLength(info)
    atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация в заголовке:** [stb_truetype.h:2381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2381) · [Адаптер LMX: text.lm2:2774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2774)

Источник: [stb_truetype.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-828) · [Адаптер LMX: text.lm2:2774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2774)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:828 (stb: stbtt_GetKerningTableLength)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-828) · [Адаптер LMX: text.lm2:2774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2774)


<a id="method-capi_2b0769f198608214"></a>
## `stbtt_GetNumberOfFonts`

///////////////////////////////////////////////////////////////////////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uchar` | Байты шрифта TrueType/OpenType или коллекции шрифтов. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetNumberOfFonts ( const unsigned char * data )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetNumberOfFonts`](../text.lm2#L1722):**

```lm2
text\font\stb\stbtt_GetNumberOfFonts(input_data)
```

<a id="worked-capi_2b0769f198608214"></a>
**Пример на LMX · `stbtt_GetNumberOfFonts`**

Сравним результат `stbtt_GetNumberOfFonts` с порогом 16, включая саму границу.

```lm2
int: measured := text\font\stb\stbtt_GetNumberOfFonts(data), atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

<details>
<summary>Подробности из документации библиотеки</summary>

FONT LOADING

</details>

**Реализация в заголовке:** [stb_truetype.h:5191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5191) · [Адаптер LMX: text.lm2:1716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1716)

Источник: [stb_truetype.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-695) · [Адаптер LMX: text.lm2:1716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1716) · [stb_truetype.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-701) · [Адаптер LMX: text.lm2:1716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1716) · [stb_truetype.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-701) · [Адаптер LMX: text.lm2:1716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1716)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:701 (stb: stbtt_GetNumberOfFonts)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-701) · [Адаптер LMX: text.lm2:1716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1716)


<a id="method-capi_08a4515e10f25499"></a>
## `stbtt_GetPackedQuad`

Если пропустить != 0, это указывает stb_truetype пропустить любые кодовые точки, для которых нет соответствующего глифа. Если Skip=0, что является значением по умолчанию, то кодовые точки без глифа получают глиф "missing character" шрифта, который по соглашению обычно представляет собой пустое поле.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chardata` | `const: @stbtt_packedchar` | Записи метрик глифов и их размещения в атласе для подготовленных символов. † |
| `pw` | `int` | Ширина растра атласа глифов. † |
| `ph` | `int` | Те же данные, что выше |
| `char_index` | `int` | Character для отображения |
| `xpos` | `@float` | Текущая координата x текстового пера, обновляемая на величину продвижения глифа. † |
| `ypos` | `@float` | Pointers на текущую позицию в пространстве screen pixels |
| `q` | `@stbtt_aligned_quad` | Выход: quad для рисования |
| `align_to_integer` | `int` | Признак выравнивания прямоугольника глифа по целым координатам пикселей. † |

```c
STBTT_DEF void stbtt_GetPackedQuad ( const stbtt_packedchar * chardata , int pw , int ph , int char_index , float * xpos , float * ypos , stbtt_aligned_quad * q , int align_to_integer )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetPackedQuad`](../text.lm2#L2582):**

```lm2
text\font\stb\stbtt_GetPackedQuad(input_chardata input_pw input_ph input_char_index input_xpos input_ypos input_q input_align_to_integer)
```

**Реализация в заголовке:** [stb_truetype.h:4480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4480) · [Адаптер LMX: text.lm2:2563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2563)

Источник: [stb_truetype.h:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-656) · [Адаптер LMX: text.lm2:2563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2563) · [stb_truetype.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-661) · [Адаптер LMX: text.lm2:2563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2563) · [stb_truetype.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-661) · [Адаптер LMX: text.lm2:2563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2563) · [stb_truetype.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-662) · [Адаптер LMX: text.lm2:2563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2563) · [stb_truetype.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-664) · [Адаптер LMX: text.lm2:2563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2563) · [stb_truetype.h:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-663) · [Адаптер LMX: text.lm2:2563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2563)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:661 (stb: stbtt_GetPackedQuad)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-661) · [Адаптер LMX: text.lm2:2563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2563)


<a id="method-capi_e8233bff2977512d"></a>
## `stbtt_GetScaledFontVMetrics`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fontdata` | `const: @uchar` | Байты шрифта TrueType/OpenType или коллекции шрифтов. † |
| `index` | `int` | Индекс шрифта во входной коллекции шрифтов. † |
| `size` | `float` | Запрошенный размер шрифта для масштабирования вертикальных метрик. † |
| `ascent` | `@float` | Метрика высоты шрифта над базовой линией. † |
| `descent` | `@float` | Метрика глубины шрифта под базовой линией. † |
| `lineGap` | `@float` | Метрика дополнительного межстрочного интервала шрифта. † |

```c
STBTT_DEF void stbtt_GetScaledFontVMetrics ( const unsigned char * fontdata , int index , float size , float * ascent , float * descent , float * lineGap )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetScaledFontVMetrics`](../text.lm2#L1789):**

```lm2
text\font\stb\stbtt_GetScaledFontVMetrics(input_fontdata input_index input_size input_ascent input_descent input_lineGap)
```

**Реализация в заголовке:** [stb_truetype.h:4467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4467) · [Адаптер LMX: text.lm2:1777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1777)

Источник: [stb_truetype.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-568) · [Адаптер LMX: text.lm2:1777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1777) · [stb_truetype.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-568) · [Адаптер LMX: text.lm2:1777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1777)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:568 (stb: stbtt_GetScaledFontVMetrics)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-568) · [Адаптер LMX: text.lm2:1777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1777)


<a id="method-capi_064eb1312e950004"></a>
## `stbtt_InitFont`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `data` | `const: @uchar` | Байты шрифта TrueType/OpenType или коллекции шрифтов. † |
| `offset` | `int` | Смещение выбранного шрифта в байтах внутри данных шрифтов. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_InitFont ( stbtt_fontinfo * info , const unsigned char * data , int offset )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_InitFont`](../text.lm2#L2623):**

```lm2
text\font\stb\stbtt_InitFont(input_info input_data input_offset)
```

**Реализация в заголовке:** [stb_truetype.h:5196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5196) · [Адаптер LMX: text.lm2:2614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2614)

Источник: [stb_truetype.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-737) · [Адаптер LMX: text.lm2:2614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2614) · [stb_truetype.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-737) · [Адаптер LMX: text.lm2:2614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2614)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:737 (stb: stbtt_InitFont)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-737) · [Адаптер LMX: text.lm2:2614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2614)


<a id="method-capi_734526c0ee35157a"></a>
## `stbtt_IsGlyphEmpty`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `glyph_index` | `int` | Индекс глифа в шрифте. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_IsGlyphEmpty ( const stbtt_fontinfo * info , int glyph_index )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_IsGlyphEmpty`](../text.lm2#L2025):**

```lm2
text\font\stb\stbtt_IsGlyphEmpty(input_info input_glyph_index)
```

**Реализация в заголовке:** [stb_truetype.h:1692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1692) · [Адаптер LMX: text.lm2:2018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2018)

Источник: [stb_truetype.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-859) · [Адаптер LMX: text.lm2:2018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2018)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:859 (stb: stbtt_IsGlyphEmpty)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-859) · [Адаптер LMX: text.lm2:2018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2018)


<a id="method-capi_63faa20bd83e533c"></a>
## `stbtt_MakeCodepointBitmap`

то же, что stbtt_GetCodepointBitmap, но для персонажа можно указать субпиксельный сдвиг

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `output` | `@uchar` | Целевой растр покрытия глифа. † |
| `out_w` | `int` | Ширина целевого растра глифа. † |
| `out_h` | `int` | Высота целевого растра глифа. † |
| `out_stride` | `int` | Расстояние в байтах между строками целевого растра глифа. † |
| `scale_x` | `float` | Горизонтальный масштаб геометрии глифа. † |
| `scale_y` | `float` | Вертикальный масштаб геометрии глифа. † |
| `codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |

```c
STBTT_DEF void stbtt_MakeCodepointBitmap ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , int codepoint )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_MakeCodepointBitmap`](../text.lm2#L2539):**

```lm2
text\font\stb\stbtt_MakeCodepointBitmap(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_codepoint)
```

**Реализация в заголовке:** [stb_truetype.h:3917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3917) · [Адаптер LMX: text.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2523)

Источник: [stb_truetype.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-901) · [Адаптер LMX: text.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2523) · [stb_truetype.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-904) · [Адаптер LMX: text.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2523) · [stb_truetype.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-904) · [Адаптер LMX: text.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2523)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:904 (stb: stbtt_MakeCodepointBitmap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-904) · [Адаптер LMX: text.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2523)


<a id="method-capi_680ed38b98edbeed"></a>
## `stbtt_MakeCodepointBitmapSubpixel`

то же самое, что stbtt_GetCodepointBitmap, но вы передаете в storage растровое изображение в виде 'output', с интервалом между строками 'out_stride' byte. растровое изображение обрезается до out_w/out_h bytes. Вызовите stbtt_GetCodepointBitmapBox, чтобы сначала получить информацию о ширине, высоте и расположении.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `output` | `@uchar` | Место для результата операции. † |
| `out_w` | `int` | Ширина целевого растра глифа. † |
| `out_h` | `int` | Высота целевого растра глифа. † |
| `out_stride` | `int` | Расстояние в байтах между строками целевого растра глифа. † |
| `scale_x` | `float` | Горизонтальный масштаб геометрии глифа. † |
| `scale_y` | `float` | Вертикальный масштаб геометрии глифа. † |
| `shift_x` | `float` | Горизонтальное смещение глифа или растрового изображения. † |
| `shift_y` | `float` | Вертикальное смещение глифа или растрового изображения. † |
| `codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |

```c
STBTT_DEF void stbtt_MakeCodepointBitmapSubpixel ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , float shift_x , float shift_y , int codepoint )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_MakeCodepointBitmapSubpixel`](../text.lm2#L2497):**

```lm2
text\font\stb\stbtt_MakeCodepointBitmapSubpixel(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_codepoint)
```

**Реализация в заголовке:** [stb_truetype.h:3907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3907) · [Адаптер LMX: text.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2477)

Источник: [stb_truetype.h:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-905) · [Адаптер LMX: text.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2477) · [stb_truetype.h:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-910) · [Адаптер LMX: text.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2477) · [stb_truetype.h:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-910) · [Адаптер LMX: text.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2477)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:910 (stb: stbtt_MakeCodepointBitmapSubpixel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-910) · [Адаптер LMX: text.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2477)


<a id="method-capi_a0a81f19afa31936"></a>
## `stbtt_MakeCodepointBitmapSubpixelPrefilter`

то же, что stbtt_MakeCodepointBitmap, но для персонажа можно указать субпиксельный сдвиг

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `output` | `@uchar` | Место для результата операции. † |
| `out_w` | `int` | Ширина целевого растра глифа. † |
| `out_h` | `int` | Высота целевого растра глифа. † |
| `out_stride` | `int` | Расстояние в байтах между строками целевого растра глифа. † |
| `scale_x` | `float` | Горизонтальный масштаб геометрии глифа. † |
| `scale_y` | `float` | Вертикальный масштаб геометрии глифа. † |
| `shift_x` | `float` | Горизонтальное смещение глифа или растрового изображения. † |
| `shift_y` | `float` | Вертикальное смещение глифа или растрового изображения. † |
| `oversample_x` | `int` | Коэффициент горизонтальной избыточной дискретизации при растеризации глифов. † |
| `oversample_y` | `int` | Коэффициент вертикальной избыточной дискретизации при растеризации глифов. † |
| `sub_x` | `@float` | Место возврата горизонтального субпиксельного смещения после предварительной фильтрации. † |
| `sub_y` | `@float` | Место возврата вертикального субпиксельного смещения после предварительной фильтрации. † |
| `codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |

```c
STBTT_DEF void stbtt_MakeCodepointBitmapSubpixelPrefilter ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , float shift_x , float shift_y , int oversample_x , int oversample_y , float * sub_x , float * sub_y , int codepoint )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_MakeCodepointBitmapSubpixelPrefilter`](../text.lm2#L2472):**

```lm2
text\font\stb\stbtt_MakeCodepointBitmapSubpixelPrefilter(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_oversample_x input_oversample_y input_sub_x input_sub_y input_codepoint)
```

**Реализация в заголовке:** [stb_truetype.h:3902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3902) · [Адаптер LMX: text.lm2:2448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2448)

Источник: [stb_truetype.h:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-911) · [Адаптер LMX: text.lm2:2448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2448) · [stb_truetype.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-914) · [Адаптер LMX: text.lm2:2448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2448) · [stb_truetype.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-914) · [Адаптер LMX: text.lm2:2448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2448)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:914 (stb: stbtt_MakeCodepointBitmapSubpixelPrefilter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-914) · [Адаптер LMX: text.lm2:2448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2448)


<a id="method-capi_031a6f26cb84b557"></a>
## `stbtt_MakeGlyphBitmap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `output` | `@uchar` | Целевой растр покрытия глифа. † |
| `out_w` | `int` | Ширина целевого растра глифа. † |
| `out_h` | `int` | Высота целевого растра глифа. † |
| `out_stride` | `int` | Расстояние в байтах между строками целевого растра глифа. † |
| `scale_x` | `float` | Горизонтальный масштаб геометрии глифа. † |
| `scale_y` | `float` | Вертикальный масштаб геометрии глифа. † |
| `glyph` | `int` | Индекс глифа в шрифте. † |

```c
STBTT_DEF void stbtt_MakeGlyphBitmap ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , int glyph )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_MakeGlyphBitmap`](../text.lm2#L2558):**

```lm2
text\font\stb\stbtt_MakeGlyphBitmap(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_glyph)
```

**Реализация в заголовке:** [stb_truetype.h:3892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3892) · [Адаптер LMX: text.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2543)

Источник: [stb_truetype.h:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-933) · [Адаптер LMX: text.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2543) · [stb_truetype.h:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-933) · [Адаптер LMX: text.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2543)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:933 (stb: stbtt_MakeGlyphBitmap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-933) · [Адаптер LMX: text.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2543)


<a id="method-capi_a52be9f9ed95f5f4"></a>
## `stbtt_MakeGlyphBitmapSubpixel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `output` | `@uchar` | Место для результата операции. † |
| `out_w` | `int` | Ширина целевого растра глифа. † |
| `out_h` | `int` | Высота целевого растра глифа. † |
| `out_stride` | `int` | Расстояние в байтах между строками целевого растра глифа. † |
| `scale_x` | `float` | Горизонтальный масштаб геометрии глифа. † |
| `scale_y` | `float` | Вертикальный масштаб геометрии глифа. † |
| `shift_x` | `float` | Горизонтальное смещение глифа или растрового изображения. † |
| `shift_y` | `float` | Вертикальное смещение глифа или растрового изображения. † |
| `glyph` | `int` | Индекс глифа в шрифте. † |

```c
STBTT_DEF void stbtt_MakeGlyphBitmapSubpixel ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , float shift_x , float shift_y , int glyph )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_MakeGlyphBitmapSubpixel`](../text.lm2#L2518):**

```lm2
text\font\stb\stbtt_MakeGlyphBitmapSubpixel(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_glyph)
```

**Реализация в заголовке:** [stb_truetype.h:3873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3873) · [Адаптер LMX: text.lm2:2501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2501)

Источник: [stb_truetype.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-934) · [Адаптер LMX: text.lm2:2501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2501) · [stb_truetype.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-934) · [Адаптер LMX: text.lm2:2501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2501)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:934 (stb: stbtt_MakeGlyphBitmapSubpixel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-934) · [Адаптер LMX: text.lm2:2501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2501)


<a id="method-capi_c082555542385f1f"></a>
## `stbtt_MakeGlyphBitmapSubpixelPrefilter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `output` | `@uchar` | Место для результата операции. † |
| `out_w` | `int` | Ширина целевого растра глифа. † |
| `out_h` | `int` | Высота целевого растра глифа. † |
| `out_stride` | `int` | Расстояние в байтах между строками целевого растра глифа. † |
| `scale_x` | `float` | Горизонтальный масштаб геометрии глифа. † |
| `scale_y` | `float` | Вертикальный масштаб геометрии глифа. † |
| `shift_x` | `float` | Горизонтальное смещение глифа или растрового изображения. † |
| `shift_y` | `float` | Вертикальное смещение глифа или растрового изображения. † |
| `oversample_x` | `int` | Коэффициент горизонтальной избыточной дискретизации при растеризации глифов. † |
| `oversample_y` | `int` | Коэффициент вертикальной избыточной дискретизации при растеризации глифов. † |
| `sub_x` | `@float` | Место возврата горизонтального субпиксельного смещения после предварительной фильтрации. † |
| `sub_y` | `@float` | Место возврата вертикального субпиксельного смещения после предварительной фильтрации. † |
| `glyph` | `int` | Индекс глифа в шрифте. † |

```c
STBTT_DEF void stbtt_MakeGlyphBitmapSubpixelPrefilter ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , float shift_x , float shift_y , int oversample_x , int oversample_y , float * sub_x , float * sub_y , int glyph )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_MakeGlyphBitmapSubpixelPrefilter`](../text.lm2#L2444):**

```lm2
text\font\stb\stbtt_MakeGlyphBitmapSubpixelPrefilter(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_oversample_x input_oversample_y input_sub_x input_sub_y input_glyph)
```

**Реализация в заголовке:** [stb_truetype.h:4299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4299) · [Адаптер LMX: text.lm2:2421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2421)

Источник: [stb_truetype.h:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-935) · [Адаптер LMX: text.lm2:2421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2421) · [stb_truetype.h:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-935) · [Адаптер LMX: text.lm2:2421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2421)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:935 (stb: stbtt_MakeGlyphBitmapSubpixelPrefilter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-935) · [Адаптер LMX: text.lm2:2421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2421)


<a id="method-capi_fe01a7618666fb74"></a>
## `stbtt_PackBegin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Контекст размещения глифов в атласе. † |
| `pixels` | `@uchar` | Целевой растр оттенков серого для атласа шрифта. † |
| `width` | `int` | Размер атласа шрифта по ширине в пикселях. † |
| `height` | `int` | Размер атласа шрифта по высоте в пикселях. † |
| `stride_in_bytes` | `int` | Расстояние в байтах между соседними строками атласа шрифта. † |
| `padding` | `int` | Отступ, вставляемый между упакованными прямоугольниками глифов. † |
| `alloc_context` | `@` | Пользовательский контекст функций выделения памяти упаковщика шрифта. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_PackBegin ( stbtt_pack_context * spc , unsigned char * pixels , int width , int height , int stride_in_bytes , int padding , void * alloc_context )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_PackBegin`](../text.lm2#L2736):**

```lm2
text\font\stb\stbtt_PackBegin(input_spc input_pixels input_width input_height input_stride_in_bytes input_padding input_alloc_context)
```

**Реализация в заголовке:** [stb_truetype.h:4072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4072) · [Адаптер LMX: text.lm2:2722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2722)

Источник: [stb_truetype.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-592) · [Адаптер LMX: text.lm2:2722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2722) · [stb_truetype.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-592) · [Адаптер LMX: text.lm2:2722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2722)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:592 (stb: stbtt_PackBegin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-592) · [Адаптер LMX: text.lm2:2722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2722)


<a id="method-capi_f5a045ed7289a027"></a>
## `stbtt_PackEnd`

Инициализирует context упаковки, хранящийся в переданном stbtt_pack_context. Будущие вызовы, использующие этот context, будут упаковывать символы в переданное здесь растровое изображение: растровое изображение канала 1, имеющее ширину * высоту. stride_in_bytes — это расстояние от одной строки до другой (или 0, что означает, что они плотно прилегают друг к другу). "padding" — это величина заполнения между каждым символом (обычно вам нужен '1' для растровых изображений, которые вы будете использовать в качестве texture с билинейной фильтрацией).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Контекст размещения глифов в атласе. † |

```c
STBTT_DEF void stbtt_PackEnd ( stbtt_pack_context * spc )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_PackEnd`](../text.lm2#L2792):**

```lm2
text\font\stb\stbtt_PackEnd(input_spc)
```

<a id="worked-capi_f5a045ed7289a027"></a>
**Пример на LMX · `stbtt_PackEnd`**

Посчитаем вызовы `stbtt_PackEnd` при обработке очередного элемента.

```lm2
if: hasItem
    text\font\stb\stbtt_PackEnd(spc)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает 0 в случае неудачи и 1 в случае успеха.

</details>

**Реализация в заголовке:** [stb_truetype.h:4104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4104) · [Адаптер LMX: text.lm2:2784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2784)

Источник: [stb_truetype.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-593) · [Адаптер LMX: text.lm2:2784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2784) · [stb_truetype.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-603) · [Адаптер LMX: text.lm2:2784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2784)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:603 (stb: stbtt_PackEnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-603) · [Адаптер LMX: text.lm2:2784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2784)


<a id="method-capi_c040ced8deb7e132"></a>
## `stbtt_PackFontRange`

Очищает context упаковки и освобождает всю memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Контекст размещения глифов в атласе. † |
| `fontdata` | `const: @uchar` | Байты шрифта TrueType/OpenType или коллекции шрифтов. † |
| `font_index` | `int` | Индекс шрифта в коллекции шрифтов. † |
| `font_size` | `float` | Запрошенный размер шрифта в интерпретации API упаковки шрифтов. † |
| `first_unicode_char_in_range` | `int` | Кодовая точка Unicode первого символа диапазона. † |
| `num_chars_in_range` | `int` | Количество символов Unicode в упаковываемом диапазоне. † |
| `chardata_for_range` | `@stbtt_packedchar` | Записи метрик глифов и их размещения в атласе для подготовленных символов. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_PackFontRange ( stbtt_pack_context * spc , const unsigned char * fontdata , int font_index , float font_size , int first_unicode_char_in_range , int num_chars_in_range , stbtt_packedchar * chardata_for_range )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_PackFontRange`](../text.lm2#L2646):**

```lm2
text\font\stb\stbtt_PackFontRange(input_spc input_fontdata input_font_index input_font_size input_first_unicode_char_in_range input_num_chars_in_range input_chardata_for_range)
```

**Реализация в заголовке:** [stb_truetype.h:4455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4455) · [Адаптер LMX: text.lm2:2628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2628)

Источник: [stb_truetype.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-604) · [Адаптер LMX: text.lm2:2628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2628) · [stb_truetype.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-608) · [Адаптер LMX: text.lm2:2628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2628) · [stb_truetype.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-608) · [Адаптер LMX: text.lm2:2628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2628)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:608 (stb: stbtt_PackFontRange)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-608) · [Адаптер LMX: text.lm2:2628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2628)


<a id="method-capi_953f8a6f064acbd9"></a>
## `stbtt_PackFontRanges`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Контекст размещения глифов в атласе. † |
| `fontdata` | `const: @uchar` | Байты шрифта TrueType/OpenType или коллекции шрифтов. † |
| `font_index` | `int` | Индекс шрифта в коллекции шрифтов. † |
| `ranges` | `@stbtt_pack_range` | Диапазоны символов и настройки упаковки шрифта для каждого диапазона. † |
| `num_ranges` | `int` | Количество элементов `ranges`. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_PackFontRanges ( stbtt_pack_context * spc , const unsigned char * fontdata , int font_index , stbtt_pack_range * ranges , int num_ranges )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_PackFontRanges`](../text.lm2#L2664):**

```lm2
text\font\stb\stbtt_PackFontRanges(input_spc input_fontdata input_font_index input_ranges input_num_ranges)
```

**Реализация в заголовке:** [stb_truetype.h:4419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4419) · [Адаптер LMX: text.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2651)

Источник: [stb_truetype.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-633) · [Адаптер LMX: text.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2651) · [stb_truetype.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-633) · [Адаптер LMX: text.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2651)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:633 (stb: stbtt_PackFontRanges)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-633) · [Адаптер LMX: text.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2651)


<a id="method-capi_f1aabfbcccd96c88"></a>
## `stbtt_PackFontRangesGatherRects`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Контекст размещения глифов в атласе. † |
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `ranges` | `@stbtt_pack_range` | Диапазоны символов и настройки упаковки шрифта для каждого диапазона. † |
| `num_ranges` | `int` | Количество элементов `ranges`. † |
| `rects` | `@stbrp_rect` | Прямоугольники глифов, используемые при упаковке атласа шрифта. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_PackFontRangesGatherRects ( stbtt_pack_context * spc , const stbtt_fontinfo * info , stbtt_pack_range * ranges , int num_ranges , stbrp_rect * rects )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_PackFontRangesGatherRects`](../text.lm2#L2695):**

```lm2
text\font\stb\stbtt_PackFontRangesGatherRects(input_spc input_info input_ranges input_num_ranges input_rects)
```

**Реализация в заголовке:** [stb_truetype.h:4264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4264) · [Адаптер LMX: text.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2682)

Источник: [stb_truetype.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-667) · [Адаптер LMX: text.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2682) · [stb_truetype.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-667) · [Адаптер LMX: text.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2682)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:667 (stb: stbtt_PackFontRangesGatherRects)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-667) · [Адаптер LMX: text.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2682)


<a id="method-capi_8280e185506b6a15"></a>
## `stbtt_PackFontRangesPackRects`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Контекст размещения глифов в атласе. † |
| `rects` | `@stbrp_rect` | Прямоугольники глифов, используемые при упаковке атласа шрифта. † |
| `num_rects` | `int` | Количество элементов `rects`. † |

```c
STBTT_DEF void stbtt_PackFontRangesPackRects ( stbtt_pack_context * spc , stbrp_rect * rects , int num_rects )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_PackFontRangesPackRects`](../text.lm2#L2717):**

```lm2
text\font\stb\stbtt_PackFontRangesPackRects(input_spc input_rects input_num_rects)
```

**Реализация в заголовке:** [stb_truetype.h:4414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4414) · [Адаптер LMX: text.lm2:2709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2709)

Источник: [stb_truetype.h:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-668) · [Адаптер LMX: text.lm2:2709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2709) · [stb_truetype.h:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-668) · [Адаптер LMX: text.lm2:2709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2709)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:668 (stb: stbtt_PackFontRangesPackRects)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-668) · [Адаптер LMX: text.lm2:2709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2709)


<a id="method-capi_e594ce634eeed8a3"></a>
## `stbtt_PackFontRangesRenderIntoRects`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Контекст размещения глифов в атласе. † |
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `ranges` | `@stbtt_pack_range` | Диапазоны символов и настройки упаковки шрифта для каждого диапазона. † |
| `num_ranges` | `int` | Количество элементов `ranges`. † |
| `rects` | `@stbrp_rect` | Прямоугольники глифов, используемые при упаковке атласа шрифта. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_PackFontRangesRenderIntoRects ( stbtt_pack_context * spc , const stbtt_fontinfo * info , stbtt_pack_range * ranges , int num_ranges , stbrp_rect * rects )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_PackFontRangesRenderIntoRects`](../text.lm2#L2704):**

```lm2
text\font\stb\stbtt_PackFontRangesRenderIntoRects(input_spc input_info input_ranges input_num_ranges input_rects)
```

**Реализация в заголовке:** [stb_truetype.h:4323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4323) · [Адаптер LMX: text.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2682)

Источник: [stb_truetype.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-669) · [Адаптер LMX: text.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2682) · [stb_truetype.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-669) · [Адаптер LMX: text.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2682)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:669 (stb: stbtt_PackFontRangesRenderIntoRects)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-669) · [Адаптер LMX: text.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2682)


<a id="method-capi_cf3483946d7657a4"></a>
## `stbtt_PackSetOversampling`

Создает растровые изображения символов из нескольких диапазонов символов, хранящихся в диапазонах. Обычно это создает более упакованное растровое изображение, чем несколько вызовов stbtt_PackFontRange. Обратите внимание, что вы можете вызывать это несколько раз в пределах одного PackBegin/PackEnd.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Контекст размещения глифов в атласе. † |
| `h_oversample` | `uint` | Коэффициент горизонтальной избыточной дискретизации при растеризации глифов. † |
| `v_oversample` | `uint` | Коэффициент вертикальной избыточной дискретизации при растеризации глифов. † |

```c
STBTT_DEF void stbtt_PackSetOversampling ( stbtt_pack_context * spc , unsigned int h_oversample , unsigned int v_oversample )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_PackSetOversampling`](../text.lm2#L2751):**

```lm2
text\font\stb\stbtt_PackSetOversampling(input_spc input_h_oversample input_v_oversample)
```

**Реализация в заголовке:** [stb_truetype.h:4110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4110) · [Адаптер LMX: text.lm2:2741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2741)

Источник: [stb_truetype.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-634) · [Адаптер LMX: text.lm2:2741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2741) · [stb_truetype.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-639) · [Адаптер LMX: text.lm2:2741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2741) · [stb_truetype.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-639) · [Адаптер LMX: text.lm2:2741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2741)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:639 (stb: stbtt_PackSetOversampling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-639) · [Адаптер LMX: text.lm2:2741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2741)


<a id="method-capi_ee76426260126798"></a>
## `stbtt_PackSetSkipMissingCodepoints`

Передискретизация шрифта повышает качество за счет более качественного позиционирования субпикселей и особенно ценна при меньших размерах текста.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Контекст размещения глифов в атласе. † |
| `skip` | `int` | Признак пропуска отсутствующих кодовых точек при упаковке шрифта. † |

```c
STBTT_DEF void stbtt_PackSetSkipMissingCodepoints ( stbtt_pack_context * spc , int skip )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_PackSetSkipMissingCodepoints`](../text.lm2#L2677):**

```lm2
text\font\stb\stbtt_PackSetSkipMissingCodepoints(input_spc input_skip)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function устанавливает величину передискретизации для всех последующих вызовов stbtt_PackFontRange(s) или stbtt_PackFontRangesGatherRects для данного context пакета. Значение по умолчанию (без передискретизации) достигается с помощью h_oversample=1
 и v_oversample=1. . Общее количество необходимых пикселей h_oversample*v_oversample  больше, чем значение по умолчанию; например, передискретизация 2x2 требует в 4 раза больше памяти, чем 1x1. Для достижения наилучших результатов визуализируйте texture с передискретизацией с помощью билинейной фильтрации. Посмотрите файл readme в stb/tests/oversample для получения информации о шрифтах с избыточной выборкой.

Для использования с PackFontRangesGather и т. д. необходимо установить его перед вызовом PackFontRangesGatherRects.

</details>

**Реализация в заголовке:** [stb_truetype.h:4120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4120) · [Адаптер LMX: text.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2669)

Источник: [stb_truetype.h:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-640) · [Адаптер LMX: text.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2669) · [stb_truetype.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-655) · [Адаптер LMX: text.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2669) · [stb_truetype.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-655) · [Адаптер LMX: text.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2669)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:655 (stb: stbtt_PackSetSkipMissingCodepoints)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-655) · [Адаптер LMX: text.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2669)


<a id="method-capi_fb7dd1bb3b3e8b53"></a>
## `stbtt_Rasterize`

растрировать фигуру с помощью квадратичного Безье в растровое изображение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@stbtt__bitmap` | 1-channel bitmap для рисования |
| `flatness_in_pixels` | `float` | Допустимая ошибка curve в pixels |
| `vertices` | `@stbtt_vertex` | Array vertices, определяющих shape |
| `num_verts` | `int` | Число vertices в указанном выше array |
| `scale_x` | `float` | Горизонтальный масштаб геометрии глифа. † |
| `scale_y` | `float` | Scale, применяемый к входным vertices |
| `shift_x` | `float` | Горизонтальное смещение глифа или растрового изображения. † |
| `shift_y` | `float` | Перенос, применяемый к входным vertices |
| `x_off` | `int` | Горизонтальное смещение растеризуемых координат глифа. † |
| `y_off` | `int` | Дополнительный перенос, применяемый к входу |
| `invert` | `int` | При ненулевом значении shape отражается по вертикали |
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
STBTT_DEF void stbtt_Rasterize ( stbtt__bitmap * result , float flatness_in_pixels , stbtt_vertex * vertices , int num_verts , float scale_x , float scale_y , float shift_x , float shift_y , int x_off , int y_off , int invert , void * userdata )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_Rasterize`](../text.lm2#L2609):**

```lm2
text\font\stb\stbtt_Rasterize(input_result input_flatness_in_pixels input_vertices input_num_verts input_scale_x input_scale_y input_shift_x input_shift_y input_x_off input_y_off input_invert input_userdata)
```

**Реализация в заголовке:** [stb_truetype.h:3810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3810) · [Адаптер LMX: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2587)

Источник: [stb_truetype.h:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-947) · [Адаптер LMX: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2587) · [stb_truetype.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-948) · [Адаптер LMX: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2587) · [stb_truetype.h:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-949) · [Адаптер LMX: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2587) · [stb_truetype.h:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-955) · [Адаптер LMX: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2587) · [stb_truetype.h:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-951) · [Адаптер LMX: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2587) · [stb_truetype.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-948) · [Адаптер LMX: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2587) · [stb_truetype.h:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-952) · [Адаптер LMX: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2587) · [stb_truetype.h:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-953) · [Адаптер LMX: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2587) · [stb_truetype.h:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-950) · [Адаптер LMX: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2587) · [stb_truetype.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-954) · [Адаптер LMX: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2587)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:948 (stb: stbtt_Rasterize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-948) · [Адаптер LMX: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2587)


<a id="method-capi_24bd89dac92d4325"></a>
## `stbtt_ScaleForMappingEmToPixels`

вычисляет коэффициент масштабирования для создания шрифта шириной 'pixels'. Ширина измеряется как расстояние от левого подшипника до правого подшипника.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `pixels` | `float` | Размер квадрата em шрифта в пикселях. † |

**Тип результата LMX:** `float`.

```c
STBTT_DEF float stbtt_ScaleForMappingEmToPixels ( const stbtt_fontinfo * info , float pixels )
```

**Нативный результат:** `float`.

**Форма вызова [`stbtt_ScaleForMappingEmToPixels`](../text.lm2#L1847):**

```lm2
text\font\stb\stbtt_ScaleForMappingEmToPixels(input_info input_pixels)
```

**Реализация в заголовке:** [stb_truetype.h:2779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2779) · [Адаптер LMX: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)

Источник: [stb_truetype.h:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-771) · [Адаптер LMX: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838) · [stb_truetype.h:774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-774) · [Адаптер LMX: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838) · [stb_truetype.h:774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-774) · [Адаптер LMX: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:774 (stb: stbtt_ScaleForMappingEmToPixels)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-774) · [Адаптер LMX: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)


<a id="method-capi_949ec7b55761d7bc"></a>
## `stbtt_ScaleForPixelHeight`

Если вы собираетесь выполнить несколько операций над одним и тем же символом и хотите ускорить процесс, вызовите эту function с символом, который собираетесь обрабатывать, а затем используйте function на основе глифов вместо function на основе кодовых точек. Возвращает 0, если код символа не определен в шрифте.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `pixels` | `float` | Запрошенная высота шрифта в пикселях. † |

**Тип результата LMX:** `float`.

```c
STBTT_DEF float stbtt_ScaleForPixelHeight ( const stbtt_fontinfo * info , float pixels )
```

**Нативный результат:** `float`.

**Форма вызова [`stbtt_ScaleForPixelHeight`](../text.lm2#L1856):**

```lm2
text\font\stb\stbtt_ScaleForPixelHeight(input_info input_pixels)
```

<details>
<summary>Подробности из документации библиотеки</summary>

///////////////////////////////////////////////////////////////////////////

CHARACTER PROPERTIES

</details>

**Реализация в заголовке:** [stb_truetype.h:2767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2767) · [Адаптер LMX: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)

Источник: [stb_truetype.h:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-750) · [Адаптер LMX: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838) · [stb_truetype.h:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-762) · [Адаптер LMX: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838) · [stb_truetype.h:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-762) · [Адаптер LMX: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:762 (stb: stbtt_ScaleForPixelHeight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-762) · [Адаптер LMX: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)


<a id="method-capi_424663d9156b1df2"></a>
## `stbtt_ScaleForPixelWidth`

вычисляет коэффициент масштабирования для создания шрифта, высота "height" которого равна 'pixels'. Высота измеряется как расстояние от самого высокого верха до самого нижнего спускового устройства; другими словами, это эквивалентно вызову stbtt_GetFontVMetrics и вычислению: масштаб = пикселей / (подъем - спуск), поэтому, если вы предпочитаете измерять высоту только по подъему, используйте аналогичный расчет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `pixels` | `float` | Запрошенная ширина шрифта в пикселях. † |

**Тип результата LMX:** `float`.

```c
STBTT_DEF float stbtt_ScaleForPixelWidth ( const stbtt_fontinfo * info , float pixels )
```

**Нативный результат:** `float`.

**Форма вызова [`stbtt_ScaleForPixelWidth`](../text.lm2#L1866):**

```lm2
text\font\stb\stbtt_ScaleForPixelWidth(input_info input_pixels)
```

**Реализация в заголовке:** [stb_truetype.h:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2773) · [Адаптер LMX: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)

Источник: [stb_truetype.h:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-763) · [Адаптер LMX: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838) · [stb_truetype.h:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-770) · [Адаптер LMX: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838) · [stb_truetype.h:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-770) · [Адаптер LMX: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:770 (stb: stbtt_ScaleForPixelWidth)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-770) · [Адаптер LMX: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)


<a id="method-capi_cb83e165e06122e7"></a>
## `stbvox_get_bounds`

Устанавливает глобальные координаты для этого фрагмента, например, (0,0,0) относительные координаты будут в (x,y,z) в глобальных координатах.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |
| `bounds` | `@[][3]float` | Массив результата для ограничивающего параллелепипеда воксельной сетки. † |

**Тип результата LMX:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_get_bounds ( stbvox_mesh_maker * mm , float bounds [ 2 ] [ 3 ] )
```

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_get_bounds`](../image.lm2#L77808):**

```lm2
image\stb\stbvox_get_bounds(input_mm input_bounds)
```

<a id="worked-capi_cb83e165e06122e7"></a>
**Пример на LMX · `stbvox_get_bounds`**

Посчитаем вызовы `stbvox_get_bounds` при обработке очередного элемента.

```lm2
if: hasItem
    image\stb\stbvox_get_bounds(mm bounds)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [stb_voxel_render.h:3619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3619) · [Адаптер LMX: image.lm2:77799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77799)

Источник: [stb_voxel_render.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-481) · [Адаптер LMX: image.lm2:77799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77799) · [stb_voxel_render.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-484) · [Адаптер LMX: image.lm2:77799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77799) · [stb_voxel_render.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-484) · [Адаптер LMX: image.lm2:77799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77799)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_c23a3aa620f90f15"></a>
## `stbvox_get_buffer_count`

Вызовите это, чтобы установить buffer, в который stbvox будет записывать созданную им сетку. Он может строить более одной сетки параллельно (отличается parameter 'mesh'), и каждая сетка может состоять из более чем одного buffer (отличается parameter 'slot').

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |

**Тип результата LMX:** `STBVXDEC_int`.

```c
STBVXDEC int stbvox_get_buffer_count ( stbvox_mesh_maker * mm )
```

**Нативный результат:** `STBVXDEC int`.

**Форма вызова [`stbvox_get_buffer_count`](../image.lm2#L78231):**

```lm2
image\stb\stbvox_get_buffer_count(input_mm)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Несколько сеток находятся под вашим контролем; используйте входную переменную 'selector', чтобы выбрать, в какую сетку будут записываться vertex каждого вокселя.
Например, вы можете использовать это для создания отдельных сеток для непрозрачных и прозрачных данных.

Вы можете узнать количество слотов, позвонив по номеру stbvox_get_buffer_count, как описано ниже. Значение buffer для каждого слота зависит от STBVOX_CONFIG_MODE.

В режиме 0 и режиме 20 имеется только один слот. Данные сетки для этого слота представляют собой два чередующихся атрибута vertex: attr_vertex, один 32-bit uint, и attr_face, одиночный 32-bit uint.

В режиме 1 и режиме 21 имеется два слота. Первый buffer должен быть в четыре раза больше второго buffer. Первый buffer содержит один атрибут vertex: 'attr_vertex', один 32-bit uint.
Второй buffer содержит данные buffer texture (array битовых единиц 32), доступ к которым будет осуществляться через сэмплер, идентифицируемый STBVOX_UNIFORM_face_data.

</details>

**Реализация в заголовке:** [stb_voxel_render.h:3532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3532) · [Адаптер LMX: image.lm2:78223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78223)

Источник: [stb_voxel_render.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-364) · [Адаптер LMX: image.lm2:78223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78223) · [stb_voxel_render.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-388) · [Адаптер LMX: image.lm2:78223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78223)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_cad5b81aac518059"></a>
## `stbvox_get_buffer_size_per_quad`

Возвращает количество buffer, необходимых для каждой сетки, как описано выше.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |
| `slot` | `int` | Слот буфера вершин выбранной сетки. † |

**Тип результата LMX:** `STBVXDEC_int`.

```c
STBVXDEC int stbvox_get_buffer_size_per_quad ( stbvox_mesh_maker * mm , int slot )
```

**Нативный результат:** `STBVXDEC int`.

**Форма вызова [`stbvox_get_buffer_size_per_quad`](../image.lm2#L77866):**

```lm2
image\stb\stbvox_get_buffer_size_per_quad(input_mm input_slot)
```

<a id="worked-capi_cad5b81aac518059"></a>
**Пример на LMX · `stbvox_get_buffer_size_per_quad`**

Соберём входные данные для `stbvox_get_buffer_size_per_quad` в одном описании метода.

```lm2
ReadStbvoxGetBufferSizePerQuad:
    @image\stb\stbvox_mesh_maker: mm
    int: slot
    return: image\stb\STBVXDEC_int
    run:
        return: image\stb\stbvox_get_buffer_size_per_quad(mm slot)
```

При вызове `run` получим значение типа `STBVXDEC_int`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [stb_voxel_render.h:3538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3538) · [Адаптер LMX: image.lm2:77858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77858)

Источник: [stb_voxel_render.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-389) · [Адаптер LMX: image.lm2:77858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77858) · [stb_voxel_render.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-391) · [Адаптер LMX: image.lm2:77858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77858) · [stb_voxel_render.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-391) · [Адаптер LMX: image.lm2:77858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77858)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_9323da8a4d91dc5f"></a>
## `stbvox_get_fragment_shader`

Возвращает вершинный shader (в настоящее время только для GLSL).

### Аргументы

Без аргументов.

**Тип результата LMX:** `@STBVXDEC_char`.

```c
STBVXDEC char * stbvox_get_fragment_shader ( void )
```

**Нативный результат:** `STBVXDEC char *`.

**Форма вызова [`stbvox_get_fragment_shader`](../image.lm2#L78043):**

```lm2
image\stb\stbvox_get_fragment_shader()
```

**Реализация в заголовке:** [stb_voxel_render.h:1976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-1976) · [Адаптер LMX: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78037)

Источник: [stb_voxel_render.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-517) · [Адаптер LMX: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78037) · [stb_voxel_render.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-519) · [Адаптер LMX: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78037)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_6e1739c7604a1c10"></a>
## `stbvox_get_fragment_shader_alpha_only`

Возвращает фрагментный shader (в настоящее время только для GLSL). Вы можете переопределить расчеты освещения и запотевания, добавив данные в конец этих расчетов; дополнительную информацию см. в документации #define.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@STBVXDEC_char`.

```c
STBVXDEC char * stbvox_get_fragment_shader_alpha_only ( void )
```

**Нативный результат:** `STBVXDEC char *`.

**Форма вызова [`stbvox_get_fragment_shader_alpha_only`](../image.lm2#L78050):**

```lm2
image\stb\stbvox_get_fragment_shader_alpha_only()
```

**Реализация в заголовке:** [stb_voxel_render.h:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-1981) · [Адаптер LMX: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78037)

Источник: [stb_voxel_render.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-520) · [Адаптер LMX: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78037) · [stb_voxel_render.h:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-525) · [Адаптер LMX: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78037)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_47a5add2bf4f4318"></a>
## `stbvox_get_input_description`

Выбирает, в какую сетку будет выводить сетка (см. предыдущую function), если на входе не указан селектор для каждого воксела. (Сомневаюсь, что это полезно, но на всякий случай это здесь.)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |

**Тип результата LMX:** `@STBVXDEC_stbvox_input_description`.

```c
STBVXDEC stbvox_input_description * stbvox_get_input_description ( stbvox_mesh_maker * mm )
```

**Нативный результат:** `STBVXDEC stbvox_input_description *`.

**Форма вызова [`stbvox_get_input_description`](../image.lm2#L78269):**

```lm2
image\stb\stbvox_get_input_description(input_mm)
```

**Реализация в заголовке:** [stb_voxel_render.h:3577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3577) · [Адаптер LMX: image.lm2:78262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78262)

Источник: [stb_voxel_render.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-398) · [Адаптер LMX: image.lm2:78262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78262) · [stb_voxel_render.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-402) · [Адаптер LMX: image.lm2:78262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78262)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_894c56fd76f583d9"></a>
## `stbvox_get_quad_count`

Вызовите эту function, чтобы создать данные сетки для текущего настроенного набора входных данных. Это добавляется к текущему настроенному output buffer сетки. В случае успеха возвращает 1. Если в buffer недостаточно места, он выводит столько, сколько может, и возвращает 0; вам необходимо переключить output buffer (либо вызвав stbvox_set_buffer для установки новых buffer, либо скопировав данные и вызвав stbvox_reset_buffers), а затем снова вызвать эту function, не меняя никаких входных parameter.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |
| `mesh` | `int` | Индекс, выбирающий одну из создаваемых воксельных сеток. † |

**Тип результата LMX:** `STBVXDEC_int`.

```c
STBVXDEC int stbvox_get_quad_count ( stbvox_mesh_maker * mm , int mesh )
```

**Нативный результат:** `STBVXDEC int`.

**Форма вызова [`stbvox_get_quad_count`](../image.lm2#L77840):**

```lm2
image\stb\stbvox_get_quad_count(input_mm input_mesh)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обратите внимание, что эта function добавляет; вы можете вызывать его несколько раз, чтобы построить единую сетку. Например, Caveview использует фрагменты размером 32x32x255, но строит для него сетку, обрабатывая 32x32x16 за раз (это быстрее, поскольку повторно использует одни и те же input buffer 34x34x18 вместо input buffer 34x34x257).

Как только вы закончите создание сетки в заданном buffer, рассмотрите следующие function:

</details>

**Реализация в заголовке:** [stb_voxel_render.h:3572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3572) · [Адаптер LMX: image.lm2:77829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77829)

Источник: [stb_voxel_render.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-447) · [Адаптер LMX: image.lm2:77829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77829) · [stb_voxel_render.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-464) · [Адаптер LMX: image.lm2:77829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77829) · [stb_voxel_render.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-464) · [Адаптер LMX: image.lm2:77829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77829)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_33173954bd4faaad"></a>
## `stbvox_get_transform`

Возвращает границы сетки в глобальных координатах. Используйте это, например. усеченная пирамида, отбраковывающая сетку. @BUG: здесь просто используются значения из stbvox_set_input_range(), поэтому, если вы строите путем добавления нескольких значений, это будет неправильно, и вам нужно установить stbvox_set_input_range() в полный размер. Однако когда-нибудь это переключится на отслеживание фактических границ *меша*.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |
| `transform` | `@[][3]float` | Матрица результата с преобразованием координат воксельной сетки. † |

**Тип результата LMX:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_get_transform ( stbvox_mesh_maker * mm , float transform [ 3 ] [ 3 ] )
```

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_get_transform`](../image.lm2#L77824):**

```lm2
image\stb\stbvox_get_transform(input_mm input_transform)
```

**Реализация в заголовке:** [stb_voxel_render.h:3599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3599) · [Адаптер LMX: image.lm2:77813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77813)

Источник: [stb_voxel_render.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-485) · [Адаптер LMX: image.lm2:77813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77813) · [stb_voxel_render.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-492) · [Адаптер LMX: image.lm2:77813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77813) · [stb_voxel_render.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-492) · [Адаптер LMX: image.lm2:77813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77813)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4e6ed1e86da81520"></a>
## `stbvox_get_uniform_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@stbvox_uniform_info` | Структура результата с описанием выбранного uniform-параметра воксельного шейдера. † |
| `uniform` | `int` | Идентификатор проверяемого uniform-параметра воксельного шейдера. † |

**Тип результата LMX:** `STBVXDEC_int`.

```c
STBVXDEC int stbvox_get_uniform_info ( stbvox_uniform_info * info , int uniform )
```

**Нативный результат:** `STBVXDEC int`.

**Форма вызова [`stbvox_get_uniform_info`](../image.lm2#L77949):**

```lm2
image\stb\stbvox_get_uniform_info(input_info input_uniform)
```

**Реализация в заголовке:** [stb_voxel_render.h:2007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-2007) · [Адаптер LMX: image.lm2:77942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77942)

Источник: [stb_voxel_render.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-532) · [Адаптер LMX: image.lm2:77942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77942) · [stb_voxel_render.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-532) · [Адаптер LMX: image.lm2:77942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77942)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_f74867018c1588ee"></a>
## `stbvox_get_vertex_shader`

Вызовите эту function, если вы закончили работу с текущим output buffer, но хотите использовать его повторно (например, вы закончили добавление с помощью stbvox_make_mesh и скопировали данные в графический API, поэтому можете повторно использовать buffer).

### Аргументы

Без аргументов.

**Тип результата LMX:** `@STBVXDEC_char`.

```c
STBVXDEC char * stbvox_get_vertex_shader ( void )
```

**Нативный результат:** `STBVXDEC char *`.

**Форма вызова [`stbvox_get_vertex_shader`](../image.lm2#L78057):**

```lm2
image\stb\stbvox_get_vertex_shader()
```

<details>
<summary>Подробности из документации библиотеки</summary>

///////////////////////////////////////////////////////////////////////////

RENDERING

</details>

**Реализация в заголовке:** [stb_voxel_render.h:1971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-1971) · [Адаптер LMX: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78037)

Источник: [stb_voxel_render.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-506) · [Адаптер LMX: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78037) · [stb_voxel_render.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-516) · [Адаптер LMX: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78037)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_96928e739589ca31"></a>
## `stbvox_init_mesh_maker`

///////////////////////////////////////////////////////////////////////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |

**Тип результата LMX:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_init_mesh_maker ( stbvox_mesh_maker * mm )
```

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_init_mesh_maker`](../image.lm2#L78249):**

```lm2
image\stb\stbvox_init_mesh_maker(input_mm)
```

<details>
<summary>Подробности из документации библиотеки</summary>

CONFIGURATION MACROS

#define STBVOX_CONFIG_MODE <integer>           // REQUIRED
 Настраивает общее поведение stb_voxel_render. Это может повлиять на shader, информацию об униформе и другие вещи.
(Если вам нужно несколько режимов в одном приложении, вы можете использовать STB_VOXEL_RENDER_STATIC для создания нескольких версий в отдельных файлах, а затем обернуть их.)

Значение режима Значение 0 Текстурированные блоки, 32-четверки byte 1 Текстурированные блоки, 20-четверки byte
20 Нетекстурированные блоки, 32-байтовые четверки 21 Нетекстурированные блоки, 20-байтовые четверки

#define STBVOX_CONFIG_PRECISION_Z  <integer>   // OPTIONAL
Определяет количество bit дробной позиции для Z.
Действительны только 0 или 1. 1 — значение по умолчанию. Если 0, то одиночная сетка имеет вдвое больший допустимый диапазон Z; например в режимах 0,1,20,21, Z в сетке может расширяться до 511 вместо 255. Однако блоки половинной высоты использовать нельзя.

Все перечисленное ниже проверено #ifdef, поэтому значения не требуются и являются необязательными.

STBVOX_CONFIG_BLOCKTYPE_SHORT использует unsigned значения bit 16 для 'blocktype' на входе вместо значений bit 8.

STBVOX_CONFIG_OPENGL_MODELVIEW использует матрицу gl_ModelView, а не явную униформу.

STBVOX_CONFIG_HLSL, а не IMPLEMENTED! Определите shader HLSL вместо shader GLSL.

STBVOX_CONFIG_PREFER_TEXBUFFER Вместо этого многие универсальные array сохраняются в buffer texture, поэтому они могут быть больше и могут быть более эффективными на некотором оборудовании.

STBVOX_CONFIG_LIGHTING_SIMPLE Создает простой механизм освещения с одним точечным источником света в дополнение к стандартному полуламбертному окружающему свету.

STBVOX_CONFIG_LIGHTING Объявляет перехват function освещения; вы должны добавить function освещения в shader перед его компиляцией:
vec3 compute_lighting(vec3 pos, vec3 норма, vec3 альбедо, vec3 окружающий); 'ambient' — это полуламбертный рассеянный свет с примененной вершинной рассеянной окклюзией.

STBVOX_CONFIG_FOG_SMOOTHSTEP Определяет простую нереальную систему тумана, предназначенную для максимизации
беспрепятственное расстояние обзора, при этом не выглядя слишком странно, когда предметы появляются из тумана. Настраивается с использованием дополнительного элемента array в униформе STBVOX_UNIFORM_ambient.

STBVOX_CONFIG_FOG Определяет function тумана; вы должны добавить function тумана в shader перед его компиляцией:
vec3 compute_fog(цвет vec3, vec3 relative_pos, float fragment_alpha);
"color"  — входящий предварительно затуманенный цвет, fragment_alpha — значение альфа, а relative_pos — вектор от точки к камере в мировом пространстве

STBVOX_CONFIG_DISABLE_TEX2
Это отключает всю обработку texture 2 в shader, если вы ее не используете. В конечном итоге это можно будет заменить режимом, в котором неиспользуемые данные полностью исключаются.

STBVOX_CONFIG_TEX1_EDGE_CLAMP
STBVOX_CONFIG_TEX2_EDGE_CLAMP
Если вы хотите закрепить texture по краям, а не позволять им переворачиваться, установите этот flag. По умолчанию stb_voxel_render использует перенос texture для упрощения генерации координат texture. Этот flag заставляет его делать это правильно, хотя незначительные артефакты все равно могут быть.

STBVOX_CONFIG_ROTATION_IN_LIGHTING
Изменяет значение входной переменной сетки 'lighting', чтобы она также сохраняла вращение; см. дальнейшее обсуждение.

STBVOX_CONFIG_VHEIGHT_IN_LIGHTING Изменяет значение входной переменной сетки 'lighting', чтобы она также сохраняла высоту; см. дальнейшее обсуждение. Невозможно использовать одновременно эту и предыдущую переменную.

STBVOX_CONFIG_PREMULTIPLIED_ALPHA Корректирует вычисления shader исходя из предположения, что tex1.rgba, tex2.rgba и color.rgba используют предварительно умноженные значения и что выходные данные фрагментного shader должны быть предварительно умножены.

STBVOX_CONFIG_UNPREMULTIPLY
Имеет смысл только в том случае, если определен STBVOX_CONFIG_PREMULTIPLIED_ALPHA.
Изменяет описанное выше поведение так, что входные данные по-прежнему представляют собой предварительно умноженные альфа-каналы, но выходные данные фрагментного shader не являются предварительно умноженными альфа-каналами. Это необходимо, когда разрешены неединичные альфа-значения, но не выполняется альфа-смешение (например, при альфа-тестировании).

////////////////////////////////////////////////////////////////////////////

MESHING

Сетка представляет собой (обычно) небольшой кусок большого мира.
Сети кодируют координаты, используя небольшие integer, поэтому эти координаты должны быть относительными к некоторому базовому местоположению.
Все координаты в function ниже используют эти относительные координаты, если явно не указано иное.

Входные данные для этапа создания сетки описаны ниже.

</details>

**Реализация в заголовке:** [stb_voxel_render.h:3523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3523) · [Адаптер LMX: image.lm2:78243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78243)

Источник: [stb_voxel_render.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-247) · [Адаптер LMX: image.lm2:78243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78243) · [stb_voxel_render.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-358) · [Адаптер LMX: image.lm2:78243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78243)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_48c07bffc0480c33"></a>
## `stbvox_make_mesh`

Это устанавливает диапазон значений в 3D-array для вокселей, которые преобразует генератор сетки. Нижние значения являются включенными, более высокие значения являются исключительными, поэтому (0,0,0) to (16,16,16)  генерирует данные сетки, связанные с вокселами, до (15,15,15) , но не выше.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |

**Тип результата LMX:** `STBVXDEC_int`.

```c
STBVXDEC int stbvox_make_mesh ( stbvox_mesh_maker * mm )
```

**Нативный результат:** `STBVXDEC int`.

**Форма вызова [`stbvox_make_mesh`](../image.lm2#L78239):**

```lm2
image\stb\stbvox_make_mesh(input_mm)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Генерация сетки создает грани на границе между открытым пространством и твердым пространством, но связывает их с твердым пространством, поэтому, если (15,0,0)
 открыт и (16,0,0)  сплошной), то сетка будет содержать границу между ними, если x0 <= 16 и x1 > 16.

Обратите внимание, что генератор сетки будет обращаться к элементам array 1 за пределами ограничений, установленных в этих parameter. Например, если вы установите ограничения (0,0,0) and (16,16,16), ), то генератор будет получать доступ ко всем вокселам между (-1,-1,-1)  и (16,16,16), ), включая (16,16,16).
. Возможно, вам придется выполнить pointer arithmetic, чтобы это заработало.

Например, Caveview обрабатывает фрагменты сетки размером 32x32x16, но делает это с использованием input buffer размером 34x34x18.

Нижние пределы: x0 >= 0, y0 >= 0 и z0 >= 0.

Верхние пределы зависят от режима, но все текущие method ограничены x1 < 127, y1 < 127, z1 < 255. Обратите внимание, что это не степени двойки; если вы хотите использовать фрагменты степени двойки (чтобы эффективно решать, в какой фрагмент попадает координата), вы ограничены максимум x1=64, y1=64, z1=128. Для классических миров в стиле Minecraft с ограниченной вертикальной протяженностью я рекомендую использовать один фрагмент на всю высоту, который ограничивает высоту блоками 255 (на один меньше, чем в Minecraft), и фрагментировать карту только по X и Y.

</details>

**Реализация в заголовке:** [stb_voxel_render.h:3492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3492) · [Адаптер LMX: image.lm2:78223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78223)

Источник: [stb_voxel_render.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-416) · [Адаптер LMX: image.lm2:78223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78223) · [stb_voxel_render.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-446) · [Адаптер LMX: image.lm2:78223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78223)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_352cb68408eab05c"></a>
## `stbvox_reset_buffers`

Возвращает данные 'transform' для форм shader. Ваша задача — установить это значение в shader перед рисованием сетки. Это единственная униформа, которую необходимо менять для каждой сетки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |

**Тип результата LMX:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_reset_buffers ( stbvox_mesh_maker * mm )
```

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_reset_buffers`](../image.lm2#L78258):**

```lm2
image\stb\stbvox_reset_buffers(input_mm)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает данные 'transform' для форм shader. Ваша задача — установить это значение в shader перед рисованием сетки. Это единственная униформа, которую необходимо менять для каждой сетки.

Обратите внимание, что это не матрица 3x3, а скорее масштаб для декодирования чисел с фиксированной запятой как чисел с плавающей запятой, преобразования относительно глобального пространства и специального перевода для генерации координат texture, который позволяет избежать проблем с точностью с плавающей запятой. @ TODO: в настоящее время мы добавляем глобальный перевод к vertex, а не умножаем на вид модели, но это означает, что если местоположение камеры и vertex находятся далеко от начала координат, мы теряем точность.

Чтобы избежать этого, необходимо создать специальное представление модели с вычетом перевода (или его части).

</details>

**Реализация в заголовке:** [stb_voxel_render.h:3543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3543) · [Адаптер LMX: image.lm2:78243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78243)

Источник: [stb_voxel_render.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-493) · [Адаптер LMX: image.lm2:78243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78243) · [stb_voxel_render.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-505) · [Адаптер LMX: image.lm2:78243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78243)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1ff5891f545ded51"></a>
## `stbvox_set_buffer`

Вызовите эту function, чтобы инициализировать контекстную structure создателя сетки, используемую для построения сеток. У вас должен быть один context для каждого thread, создающего сетки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |
| `mesh` | `int` | Индекс, выбирающий одну из создаваемых воксельных сеток. † |
| `slot` | `int` | Слот буфера вершин выбранной сетки. † |
| `buffer` | `@` | Выходной буфер вызывающей стороны для создаваемых данных сетки. † |
| `len` | `size_t` | Размер переданного выходного буфера сетки в байтах. † |

**Тип результата LMX:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_set_buffer ( stbvox_mesh_maker * mm , int mesh , int slot , void * buffer , size_t len )
```

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_set_buffer`](../image.lm2#L77937):**

```lm2
image\stb\stbvox_set_buffer(input_mm input_mesh input_slot input_buffer input_len)
```

**Реализация в заголовке:** [stb_voxel_render.h:3552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3552) · [Адаптер LMX: image.lm2:77923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77923)

Источник: [stb_voxel_render.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-359) · [Адаптер LMX: image.lm2:77923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77923) · [stb_voxel_render.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-363) · [Адаптер LMX: image.lm2:77923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77923) · [stb_voxel_render.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-363) · [Адаптер LMX: image.lm2:77923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77923)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_e807f3f0c7e7629b"></a>
## `stbvox_set_default_mesh`

Возвращает, какая часть заданного buffer будет использована для каждого квадрата. Это позволяет вам выбирать правильные относительные размеры для каждого buffer, хотя значения фиксированы в зависимости от конфигурации, выбранной вами во время компиляции, а подробности описаны в stbvox_set_buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |
| `mesh` | `int` | Индекс, выбирающий одну из создаваемых воксельных сеток. † |

**Тип результата LMX:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_set_default_mesh ( stbvox_mesh_maker * mm , int mesh )
```

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_set_default_mesh`](../image.lm2#L77854):**

```lm2
image\stb\stbvox_set_default_mesh(input_mm input_mesh)
```

**Реализация в заголовке:** [stb_voxel_render.h:3567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3567) · [Адаптер LMX: image.lm2:77844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77844)

Источник: [stb_voxel_render.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-392) · [Адаптер LMX: image.lm2:77844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77844) · [stb_voxel_render.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-397) · [Адаптер LMX: image.lm2:77844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77844) · [stb_voxel_render.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-397) · [Адаптер LMX: image.lm2:77844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77844)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_8bb6498540afc200"></a>
## `stbvox_set_input_range`

Это устанавливает stride между последовательными элементами 3D-array в stbvox_input_description. Значения Z всегда сохраняются последовательно. (Предпочтительная система координат для stbvox — X вправо, Y вперед, Z вверх.)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |
| `x0` | `int` | Нижняя граница входного диапазона вокселей по оси x. † |
| `y0` | `int` | Нижняя граница входного диапазона вокселей по оси y. † |
| `z0` | `int` | Нижняя граница входного диапазона вокселей по оси z. † |
| `x1` | `int` | Верхняя граница входного диапазона вокселей по оси x. † |
| `y1` | `int` | Верхняя граница входного диапазона вокселей по оси y. † |
| `z1` | `int` | Верхняя граница входного диапазона вокселей по оси z. † |

**Тип результата LMX:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_set_input_range ( stbvox_mesh_maker * mm , int x0 , int y0 , int z0 , int x1 , int y1 , int z1 )
```

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_set_input_range`](../image.lm2#L77918):**

```lm2
image\stb\stbvox_set_input_range(input_mm input_x0 input_y0 input_z0 input_x1 input_y1 input_z1)
```

**Реализация в заголовке:** [stb_voxel_render.h:3582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3582) · [Адаптер LMX: image.lm2:77904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77904)

Источник: [stb_voxel_render.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-411) · [Адаптер LMX: image.lm2:77904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77904) · [stb_voxel_render.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-415) · [Адаптер LMX: image.lm2:77904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77904) · [stb_voxel_render.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-415) · [Адаптер LMX: image.lm2:77904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77904)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_5f1ff31e3abe52cd"></a>
## `stbvox_set_input_stride`

Этот вызов function возвращает pointer на часть stbvox_input_description stbvox_mesh_maker (которую в противном случае следует рассматривать как непрозрачную). Вы обнуляете эту structure, затем заполняете соответствующие pointer на данные, описывающие ваш воксельный object/мир.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |
| `x_stride_in_elements` | `int` | Шаг между соседними входными вокселями по оси x, в элементах. † |
| `y_stride_in_elements` | `int` | Шаг между соседними строками входных вокселей по оси y, в элементах. † |

**Тип результата LMX:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_set_input_stride ( stbvox_mesh_maker * mm , int x_stride_in_elements , int y_stride_in_elements )
```

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_set_input_stride`](../image.lm2#L77882):**

```lm2
image\stb\stbvox_set_input_stride(input_mm input_x_stride_in_elements input_y_stride_in_elements)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Дополнительную документацию смотрите в описании stbvox_input_description ниже.

</details>

**Реализация в заголовке:** [stb_voxel_render.h:3636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3636) · [Адаптер LMX: image.lm2:77871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77871)

Источник: [stb_voxel_render.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-403) · [Адаптер LMX: image.lm2:77871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77871) · [stb_voxel_render.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-410) · [Адаптер LMX: image.lm2:77871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77871) · [stb_voxel_render.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-410) · [Адаптер LMX: image.lm2:77871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77871)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_7a680001d3816fa5"></a>
## `stbvox_set_mesh_coordinates`

Возвращает количество квадратов в сетке, сгенерированной в данный момент, в мм. Это сумма всех последовательных запусков stbvox_make_mesh, добавляющихся в один и тот же buffer. 'mesh' различает несколько пользовательских сеток, доступных через 'selector' или stbvox_set_default_mesh.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |
| `x` | `int` | Координата начала сетки по оси x. † |
| `y` | `int` | Координата начала сетки по оси y. † |
| `z` | `int` | Координата начала сетки по оси z. † |

**Тип результата LMX:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_set_mesh_coordinates ( stbvox_mesh_maker * mm , int x , int y , int z )
```

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_set_mesh_coordinates`](../image.lm2#L77899):**

```lm2
image\stb\stbvox_set_mesh_coordinates(input_mm input_x input_y input_z)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обычно вы используете эту function, когда закончили построение сетки и хотите записать, как ее рисовать.

Обратите внимание, что index buffer нет; данные, хранящиеся в buffer, должны отображаться в виде четырехугольников (например, с помощью GL_QUAD); Если ваш API не поддерживает четырехугольники, вы можете создать один index buffer, достаточно большой, чтобы отрисовать самый большой vertex buffer, и повторно использовать его для каждого рендеринга.
(Обратите внимание, что если вы используете битовые index 32, вы будете использовать 24 byte пропускной способности на квадрат, что больше, чем byte 20 для данных сетки vertex/граней.)

</details>

**Реализация в заголовке:** [stb_voxel_render.h:3629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3629) · [Адаптер LMX: image.lm2:77887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77887)

Источник: [stb_voxel_render.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-465) · [Адаптер LMX: image.lm2:77887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77887) · [stb_voxel_render.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-480) · [Адаптер LMX: image.lm2:77887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77887) · [stb_voxel_render.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-480) · [Адаптер LMX: image.lm2:77887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77887)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_106a58ff7d7712fd"></a>
## `strkey`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Целочисленный ключ, преобразуемый тестовой функцией в строковое представление. † |

**Тип результата LMX:** `@char`.

```c
char * strkey ( int n )
```

**Нативный результат:** `char *`.

**Форма вызова [`strkey`](../image.lm2#L76025):**

```lm2
image\stb\strkey(input_n)
```

<a id="worked-capi_106a58ff7d7712fd"></a>
**Пример на LMX · `strkey`**

Сохраним адрес, возвращённый `strkey`, и проверим его перед обращением к данным.

```lm2
@char: address := image\stb\strkey(n)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [stb_ds.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1672) · [Адаптер LMX: image.lm2:76020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76020)

Источник: [stb_ds.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1672) · [Адаптер LMX: image.lm2:76020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76020) · [stb_ds.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1672) · [Адаптер LMX: image.lm2:76020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76020)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)
