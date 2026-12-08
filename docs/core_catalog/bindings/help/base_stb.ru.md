# base:stb — справка по методам

Закреплённая версия исходников: `snapshot 6b5799bae8a1`. Лицензия: MIT или передача в общественное достояние; оба варианта сохранены.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_9ffe55bb7492a493"></a>
## `hexwave_change`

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

описание см. в документации выше

Reflection тестируется как 0 или ненулевой peak_time привязан к 0..1
half_height  не закреплен zero_wait зафиксирован к 0..1

**Нативный результат:** `STB_HEXWAVE_DEF void`.

**Форма вызова [`hexwave_change`](../image.lm2#L77919):**

```lm2
image\stb\hexwave_change(input_hex input_reflect input_peak_time input_half_height input_zero_wait)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_hexwave.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-287)

Источник: [stb_hexwave.h:242](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L242) · [stb_hexwave.h:249](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L249) · [stb_hexwave.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_hexwave.h#L249)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_612c5e95808b5b36"></a>
## `hexwave_create`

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

user_buffer: передать тот же parameter, что и в hexwave_init.

**Нативный результат:** `STB_HEXWAVE_DEF void`.

**Форма вызова [`hexwave_create`](../image.lm2#L77929):**

```lm2
image\stb\hexwave_create(input_hex input_reflect input_peak_time input_half_height input_zero_wait)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_hexwave.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-297)

Источник: [stb_hexwave.h:239](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L239) · [stb_hexwave.h:241](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L241) · [stb_hexwave.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_hexwave.h#L241)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_16f4cf6b52e69e2f"></a>
## `hexwave_generate_samples`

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

см. документы

**Нативный результат:** `STB_HEXWAVE_DEF void`.

**Форма вызова [`hexwave_generate_samples`](../image.lm2#L78314):**

```lm2
image\stb\hexwave_generate_samples(input_output input_num_samples input_hex input_freq)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_hexwave.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-418)

Источник: [stb_hexwave.h:250](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L250) · [stb_hexwave.h:252](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L252) · [stb_hexwave.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_hexwave.h#L252)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_bb1dbabe2b2e2978"></a>
## `hexwave_init`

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

buffer должен быть NULL или 4*(ширина*(oversample+1)*2 +

**Нативный результат:** `STB_HEXWAVE_DEF void`.

**Форма вызова [`hexwave_init`](../image.lm2#L77832):**

```lm2
image\stb\hexwave_init(input_width input_oversample input_user_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_hexwave.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-557)

Источник: [stb_hexwave.h:556](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L556) · [stb_hexwave.h:228](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L228) · [stb_hexwave.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_hexwave.h#L228)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_91d4e43789850ccd"></a>
## `hexwave_shutdown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `user_buffer` | `@float` | необязательно, если это предусмотрено, библиотека не будет выполнять выделение. |

**Тип результата LMX:** `STB_HEXWAVE_DEF_void`.

```c
STB_HEXWAVE_DEF void hexwave_shutdown ( float * user_buffer )
```

ширина: размер BLEP, из 4..64, больше работает медленнее и больше memory, но меньше псевдонимов. Передискретизация: 2+, количество позиций подвыборки, больший размер использует больше memory, но меньше шума 16*width*(oversample+1) byte, должен оставаться выделенным, пока библиотека технически, для этого требуется только: 8*( ширина * (передискретизация + 1)) + 8*((ширина * передискретизация) + 1) byte

ширина может быть больше, чем 64, если вы зададите для STB_HEXWAVE_MAX_BLEP_LENGTH большее значение.

**Нативный результат:** `STB_HEXWAVE_DEF void`.

**Форма вызова [`hexwave_shutdown`](../image.lm2#L79616):**

```lm2
image\stb\hexwave_shutdown(input_user_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_hexwave.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-546)

Источник: [stb_hexwave.h:229](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L229) · [stb_hexwave.h:238](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L238)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4b76c15cc15e2fe9"></a>
## `stb_c_lexer_get_location`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lexer` | `@const_stb_lexer` | Состояние лексического анализатора C с текущим токеном и положениями во входе. † |
| `where` | `const_char_ptr` | Положение во входе, для которого запрашиваются координаты исходного текста. † |
| `loc` | `@stb_lex_location` | Структура результата для номера строки и столбца исходного текста. † |

```c
extern void stb_c_lexer_get_location ( const stb_lexer * lexer , const char * where , stb_lex_location * loc )
```

эта function возвращает ненулевое значение, если token анализируется, или 0, если он находится в EOF. Вывод: - lexer->token - это token ID, который является code point Unicode для одного token char, < 0 для многосимвольного или eof или ошибки - lexer->real_number — это константа double для CLEX_floatlit или CLEX_intlit, если STB_C_LEX_INTEGERS_AS_DOUBLES — lexer->int_number — integer константа для CLEX_intlit, если !STB_C_LEX_INTEGERS_AS_DOUBLES, или символ для CLEX_charlit - lexer->string — это string, завершающаяся 0, для CLEX_dqstring или CLEX_sqstring или CLEX_id — lexer->string_len — длина lexer->string в byte

**Нативный результат:** `void`.

**Форма вызова [`stb_c_lexer_get_location`](../image.lm2#L78297):**

```lm2
image\stb\stb_c_lexer_get_location(input_lexer input_where input_loc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_c_lexer.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-308)

Источник: [stb_c_lexer.h:164](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L164) · [stb_c_lexer.h:172](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L172) · [stb_c_lexer.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_c_lexer.h#L172)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1afa0594bb19df85"></a>
## `stb_c_lexer_get_token`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lexer` | `@stb_lexer` | Состояние лексического анализатора C с текущим токеном и положениями во входе. † |

**Тип результата LMX:** `int`.

```c
extern int stb_c_lexer_get_token ( stb_lexer * lexer )
```

эта function инициализирует structure 'lexer'. Входные данные: - input_stream указывает на файл для анализа, загруженный в memory - input_stream_end указывает на конец файла или NULL, если вы используете 0-for-EOF - string_store  - storage, которое лексер может использовать для хранения проанализированных string. и идентификаторы — store_length — длина этого storage

Обратите внимание: если input_stream_end — это NULL, то входная string должна заканчиваться NUL, и разрешено использовать STB_C_LEX_USE_STDLIB для анализа чисел. Если вы хотите использовать не-NULL input_stream_end, STB_C_LEX_USE_STDLIB , необходимо установить значение N, иначе библиотека просто вернет ошибки синтаксического анализа.

**Нативный результат:** `int`.

**Форма вызова [`stb_c_lexer_get_token`](../image.lm2#L79629):**

```lm2
image\stb\stb_c_lexer_get_token(input_lexer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_c_lexer.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-599)

Источник: [stb_c_lexer.h:151](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L151) · [stb_c_lexer.h:163](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L163) · [stb_c_lexer.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_c_lexer.h#L163)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_66dcdec71640afa6"></a>
## `stb_c_lexer_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lexer` | `@stb_lexer` | Состояние лексического анализатора C с текущим токеном и положениями во входе. † |
| `input_stream` | `const_char_ptr` | Начало исходного текста C для выделения токенов. † |
| `input_stream_end` | `const_char_ptr` | Конец диапазона исходного текста C. † |
| `string_store` | `@char` | Рабочий буфер строк токенов. † |
| `store_length` | `int` | Вместимость рабочего буфера строк токенов. † |

```c
extern void stb_c_lexer_init ( stb_lexer * lexer , const char * input_stream , const char * input_stream_end , char * string_store , int store_length )
```

function API

**Нативный результат:** `void`.

**Форма вызова [`stb_c_lexer_init`](../image.lm2#L78332):**

```lm2
image\stb\stb_c_lexer_init(input_lexer input_input_stream input_input_stream_end input_string_store input_store_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_c_lexer.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-298)

Источник: [stb_c_lexer.h:297](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L297) · [stb_c_lexer.h:150](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L150) · [stb_c_lexer.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_c_lexer.h#L150)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_53676c15ead4d085"></a>
## `stb_compress_bc4_block`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@uchar` | Целевое хранилище результата операции. † |
| `src_r_one_byte_per_pixel` | `const_uchar_ptr` | Исходный блок с одним байтом красного канала на пиксель для сжатия BC4. † |

**Тип результата LMX:** `STBDDEF_void`.

```c
STBDDEF void stb_compress_bc4_block ( unsigned char * dest , const unsigned char * src_r_one_byte_per_pixel )
```

**Нативный результат:** `STBDDEF void`.

**Форма вызова [`stb_compress_bc4_block`](../image.lm2#L79414):**

```lm2
image\stb\stb_compress_bc4_block(input_dest input_src_r_one_byte_per_pixel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_dxt.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-619)

Источник: [stb_dxt.h:60](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_dxt.h#L60) · [stb_dxt.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_dxt.h#L60)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_8e54211c2571b933"></a>
## `stb_compress_bc5_block`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@uchar` | Целевое хранилище результата операции. † |
| `src_rg_two_byte_per_pixel` | `const_uchar_ptr` | Исходный блок с байтами красного и зелёного каналов на пиксель для сжатия BC5. † |

**Тип результата LMX:** `STBDDEF_void`.

```c
STBDDEF void stb_compress_bc5_block ( unsigned char * dest , const unsigned char * src_rg_two_byte_per_pixel )
```

**Нативный результат:** `STBDDEF void`.

**Форма вызова [`stb_compress_bc5_block`](../image.lm2#L79425):**

```lm2
image\stb\stb_compress_bc5_block(input_dest input_src_rg_two_byte_per_pixel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_dxt.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-624)

Источник: [stb_dxt.h:61](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_dxt.h#L61) · [stb_dxt.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_dxt.h#L61)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_a195492b4a42878c"></a>
## `stb_compress_dxt_block`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@uchar` | Целевое хранилище результата операции. † |
| `src_rgba_four_bytes_per_pixel` | `const_uchar_ptr` | Исходный блок с четырьмя байтами RGBA на пиксель для сжатия DXT. † |
| `alpha` | `int` | Признак включения альфа-данных в сжатый блок DXT. † |
| `mode` | `int` | Флаги качества и выбора алгоритма сжатия DXT. † |

**Тип результата LMX:** `STBDDEF_void`.

```c
STBDDEF void stb_compress_dxt_block ( unsigned char * dest , const unsigned char * src_rgba_four_bytes_per_pixel , int alpha , int mode )
```

**Нативный результат:** `STBDDEF void`.

**Форма вызова [`stb_compress_dxt_block`](../image.lm2#L79441):**

```lm2
image\stb\stb_compress_dxt_block(input_dest input_src_rgba_four_bytes_per_pixel input_alpha input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_dxt.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-601)

Источник: [stb_dxt.h:59](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_dxt.h#L59) · [stb_dxt.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_dxt.h#L59)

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

**Форма вызова [`stb_div_eucl`](../image.lm2#L77340):**

```lm2
image\stb\stb_div_eucl(input_value_to_be_divided input_value_to_divide_by)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_divide.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-115)

Источник: [stb_divide.h:83](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L83)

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

**Форма вызова [`stb_div_floor`](../image.lm2#L77346):**

```lm2
image\stb\stb_div_floor(input_value_to_be_divided input_value_to_divide_by)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_divide.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-106)

Источник: [stb_divide.h:82](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L82)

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

**Форма вызова [`stb_div_trunc`](../image.lm2#L77352):**

```lm2
image\stb\stb_div_trunc(input_value_to_be_divided input_value_to_divide_by)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_divide.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-101)

Источник: [stb_divide.h:81](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L81)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_10bb9e9335d8c255"></a>
## `stb_include_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `inject` | `const_char_ptr` | Текст, вставляемый обработчиком включений при директиве вставки. † |
| `path_to_includes` | `const_char_ptr` | Каталог разрешения имён включаемых файлов. † |
| `error` | `char_array_256_parameter` | Целевой буфер сведений об ошибке обработки включений. † |

**Тип результата LMX:** `@char`.

```c
char * stb_include_file ( const char * filename , const char * inject , const char * path_to_includes , char error [ 256 ] )
```

Загрузите файл 'filename' и выполните обработку включения string в нем. обратите внимание, что 'filename' открывается напрямую; 'path_to_includes' не используется. Чтобы освободить return value, передайте его в stb_include_free().

**Нативный результат:** `char *`.

**Форма вызова [`stb_include_file`](../image.lm2#L77406):**

```lm2
image\stb\stb_include_file(input_filename input_inject input_path_to_includes input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_include.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-361)

Источник: [stb_include.h:76](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L76) · [stb_include.h:78](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L78) · [stb_include.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_include.h#L78)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_2fc037672ca2e91b"></a>
## `stb_include_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@char` | Освобождаемый ранее выделенный результат развёртывания включений. † |

```c
void stb_include_free ( char * p )
```

Бесплатные возвратные значения stb_include_xxx

**Нативный результат:** `void`.

**Форма вызова [`stb_include_free`](../image.lm2#L79602):**

```lm2
image\stb\stb_include_free(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_include.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-108)

Источник: [stb_include.h:80](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L80) · [stb_include.h:81](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L81) · [stb_include.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_include.h#L81)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_c5643ba4d958ca38"></a>
## `stb_include_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `inject` | `const_char_ptr` | Текст, вставляемый обработчиком включений при директиве вставки. † |
| `path_to_includes` | `const_char_ptr` | Каталог разрешения имён включаемых файлов. † |
| `filename_for_line_directive` | `const_char_ptr` | Имя исходного файла, выводимое в создаваемых директивах строк. † |
| `error` | `char_array_256_parameter` | Целевой буфер сведений об ошибке обработки включений. † |

**Тип результата LMX:** `@char`.

```c
char * stb_include_string ( const char * str , const char * inject , const char * path_to_includes , const char * filename_for_line_directive , char error [ 256 ] )
```

Выполните обработку включения string 'str'. Чтобы освободить return value, передайте его в stb_include_free().

**Нативный результат:** `char *`.

**Форма вызова [`stb_include_string`](../image.lm2#L77425):**

```lm2
image\stb\stb_include_string(input_str input_inject input_path_to_includes input_filename_for_line_directive input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_include.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-266)

Источник: [stb_include.h:70](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L70) · [stb_include.h:71](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L71) · [stb_include.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_include.h#L71)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_8d28245e2bee953e"></a>
## `stb_include_strings`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strs` | `const_char_ptr_ptr` | Массив фрагментов входного текста для объединения и обработки. † |
| `count` | `int` | Количество фрагментов входного текста. † |
| `inject` | `const_char_ptr` | Текст, вставляемый обработчиком включений при директиве вставки. † |
| `path_to_includes` | `const_char_ptr` | Каталог разрешения имён включаемых файлов. † |
| `filename_for_line_directive` | `const_char_ptr` | Имя исходного файла, выводимое в создаваемых директивах строк. † |
| `error` | `char_array_256_parameter` | Целевой буфер сведений об ошибке обработки включений. † |

**Тип результата LMX:** `@char`.

```c
char * stb_include_strings ( const char * * strs , int count , const char * inject , const char * path_to_includes , const char * filename_for_line_directive , char error [ 256 ] )
```

Объедините string 'strs' и выполните обработку включения результата. Чтобы освободить return value, передайте его в stb_include_free().

**Нативный результат:** `char *`.

**Форма вызова [`stb_include_strings`](../image.lm2#L77650):**

```lm2
image\stb\stb_include_strings(input_strs input_count input_inject input_path_to_includes input_filename_for_line_directive input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_include.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-342)

Источник: [stb_include.h:73](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L73) · [stb_include.h:74](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L74) · [stb_include.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_include.h#L74)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_a84a54298b712ddd"></a>
## `stb_leakcheck_calloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nelem` | `size_t` | Количество элементов, запрошенных учитываемой операцией calloc. † |
| `sz` | `size_t` | Запрошенный размер выделения памяти либо размер элемента варианта calloc. † |
| `file` | `const_char_ptr` | Имя исходного файла, записываемое для диагностики выделения памяти. † |
| `line` | `int` | Строка исходного кода, записываемая для диагностики выделения памяти. † |

**Тип результата LMX:** `@`.

```c
extern void * stb_leakcheck_calloc ( size_t nelem , size_t sz , const char * file , int line )
```

**Нативный результат:** `void *`.

**Форма вызова [`stb_leakcheck_calloc`](../image.lm2#L79471):**

```lm2
image\stb\stb_leakcheck_calloc(input_nelem input_sz input_file input_line)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_leakcheck.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-53)

Источник: [stb_leakcheck.h:158](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L158) · [stb_leakcheck.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L53)

**По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_3cbc31fd45903c4e"></a>
## `stb_leakcheck_dumpmem`

### Аргументы

Без аргументов.

```c
extern void stb_leakcheck_dumpmem ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`stb_leakcheck_dumpmem`](../image.lm2#L79525):**

```lm2
image\stb\stb_leakcheck_dumpmem()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [stb_leakcheck.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-128)

Источник: [stb_leakcheck.h:161](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L161)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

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

**Форма вызова [`stb_leakcheck_free`](../image.lm2#L79534):**

```lm2
image\stb\stb_leakcheck_free(input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_leakcheck.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-62)

Источник: [stb_leakcheck.h:160](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L160) · [stb_leakcheck.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L62)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_07a8956af23d230e"></a>
## `stb_leakcheck_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sz` | `size_t` | Запрошенный размер выделения памяти либо размер элемента варианта calloc. † |
| `file` | `const_char_ptr` | Имя исходного файла, записываемое для диагностики выделения памяти. † |
| `line` | `int` | Строка исходного кода, записываемая для диагностики выделения памяти. † |

**Тип результата LMX:** `@`.

```c
extern void * stb_leakcheck_malloc ( size_t sz , const char * file , int line )
```

**Нативный результат:** `void *`.

**Форма вызова [`stb_leakcheck_malloc`](../image.lm2#L79455):**

```lm2
image\stb\stb_leakcheck_malloc(input_sz input_file input_line)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_leakcheck.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-38)

Источник: [stb_leakcheck.h:157](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L157) · [stb_leakcheck.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L38)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_fe7effb7d0d8e951"></a>
## `stb_leakcheck_realloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Существующее учитываемое выделение памяти для изменения размера или освобождения. † |
| `sz` | `size_t` | Запрошенный размер выделения памяти либо размер элемента варианта calloc. † |
| `file` | `const_char_ptr` | Имя исходного файла, записываемое для диагностики выделения памяти. † |
| `line` | `int` | Строка исходного кода, записываемая для диагностики выделения памяти. † |

**Тип результата LMX:** `@`.

```c
extern void * stb_leakcheck_realloc ( void * ptr , size_t sz , const char * file , int line )
```

**Нативный результат:** `void *`.

**Форма вызова [`stb_leakcheck_realloc`](../image.lm2#L78235):**

```lm2
image\stb\stb_leakcheck_realloc(input_ptr input_sz input_file input_line)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_leakcheck.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-80)

Источник: [stb_leakcheck.h:159](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L159) · [stb_leakcheck.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L80)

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

**Форма вызова [`stb_mod_eucl`](../image.lm2#L77358):**

```lm2
image\stb\stb_mod_eucl(input_value_to_be_divided input_value_to_divide_by)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_divide.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-138)

Источник: [stb_divide.h:86](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L86)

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

**Форма вызова [`stb_mod_floor`](../image.lm2#L77364):**

```lm2
image\stb\stb_mod_floor(input_value_to_be_divided input_value_to_divide_by)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_divide.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-129)

Источник: [stb_divide.h:85](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L85)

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

**Форма вызова [`stb_mod_trunc`](../image.lm2#L77370):**

```lm2
image\stb\stb_mod_trunc(input_value_to_be_divided input_value_to_divide_by)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_divide.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-124)

Источник: [stb_divide.h:84](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L84)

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

**Форма вызова [`stb_perlin_fbm_noise3`](../math.lm2#L40132):**

```lm2
math\stb\stb_perlin_fbm_noise3(input_x input_y input_z input_lacunarity input_gain input_octaves)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_perlin.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-445)

Источник: [stb_perlin.h:121](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L121) · [stb_perlin.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_perlin.h#L121)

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

**Форма вызова [`stb_perlin_noise3`](../math.lm2#L40162):**

```lm2
math\stb\stb_perlin_noise3(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_perlin.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-410)

Источник: [stb_perlin.h:111](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L111) · [stb_perlin.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_perlin.h#L111)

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

**Форма вызова [`stb_perlin_noise3_derivatives`](../math.lm2#L40212):**

```lm2
math\stb\stb_perlin_noise3_derivatives(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap input_seed input_dx input_dy input_dz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_perlin.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-367)

Источник: [stb_perlin.h:119](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L119) · [stb_perlin.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_perlin.h#L119)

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

**Форма вызова [`stb_perlin_noise3_seed`](../math.lm2#L40184):**

```lm2
math\stb\stb_perlin_noise3_seed(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_perlin.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-415)

Источник: [stb_perlin.h:117](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L117) · [stb_perlin.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_perlin.h#L117)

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

**Форма вызова [`stb_perlin_noise3_wrap_nonpow2`](../math.lm2#L40234):**

```lm2
math\stb\stb_perlin_noise3_wrap_nonpow2(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_perlin.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-420)

Источник: [stb_perlin.h:118](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L118) · [stb_perlin.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_perlin.h#L118)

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

**Форма вызова [`stb_perlin_ridge_noise3`](../math.lm2#L40112):**

```lm2
math\stb\stb_perlin_ridge_noise3(input_x input_y input_z input_lacunarity input_gain input_offset input_octaves)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_perlin.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-425)

Источник: [stb_perlin.h:120](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L120) · [stb_perlin.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_perlin.h#L120)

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

**Форма вызова [`stb_perlin_turbulence_noise3`](../math.lm2#L40142):**

```lm2
math\stb\stb_perlin_turbulence_noise3(input_x input_y input_z input_lacunarity input_gain input_octaves)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_perlin.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-460)

Источник: [stb_perlin.h:122](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L122) · [stb_perlin.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_perlin.h#L122)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Шум Перлина](https://ru.wikipedia.org/wiki/%D0%A8%D1%83%D0%BC_%D0%9F%D0%B5%D1%80%D0%BB%D0%B8%D0%BD%D0%B0) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_9c40e5826bd2e1d6"></a>
## `stbcc_get_unique_id`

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

получить уникальный идентификатор подключенного компонента, в котором он находится; он не обязательно маленький, вам понадобится hash table или что-то еще, чтобы переназначить его (или просто используйте

**Нативный результат:** `unsigned int`.

**Форма вызова [`stbcc_get_unique_id`](../image.lm2#L78362):**

```lm2
image\stb\stbcc_get_unique_id(input_g input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_connected_components.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-297)

Источник: [stb_connected_components.h:133](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L133) · [stb_connected_components.h:135](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L135) · [stb_connected_components.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_connected_components.h#L135)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_f4f68748e9e2c5b4"></a>
## `stbcc_grid_sizeof`

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
extern size_t stbcc_grid_sizeof ( void )
```

///////////////////////////////////////////////////////////////////////////////////////

инициализация

вы выделяете structure данных сетки под этот размер (обратите внимание, что она будет очень большой!!!)

**Нативный результат:** `size_t`.

**Форма вызова [`stbcc_grid_sizeof`](../image.lm2#L79518):**

```lm2
image\stb\stbcc_grid_sizeof()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [stb_connected_components.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-583)

Источник: [stb_connected_components.h:95](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L95) · [stb_connected_components.h:101](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L101)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_467a2d02c0bdd49f"></a>
## `stbcc_init_grid`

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

инициализировать сетку, значение карты [] равно 0 = проходимо, не-0 является сплошным

**Нативный результат:** `void`.

**Форма вызова [`stbcc_init_grid`](../image.lm2#L78413):**

```lm2
image\stb\stbcc_init_grid(input_g input_map input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_connected_components.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-588)

Источник: [stb_connected_components.h:103](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L103) · [stb_connected_components.h:104](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L104) · [stb_connected_components.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_connected_components.h#L104)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_10bfab31d13a94a6"></a>
## `stbcc_query_grid_node_connection`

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

запрос, достижимы ли два квадрата сетки друг от друга

**Нативный результат:** `int`.

**Форма вызова [`stbcc_query_grid_node_connection`](../image.lm2#L78397):**

```lm2
image\stb\stbcc_query_grid_node_connection(input_g input_x1 input_y1 input_x2 input_y2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_connected_components.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-273)

Источник: [stb_connected_components.h:116](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L116) · [stb_connected_components.h:117](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L117) · [stb_connected_components.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_connected_components.h#L117)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_f782f266dbbe23e2"></a>
## `stbcc_query_grid_open`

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

запросить structure данных сетки, является ли данный квадрат открытым или нет

**Нативный результат:** `int`.

**Форма вызова [`stbcc_query_grid_open`](../image.lm2#L78347):**

```lm2
image\stb\stbcc_query_grid_open(input_g input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_connected_components.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-292)

Источник: [stb_connected_components.h:130](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L130) · [stb_connected_components.h:131](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L131) · [stb_connected_components.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_connected_components.h#L131)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_487151b028e10e0b"></a>
## `stbcc_update_batch_begin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@stbcc_grid` | Сетка связности, содержащая открытые ячейки и связные области. † |

```c
extern void stbcc_update_batch_begin ( stbcc_grid * g )
```

///////////////////////////////////////////////////////////////////////////////////////

бонусные function

оберните несколько вызовов stbcc_update_grid в эти function, чтобы более эффективно вычислять несколько обновлений; не могу делать запросы внутри пакета

**Нативный результат:** `void`.

**Форма вызова [`stbcc_update_batch_begin`](../image.lm2#L79639):**

```lm2
image\stb\stbcc_update_batch_begin(input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_connected_components.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-570)

Источник: [stb_connected_components.h:120](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L120) · [stb_connected_components.h:127](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L127) · [stb_connected_components.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_connected_components.h#L127)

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

**Форма вызова [`stbcc_update_batch_end`](../image.lm2#L79644):**

```lm2
image\stb\stbcc_update_batch_end(input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_connected_components.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-576)

Источник: [stb_connected_components.h:128](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L128) · [stb_connected_components.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_connected_components.h#L128)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_becf28a738447ad2"></a>
## `stbcc_update_grid`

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

///////////////////////////////////////////////////////////////////////////////////////

основной функционал

обновить состояние квадрата сетки, 0 = проходимо, не-0 твердое, я могу добавить пакетное обновление, если это необходимо

**Нативный результат:** `void`.

**Форма вызова [`stbcc_update_grid`](../image.lm2#L78378):**

```lm2
image\stb\stbcc_update_grid(input_g input_x input_y input_solid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_connected_components.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-529)

Источник: [stb_connected_components.h:107](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L107) · [stb_connected_components.h:114](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L114) · [stb_connected_components.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_connected_components.h#L114)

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

**Форма вызова [`stbds_arrfreef`](../seq.lm2#L5739):**

```lm2
seq\stb\stbds_arrfreef(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_ds.h:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-855)

Источник: [stb_ds.h:535](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L535) · [stb_ds.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L535)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1c35c966fdd19f62"></a>
## `stbds_arrgrowf`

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

Реализация stbds_arr

int *prev_allocs[65536];
int num_prev;

**Нативный результат:** `void *`.

**Форма вызова [`stbds_arrgrowf`](../seq.lm2#L5685):**

```lm2
seq\stb\stbds_arrgrowf(input_a input_elemsize input_addlen input_min_cap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_ds.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-819)

Источник: [stb_ds.h:812](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L812) · [stb_ds.h:534](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L534) · [stb_ds.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L534)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_6211526ca91c9657"></a>
## `stbds_hash_bytes`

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

это хеш-function, используемые внутри, если вы хотите их протестировать или использовать для других целей.

**Нативный результат:** `size_t`.

**Форма вызова [`stbds_hash_bytes`](../seq.lm2#L5668):**

```lm2
seq\stb\stbds_hash_bytes(input_p input_len input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_ds.h:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1173)

Источник: [stb_ds.h:517](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L517) · [stb_ds.h:518](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L518) · [stb_ds.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L518)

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

**Форма вызова [`stbds_hash_string`](../seq.lm2#L5697):**

```lm2
seq\stb\stbds_hash_string(input_str input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_ds.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1072)

Источник: [stb_ds.h:519](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L519)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_54e384ec538dab20"></a>
## `stbds_hmdel_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@` | Память динамического массива или хеш-таблицы, используемая этой операцией. † |
| `elemsize` | `size_t` | Размер элемента массива или записи хеш-таблицы в байтах. † |
| `key` | `const_void_ptr` | Значение ключа для поиска, вставки или удаления записи хеш-таблицы. † |
| `keysize` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `keyoffset` | `size_t` | Смещение ключа в байтах внутри записи таблицы. † |
| `mode` | `int` | Режим ключа или хранения строк в операции хеш-таблицы. † |

**Тип результата LMX:** `@`.

```c
extern void * stbds_hmdel_key ( void * a , size_t elemsize , const void * key , size_t keysize , size_t keyoffset , int mode )
```

**Нативный результат:** `void *`.

**Форма вызова [`stbds_hmdel_key`](../seq.lm2#L5653):**

```lm2
seq\stb\stbds_hmdel_key(input_a input_elemsize input_key input_keysize input_keyoffset input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_ds.h:1512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1512)

Источник: [stb_ds.h:541](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L541) · [stb_ds.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L541)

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

**Форма вызова [`stbds_hmfree_func`](../seq.lm2#L5586):**

```lm2
seq\stb\stbds_hmfree_func(input_p input_elemsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_ds.h:1273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1273)

Источник: [stb_ds.h:536](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L536) · [stb_ds.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L536)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_f794267d886a135f"></a>
## `stbds_hmget_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@` | Память динамического массива или хеш-таблицы, используемая этой операцией. † |
| `elemsize` | `size_t` | Размер элемента массива или записи хеш-таблицы в байтах. † |
| `key` | `const_void_ptr` | Значение ключа для поиска, вставки или удаления записи хеш-таблицы. † |
| `keysize` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `mode` | `int` | Режим ключа или хранения строк в операции хеш-таблицы. † |

**Тип результата LMX:** `@`.

```c
extern void * stbds_hmget_key ( void * a , size_t elemsize , const void * key , size_t keysize , int mode )
```

**Нативный результат:** `void *`.

**Форма вызова [`stbds_hmget_key`](../seq.lm2#L5604):**

```lm2
seq\stb\stbds_hmget_key(input_a input_elemsize input_key input_keysize input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_ds.h:1362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1362)

Источник: [stb_ds.h:537](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L537) · [stb_ds.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L537)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_5ddb6bd12218d75c"></a>
## `stbds_hmget_key_ts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@` | Память динамического массива или хеш-таблицы, используемая этой операцией. † |
| `elemsize` | `size_t` | Размер элемента массива или записи хеш-таблицы в байтах. † |
| `key` | `const_void_ptr` | Значение ключа для поиска, вставки или удаления записи хеш-таблицы. † |
| `keysize` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `temp` | `@ptrdiff_t` | Временное место результата потокобезопасного поиска в хеш-таблице. † |
| `mode` | `int` | Режим ключа или хранения строк в операции хеш-таблицы. † |

**Тип результата LMX:** `@`.

```c
extern void * stbds_hmget_key_ts ( void * a , size_t elemsize , const void * key , size_t keysize , ptrdiff_t * temp , int mode )
```

**Нативный результат:** `void *`.

**Форма вызова [`stbds_hmget_key_ts`](../seq.lm2#L5633):**

```lm2
seq\stb\stbds_hmget_key_ts(input_a input_elemsize input_key input_keysize input_temp input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_ds.h:1327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1327)

Источник: [stb_ds.h:538](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L538) · [stb_ds.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L538)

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

**Форма вызова [`stbds_hminit_impl`](../seq.lm2#L5570):**

```lm2
seq\stb\stbds_hminit_impl(input_a input_elemsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_ds.h:1349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1349)

Источник: [stb_ds.h:543](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L543) · [stb_ds.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L543)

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

**Форма вызова [`stbds_hmput_default`](../seq.lm2#L5576):**

```lm2
seq\stb\stbds_hmput_default(input_a input_elemsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_ds.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1376)

Источник: [stb_ds.h:539](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L539) · [stb_ds.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L539)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_657ae7af41d95dd2"></a>
## `stbds_hmput_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@` | Память динамического массива или хеш-таблицы, используемая этой операцией. † |
| `elemsize` | `size_t` | Размер элемента массива или записи хеш-таблицы в байтах. † |
| `key` | `const_void_ptr` | Значение ключа для поиска, вставки или удаления записи хеш-таблицы. † |
| `keysize` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `mode` | `int` | Режим ключа или хранения строк в операции хеш-таблицы. † |

**Тип результата LMX:** `@`.

```c
extern void * stbds_hmput_key ( void * a , size_t elemsize , const void * key , size_t keysize , int mode )
```

**Нативный результат:** `void *`.

**Форма вызова [`stbds_hmput_key`](../seq.lm2#L5613):**

```lm2
seq\stb\stbds_hmput_key(input_a input_elemsize input_key input_keysize input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_ds.h:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1393)

Источник: [stb_ds.h:540](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L540) · [stb_ds.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L540)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_5bd3b03bb8fc2135"></a>
## `stbds_rand_seed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `size_t` | Начальное значение, примешиваемое к вычислению хеша. † |

```c
extern void stbds_rand_seed ( size_t seed )
```

для защиты от злоумышленников задайте в библиотеке случайное число, хотя бы time(), но лучше чем сильнее

**Нативный результат:** `void`.

**Форма вызова [`stbds_rand_seed`](../seq.lm2#L5758):**

```lm2
seq\stb\stbds_rand_seed(input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_ds.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-907)

Источник: [stb_ds.h:514](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L514) · [stb_ds.h:515](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L515)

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

**Форма вызова [`stbds_shmode_func`](../seq.lm2#L5721):**

```lm2
seq\stb\stbds_shmode_func(input_elemsize input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_ds.h:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1501)

Источник: [stb_ds.h:542](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L542) · [stb_ds.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L542)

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

**Форма вызова [`stbds_stralloc`](../seq.lm2#L5709):**

```lm2
seq\stb\stbds_stralloc(input_a input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_ds.h:1591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1591)

Источник: [stb_ds.h:523](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L523) · [stb_ds.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L523)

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

**Форма вызова [`stbds_strreset`](../seq.lm2#L5748):**

```lm2
seq\stb\stbds_strreset(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_ds.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1639)

Источник: [stb_ds.h:524](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L524) · [stb_ds.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L524)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_361fda3e73429a48"></a>
## `stbds_unit_tests`

### Аргументы

Без аргументов.

```c
extern void stbds_unit_tests ( void )
```

нужно #define STBDS_UNIT_TESTS, чтобы вызвать это

**Нативный результат:** `void`.

**Форма вызова [`stbds_unit_tests`](../seq.lm2#L5730):**

```lm2
seq\stb\stbds_unit_tests()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [stb_ds.h:1682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1682)

Источник: [stb_ds.h:526](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L526) · [stb_ds.h:527](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L527)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1a428404bb9918e3"></a>
## `stbhw_build_tileset_from_image`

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

создайте набор плиток из изображения, соответствующего шаблону, созданному этой библиотекой. (вы выделяете memory для stbhw_tileset, и function заполняет ее; memory для отдельных плиток — malloc()ed). возвращает ненулевое значение в случае успеха, 0 в случае ошибки.

**Нативный результат:** `int`.

**Форма вызова [`stbhw_build_tileset_from_image`](../image.lm2#L78490):**

```lm2
image\stb\stbhw_build_tileset_from_image(input_ts input_pixels input_stride_in_bytes input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_herringbone_wang_tile.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-882)

Источник: [stb_herringbone_wang_tile.h:179](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L179) · [stb_herringbone_wang_tile.h:183](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L183) · [stb_herringbone_wang_tile.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_herringbone_wang_tile.h#L183)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_88cde5c564e536f0"></a>
## `stbhw_free_tileset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ts` | `@stbhw_tileset` | Набор плиток Вана, внутренние выделения памяти которого освобождаются. † |

```c
STBHW_EXTERN void stbhw_free_tileset ( stbhw_tileset * ts )
```

бесплатно набор тайлов, созданный stbhw_build_tileset_from_image

**Нативный результат:** `void`.

**Форма вызова [`stbhw_free_tileset`](../image.lm2#L79654):**

```lm2
image\stb\stbhw_free_tileset(input_ts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_herringbone_wang_tile.h:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-950)

Источник: [stb_herringbone_wang_tile.h:186](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L186) · [stb_herringbone_wang_tile.h:187](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L187) · [stb_herringbone_wang_tile.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_herringbone_wang_tile.h#L187)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_8db19f06df79f425"></a>
## `stbhw_generate_image`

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

создать карту размером w * h пикселей (3-byte каждый) возвращает ненулевое значение в случае успеха, 0 в случае ошибки не является thread-safe (использует глобальную structure данных, чтобы избежать управления memory) взвешивание должно быть NULL, поскольку взвешивание, отличное от NULL, в настоящее время не проверено

**Нативный результат:** `int`.

**Форма вызова [`stbhw_generate_image`](../image.lm2#L78469):**

```lm2
image\stb\stbhw_generate_image(input_ts input_weighting input_pixels input_stride_in_bytes input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_herringbone_wang_tile.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-702)

Источник: [stb_herringbone_wang_tile.h:189](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L189) · [stb_herringbone_wang_tile.h:193](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L193) · [stb_herringbone_wang_tile.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_herringbone_wang_tile.h#L193)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_cacd7946fdd106cd"></a>
## `stbhw_get_last_error`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
STBHW_EXTERN const char * stbhw_get_last_error ( void )
```

возвращает описание последней ошибки, вызванной любой function (не thread-safe)

**Нативный результат:** `const char *`.

**Форма вызова [`stbhw_get_last_error`](../image.lm2#L79481):**

```lm2
image\stb\stbhw_get_last_error()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [stb_herringbone_wang_tile.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-357)

Источник: [stb_herringbone_wang_tile.h:176](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L176) · [stb_herringbone_wang_tile.h:177](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L177)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_0853a51ca9ccf512"></a>
## `stbhw_get_template_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@stbhw_config` | Настройки шаблона плиток Вана ёлочного размещения. † |
| `w` | `@int` | Место возврата требуемой ширины изображения шаблона. † |
| `h` | `@int` | Место возврата требуемой высоты изображения шаблона. † |

```c
STBHW_EXTERN void stbhw_get_template_size ( stbhw_config * c , int * w , int * h )
```

вычисляет размер, необходимый для изображения шаблона

**Нативный результат:** `void`.

**Форма вызова [`stbhw_get_template_size`](../image.lm2#L78427):**

```lm2
image\stb\stbhw_get_template_size(input_c input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_herringbone_wang_tile.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-487)

Источник: [stb_herringbone_wang_tile.h:247](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L247) · [stb_herringbone_wang_tile.h:248](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L248) · [stb_herringbone_wang_tile.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_herringbone_wang_tile.h#L248)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_d6e525df10f9f125"></a>
## `stbhw_make_template`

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

генерирует изображение шаблона, предполагая, что данные имеют длину 3*w*h byte, format RGB

**Нативный результат:** `int`.

**Форма вызова [`stbhw_make_template`](../image.lm2#L78446):**

```lm2
image\stb\stbhw_make_template(input_c input_data input_w input_h input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_herringbone_wang_tile.h:1184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-1184)

Источник: [stb_herringbone_wang_tile.h:250](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L250) · [stb_herringbone_wang_tile.h:251](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L251) · [stb_herringbone_wang_tile.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_herringbone_wang_tile.h#L251)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_0648a58f911d6bc7"></a>
## `stbi_convert_iphone_png_to_rgb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flag_true_if_should_convert` | `int` | Признак преобразования пикселей PNG iPhone к обычному порядку RGB. † |

```c
STBIDEF void stbi_convert_iphone_png_to_rgb ( int flag_true_if_should_convert )
```

указать, следует ли нам обрабатывать изображения iPhone обратно в канонический format или просто передавать их через "as-is"

**Нативный результат:** `void`.

**Форма вызова [`stbi_convert_iphone_png_to_rgb`](../image.lm2#L77244):**

```lm2
image\stb\stbi_convert_iphone_png_to_rgb(input_flag_true_if_should_convert)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:5082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-5082)

Источник: [stb_image.h:577](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L577) · [stb_image.h:579](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L579) · [stb_image.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L579)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_convert_iphone_png_to_rgb](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L579)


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

**Форма вызова [`stbi_convert_iphone_png_to_rgb_thread`](../image.lm2#L77249):**

```lm2
image\stb\stbi_convert_iphone_png_to_rgb_thread(input_flag_true_if_should_convert)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:5100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-5100)

Источник: [stb_image.h:588](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L588) · [stb_image.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L588)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_convert_iphone_png_to_rgb_thread](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L588)


<a id="method-capi_da7cb34b0f3634d0"></a>
## `stbi_convert_wchar_to_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@char` | Целевой байтовый буфер UTF-8. † |
| `bufferlen` | `size_t` | Длина или размер данных, на которые ссылается `buffer`. † |
| `input` | `const_wchar_t_ptr` | Входные данные, используемые операцией. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_convert_wchar_to_utf8 ( char * buffer , size_t bufferlen , const wchar_t * input )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_convert_wchar_to_utf8`](../image.lm2#L78273):**

```lm2
image\stb\stbi_convert_wchar_to_utf8(input_buffer input_bufferlen input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1389)

Источник: [stb_image.h:479](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L479) · [stb_image.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L479)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_convert_wchar_to_utf8](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L479)


<a id="method-capi_9faf0fed717456d1"></a>
## `stbi_failure_reason`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
STBIDEF const char * stbi_failure_reason ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`stbi_failure_reason`](../image.lm2#L79486):**

```lm2
image\stb\stbi_failure_reason()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [stb_image.h:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1033)

Источник: [stb_image.h:530](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L530)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_failure_reason](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L530)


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

**Форма вызова [`stbi_flip_vertically_on_write`](../image.lm2#L77289):**

```lm2
image\stb\stbi_flip_vertically_on_write(input_flip_boolean)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-296)

Источник: [stb_image_write.h:227](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L227) · [stb_image_write.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L227)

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

**Форма вызова [`stbi_hdr_to_ldr_gamma`](../image.lm2#L77216):**

```lm2
image\stb\stbi_hdr_to_ldr_gamma(input_gamma)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1644)

Источник: [stb_image.h:510](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L510)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_hdr_to_ldr_gamma](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L510)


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

**Форма вызова [`stbi_hdr_to_ldr_scale`](../image.lm2#L77229):**

```lm2
image\stb\stbi_hdr_to_ldr_scale(input_scale)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1645)

Источник: [stb_image.h:511](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L511)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_hdr_to_ldr_scale](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L511)


<a id="method-capi_9f0f827715e7044d"></a>
## `stbi_image_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `retval_from_stbi_load` | `@` | Память изображения, ранее возвращённая функцией загрузки stb. † |

```c
STBIDEF void stbi_image_free ( void * retval_from_stbi_load )
```

освободите загруженное изображение -- это всего лишь free()

**Нативный результат:** `void`.

**Форма вызова [`stbi_image_free`](../image.lm2#L79543):**

```lm2
image\stb\stbi_image_free(input_retval_from_stbi_load)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1164)

Источник: [stb_image.h:532](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L532) · [stb_image.h:533](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L533) · [stb_image.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L533)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_image_free](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L533)


<a id="method-capi_924ba7fe92dcc409"></a>
## `stbi_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `comp` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_info ( char const * filename , int * x , int * y , int * comp )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_info`](../image.lm2#L77666):**

```lm2
image\stb\stbi_info(input_filename input_x input_y input_comp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:7449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7449)

Источник: [stb_image.h:564](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L564)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_info](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L564)


<a id="method-capi_8ffb8d0cef572122"></a>
## `stbi_info2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `stbi_info_res`.

```c
STBIDEF stbi_info_res stbi_info2 ( char const * filename )
```

**Нативный результат:** `stbi_info_res`.

**Форма вызова [`stbi_info2`](../image.lm2#L77187):**

```lm2
image\stb\stbi_info2(input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:7470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7470)

Источник: [stb_image.h:553](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L553)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_info2](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L553)


<a id="method-capi_ed6f87da2f145640"></a>
## `stbi_info2_from_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `clbk` | `@stbi_io_callbacks_const` | Обработчики, предоставляющие входные данные декодеру изображения. † |
| `user` | `@` | Контекст приложения, передаваемый обработчикам декодирования изображения. † |

**Тип результата LMX:** `stbi_info_res`.

```c
STBIDEF stbi_info_res stbi_info2_from_callbacks ( stbi_io_callbacks const * clbk , void * user )
```

**Нативный результат:** `stbi_info_res`.

**Форма вызова [`stbi_info2_from_callbacks`](../image.lm2#L78519):**

```lm2
image\stb\stbi_info2_from_callbacks(input_clbk input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:7542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7542)

Источник: [stb_image.h:550](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L550)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_info2_from_callbacks](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L550)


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

**Форма вызова [`stbi_info2_from_file`](../image.lm2#L79567):**

```lm2
image\stb\stbi_info2_from_file(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:7484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7484)

Источник: [stb_image.h:554](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L554)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_info2_from_file](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L554)


<a id="method-capi_208e4a6c1cac3d19"></a>
## `stbi_info2_from_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@stbi_uc_const` | Закодированные байты изображения, передаваемые из памяти. † |
| `len` | `int` | Длина закодированных входных данных изображения в байтах. † |

**Тип результата LMX:** `stbi_info_res`.

```c
STBIDEF stbi_info_res stbi_info2_from_memory ( stbi_uc const * buffer , int len )
```

**Нативный результат:** `stbi_info_res`.

**Форма вызова [`stbi_info2_from_memory`](../image.lm2#L78624):**

```lm2
image\stb\stbi_info2_from_memory(input_buffer input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:7535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7535)

Источник: [stb_image.h:549](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L549) · [stb_image.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L549)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_info2_from_memory](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L549)


<a id="method-capi_9c7079c3f82437d7"></a>
## `stbi_info_from_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `clbk` | `@stbi_io_callbacks_const` | Обработчики, предоставляющие входные данные декодеру изображения. † |
| `user` | `@` | Контекст приложения, передаваемый обработчикам декодирования изображения. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `comp` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_info_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * comp )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_info_from_callbacks`](../image.lm2#L78537):**

```lm2
image\stb\stbi_info_from_callbacks(input_clbk input_user input_x input_y input_comp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:7525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7525)

Источник: [stb_image.h:559](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L559)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_info_from_callbacks](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L559)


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

**Форма вызова [`stbi_info_from_file`](../image.lm2#L77848):**

```lm2
image\stb\stbi_info_from_file(input_f input_x input_y input_comp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:7459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7459)

Источник: [stb_image.h:565](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L565)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_info_from_file](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L565)


<a id="method-capi_12797a4bed6a8c3c"></a>
## `stbi_info_from_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@stbi_uc_const` | Закодированные байты изображения, передаваемые из памяти. † |
| `len` | `int` | Длина закодированных входных данных изображения в байтах. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `comp` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_info_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * comp )
```

получить размеры и компоненты изображения без полного декодирования (старый API)

**Нативный результат:** `int`.

**Форма вызова [`stbi_info_from_memory`](../image.lm2#L78643):**

```lm2
image\stb\stbi_info_from_memory(input_buffer input_len input_x input_y input_comp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:7518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7518)

Источник: [stb_image.h:557](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L557) · [stb_image.h:558](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L558) · [stb_image.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L558)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_info_from_memory](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L558)


<a id="method-capi_3889ece2565c1dea"></a>
## `stbi_is_16_bit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_is_16_bit ( char const * filename )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_is_16_bit`](../image.lm2#L77173):**

```lm2
image\stb\stbi_is_16_bit(input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:7495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7495)

Источник: [stb_image.h:566](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L566)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_is_16_bit](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L566)


<a id="method-capi_d373e22fe50229ee"></a>
## `stbi_is_16_bit_from_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `clbk` | `@stbi_io_callbacks_const` | Обработчики, предоставляющие входные данные декодеру изображения. † |
| `user` | `@` | Контекст приложения, передаваемый обработчикам декодирования изображения. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_is_16_bit_from_callbacks ( stbi_io_callbacks const * clbk , void * user )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_is_16_bit_from_callbacks`](../image.lm2#L78502):**

```lm2
image\stb\stbi_is_16_bit_from_callbacks(input_clbk input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:7558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7558)

Источник: [stb_image.h:561](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L561)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_is_16_bit_from_callbacks](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L561)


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

**Форма вызова [`stbi_is_16_bit_from_file`](../image.lm2#L79553):**

```lm2
image\stb\stbi_is_16_bit_from_file(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:7505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7505)

Источник: [stb_image.h:567](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L567)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_is_16_bit_from_file](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L567)


<a id="method-capi_8bff1819179428f3"></a>
## `stbi_is_16_bit_from_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@stbi_uc_const` | Закодированные байты изображения, передаваемые из памяти. † |
| `len` | `int` | Длина закодированных входных данных изображения в байтах. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_is_16_bit_from_memory ( stbi_uc const * buffer , int len )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_is_16_bit_from_memory`](../image.lm2#L78607):**

```lm2
image\stb\stbi_is_16_bit_from_memory(input_buffer input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:7549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7549)

Источник: [stb_image.h:560](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L560) · [stb_image.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L560)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_is_16_bit_from_memory](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L560)


<a id="method-capi_5957a98128561320"></a>
## `stbi_is_hdr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_is_hdr ( char const * filename )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_is_hdr`](../image.lm2#L77178):**

```lm2
image\stb\stbi_is_hdr(input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1592)

Источник: [stb_image.h:523](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L523)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_is_hdr](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L523)


<a id="method-capi_8b9b91bed27dff0c"></a>
## `stbi_is_hdr_from_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `clbk` | `@stbi_io_callbacks_const` | Обработчики, предоставляющие входные данные декодеру изображения. † |
| `user` | `@` | Контекст приложения, передаваемый обработчикам декодирования изображения. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_is_hdr_from_callbacks ( stbi_io_callbacks const * clbk , void * user )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_is_hdr_from_callbacks`](../image.lm2#L78508):**

```lm2
image\stb\stbi_is_hdr_from_callbacks(input_clbk input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1619)

Источник: [stb_image.h:520](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L520)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_is_hdr_from_callbacks](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L520)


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

**Форма вызова [`stbi_is_hdr_from_file`](../image.lm2#L79558):**

```lm2
image\stb\stbi_is_hdr_from_file(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1603)

Источник: [stb_image.h:524](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L524)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_is_hdr_from_file](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L524)


<a id="method-capi_8b38869fa315f23e"></a>
## `stbi_is_hdr_from_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@stbi_uc_const` | Закодированные байты изображения, передаваемые из памяти. † |
| `len` | `int` | Длина закодированных входных данных изображения в байтах. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_is_hdr_from_memory ( stbi_uc const * buffer , int len )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_is_hdr_from_memory`](../image.lm2#L78613):**

```lm2
image\stb\stbi_is_hdr_from_memory(input_buffer input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1578)

Источник: [stb_image.h:521](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L521) · [stb_image.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L521)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_is_hdr_from_memory](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L521)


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

**Форма вызова [`stbi_ldr_to_hdr_gamma`](../image.lm2#L77221):**

```lm2
image\stb\stbi_ldr_to_hdr_gamma(input_gamma)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1638)

Источник: [stb_image.h:515](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L515)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_ldr_to_hdr_gamma](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L515)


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

**Форма вызова [`stbi_ldr_to_hdr_scale`](../image.lm2#L77234):**

```lm2
image\stb\stbi_ldr_to_hdr_scale(input_scale)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1639)

Источник: [stb_image.h:516](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L516)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_ldr_to_hdr_scale](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L516)


<a id="method-capi_ef4d228ee73a8300"></a>
## `stbi_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@stbi_uc`.

```c
STBIDEF stbi_uc * stbi_load ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Нативный результат:** `stbi_uc *`.

**Форма вызова [`stbi_load`](../image.lm2#L77701):**

```lm2
image\stb\stbi_load(input_filename input_x input_y input_channels_in_file input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1424)

Источник: [stb_image.h:469](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L469)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_load](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L469)


<a id="method-capi_f3d1c88d30a1d8ac"></a>
## `stbi_load_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@stbi_us`.

```c
STBIDEF stbi_us * stbi_load_16 ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Нативный результат:** `stbi_us *`.

**Форма вызова [`stbi_load_16`](../image.lm2#L77718):**

```lm2
image\stb\stbi_load_16(input_filename input_x input_y input_channels_in_file input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1454)

Источник: [stb_image.h:491](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L491)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_load_16](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L491)


<a id="method-capi_52b404e7dfec095c"></a>
## `stbi_load_16_from_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `clbk` | `@stbi_io_callbacks_const` | Обработчики, предоставляющие входные данные декодеру изображения. † |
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

**Форма вызова [`stbi_load_16_from_callbacks`](../image.lm2#L78595):**

```lm2
image\stb\stbi_load_16_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1474)

Источник: [stb_image.h:488](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L488)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_load_16_from_callbacks](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L488)


<a id="method-capi_1a22a48a124f22b0"></a>
## `stbi_load_16_from_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@stbi_uc_const` | Закодированные байты изображения, передаваемые из памяти. † |
| `len` | `int` | Длина закодированных входных данных изображения в байтах. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@stbi_us`.

```c
STBIDEF stbi_us * stbi_load_16_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )
```

/////////////////////////////////

16-bit на канал интерфейс

**Нативный результат:** `stbi_us *`.

**Форма вызова [`stbi_load_16_from_memory`](../image.lm2#L78704):**

```lm2
image\stb\stbi_load_16_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1467)

Источник: [stb_image.h:482](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L482) · [stb_image.h:487](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L487) · [stb_image.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L487)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_load_16_from_memory](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L487)


<a id="method-capi_63f4398042afd023"></a>
## `stbi_load_from_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `clbk` | `@stbi_io_callbacks_const` | Обработчики, предоставляющие входные данные декодеру изображения. † |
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

**Форма вызова [`stbi_load_from_callbacks`](../image.lm2#L78576):**

```lm2
image\stb\stbi_load_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1491)

Источник: [stb_image.h:466](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L466)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_load_from_callbacks](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L466)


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

**Форма вызова [`stbi_load_from_file`](../image.lm2#L77883):**

```lm2
image\stb\stbi_load_from_file(input_f input_x input_y input_channels_in_file input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1434)

Источник: [stb_image.h:470](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L470)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_load_from_file](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L470)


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

**Форма вызова [`stbi_load_from_file_16`](../image.lm2#L77900):**

```lm2
image\stb\stbi_load_from_file_16(input_f input_x input_y input_channels_in_file input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1444)

Источник: [stb_image.h:492](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L492)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_load_from_file_16](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L492)


<a id="method-capi_063ce5573bf961ee"></a>
## `stbi_load_from_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@stbi_uc_const` | Закодированные байты изображения, передаваемые из памяти. † |
| `len` | `int` | Длина закодированных входных данных изображения в байтах. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@stbi_uc`.

```c
STBIDEF stbi_uc * stbi_load_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )
```

/////////////////////////////////

8-bit на канал интерфейс

**Нативный результат:** `stbi_uc *`.

**Форма вызова [`stbi_load_from_memory`](../image.lm2#L78684):**

```lm2
image\stb\stbi_load_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1484)

Источник: [stb_image.h:460](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L460) · [stb_image.h:465](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L465) · [stb_image.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L465)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_load_from_memory](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L465)


<a id="method-capi_b5b10c442ca2b571"></a>
## `stbi_load_gif_from_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@stbi_uc_const` | Закодированные байты изображения, передаваемые из памяти. † |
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

для stbi_load_from_file pointer файла остается сразу после изображения

**Нативный результат:** `stbi_uc *`.

**Форма вызова [`stbi_load_gif_from_memory`](../image.lm2#L78729):**

```lm2
image\stb\stbi_load_gif_from_memory(input_buffer input_len input_delays input_x input_y input_z input_comp input_req_comp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1502)

Источник: [stb_image.h:471](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L471) · [stb_image.h:475](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L475) · [stb_image.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L475)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_load_gif_from_memory](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L475)


<a id="method-capi_e47d197b591ac2dc"></a>
## `stbi_loadf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@float`.

```c
STBIDEF float * stbi_loadf ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Нативный результат:** `float *`.

**Форма вызова [`stbi_loadf`](../image.lm2#L77684):**

```lm2
image\stb\stbi_loadf(input_filename input_x input_y input_channels_in_file input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1551)

Источник: [stb_image.h:504](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L504)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_loadf](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L504)


<a id="method-capi_16e530e2fafb691d"></a>
## `stbi_loadf_from_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `clbk` | `@stbi_io_callbacks_const` | Обработчики, предоставляющие входные данные декодеру изображения. † |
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

**Форма вызова [`stbi_loadf_from_callbacks`](../image.lm2#L78557):**

```lm2
image\stb\stbi_loadf_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1540)

Источник: [stb_image.h:501](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L501)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_loadf_from_callbacks](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L501)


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

**Форма вызова [`stbi_loadf_from_file`](../image.lm2#L77866):**

```lm2
image\stb\stbi_loadf_from_file(input_f input_x input_y input_channels_in_file input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1561)

Источник: [stb_image.h:505](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L505)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_loadf_from_file](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L505)


<a id="method-capi_2ecb151984dd9342"></a>
## `stbi_loadf_from_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@stbi_uc_const` | Закодированные байты изображения, передаваемые из памяти. † |
| `len` | `int` | Длина закодированных входных данных изображения в байтах. † |
| `x` | `@int` | Место для ширины декодированного изображения. † |
| `y` | `@int` | Место для высоты декодированного изображения. † |
| `channels_in_file` | `@int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `desired_channels` | `int` | Требуемое количество каналов декодированного изображения. † |

**Тип результата LMX:** `@float`.

```c
STBIDEF float * stbi_loadf_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )
```

/////////////////////////////////

float-поканальный интерфейс

**Нативный результат:** `float *`.

**Форма вызова [`stbi_loadf_from_memory`](../image.lm2#L78664):**

```lm2
image\stb\stbi_loadf_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1533)

Источник: [stb_image.h:495](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L495) · [stb_image.h:500](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L500) · [stb_image.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L500)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_loadf_from_memory](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L500)


<a id="method-capi_f6a8bf57c199493f"></a>
## `stbi_set_flip_vertically_on_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flag_true_if_should_flip` | `int` | Признак вертикального переворота декодированных изображений. † |

```c
STBIDEF void stbi_set_flip_vertically_on_load ( int flag_true_if_should_flip )
```

переверните изображение по вертикали, чтобы первый пиксель в выходном array был внизу слева

**Нативный результат:** `void`.

**Форма вызова [`stbi_set_flip_vertically_on_load`](../image.lm2#L77258):**

```lm2
image\stb\stbi_set_flip_vertically_on_load(input_flag_true_if_should_flip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1179)

Источник: [stb_image.h:581](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L581) · [stb_image.h:582](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L582) · [stb_image.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L582)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_set_flip_vertically_on_load](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L582)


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

**Форма вызова [`stbi_set_flip_vertically_on_load_thread`](../image.lm2#L77263):**

```lm2
image\stb\stbi_set_flip_vertically_on_load_thread(input_flag_true_if_should_flip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1189)

Источник: [stb_image.h:589](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L589) · [stb_image.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L589)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_set_flip_vertically_on_load_thread](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L589)


<a id="method-capi_fe812cfdf83974c7"></a>
## `stbi_set_unpremultiply_on_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flag_true_if_should_unpremultiply` | `int` | Признак восстановления цветовых каналов, предварительно умноженных на альфа, при загрузке. † |

```c
STBIDEF void stbi_set_unpremultiply_on_load ( int flag_true_if_should_unpremultiply )
```

для format изображений, в которых явно указано, что у них предварительно умножена альфа, мы просто возвращаем цвета, хранящиеся в файле. установите этот flag, чтобы принудительно отменить предварительное умножение. результаты не определены, если переполнение без предварительного умножения.

**Нативный результат:** `void`.

**Форма вызова [`stbi_set_unpremultiply_on_load`](../image.lm2#L77273):**

```lm2
image\stb\stbi_set_unpremultiply_on_load(input_flag_true_if_should_unpremultiply)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:5077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-5077)

Источник: [stb_image.h:572](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L572) · [stb_image.h:575](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L575) · [stb_image.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L575)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_set_unpremultiply_on_load](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L575)


<a id="method-capi_ef438d1748b09964"></a>
## `stbi_set_unpremultiply_on_load_thread`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flag_true_if_should_unpremultiply` | `int` | Признак восстановления цветовых каналов, предварительно умноженных на альфа, при загрузке. † |

```c
STBIDEF void stbi_set_unpremultiply_on_load_thread ( int flag_true_if_should_unpremultiply )
```

как указано выше, но применяется только к изображениям, загруженным в thread, вызывающий function. Эта function доступна только в том случае, если ваш compiler поддерживает локальные переменные thread; вызов его не сможет связать, если ваш compiler этого не сделает

**Нативный результат:** `void`.

**Форма вызова [`stbi_set_unpremultiply_on_load_thread`](../image.lm2#L77281):**

```lm2
image\stb\stbi_set_unpremultiply_on_load_thread(input_flag_true_if_should_unpremultiply)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:5094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-5094)

Источник: [stb_image.h:584](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L584) · [stb_image.h:587](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L587) · [stb_image.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L587)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_set_unpremultiply_on_load_thread](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L587)


<a id="method-capi_e7dac00cd0de75cd"></a>
## `stbi_write_bmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const_void_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_bmp ( char const * filename , int w , int h , int comp , const void * data )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_bmp`](../image.lm2#L77481):**

```lm2
image\stb\stbi_write_bmp(input_filename input_w input_h input_comp input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-624)

Источник: [stb_image_write.h:199](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L199)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_fe87935f800455ea"></a>
## `stbi_write_bmp_strided`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const_void_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_bmp_strided ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_bmp_strided`](../image.lm2#L77530):**

```lm2
image\stb\stbi_write_bmp_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-613)

Источник: [stb_image_write.h:204](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L204)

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
| `data` | `const_void_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_bmp_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_bmp_strided_to_func`](../image.lm2#L78845):**

```lm2
image\stb\stbi_write_bmp_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-599)

Источник: [stb_image_write.h:222](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L222)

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
| `data` | `const_void_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_bmp_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_bmp_to_func`](../image.lm2#L78791):**

```lm2
image\stb\stbi_write_bmp_to_func(input_func input_context input_w input_h input_comp input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-607)

Источник: [stb_image_write.h:217](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L217)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_3abea94ea4efe8b4"></a>
## `stbi_write_hdr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const_float_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_hdr ( char const * filename , int w , int h , int comp , const float * data )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_hdr`](../image.lm2#L77443):**

```lm2
image\stb\stbi_write_hdr(input_filename input_w input_h input_comp input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-972)

Источник: [stb_image_write.h:201](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L201)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_2150fc436d2c35e5"></a>
## `stbi_write_hdr_strided`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const_float_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_hdr_strided ( char const * filename , int w , int h , int comp , const float * data , ptrdiff_t stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_hdr_strided`](../image.lm2#L77463):**

```lm2
image\stb\stbi_write_hdr_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-961)

Источник: [stb_image_write.h:206](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L206)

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
| `data` | `const_float_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_hdr_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const float * data , ptrdiff_t stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_hdr_strided_to_func`](../image.lm2#L78771):**

```lm2
image\stb\stbi_write_hdr_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-946)

Источник: [stb_image_write.h:224](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L224)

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
| `data` | `const_float_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_hdr_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const float * data )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_hdr_to_func`](../image.lm2#L78749):**

```lm2
image\stb\stbi_write_hdr_to_func(input_func input_context input_w input_h input_comp input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-954)

Источник: [stb_image_write.h:219](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L219)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4ce20466e35d80b5"></a>
## `stbi_write_jpg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `x` | `int` | Ширина исходного изображения JPEG в пикселях. † |
| `y` | `int` | Высота исходного изображения JPEG в пикселях. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const_void_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |
| `quality` | `int` | Запрошенное качество кодирования JPEG. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_jpg ( char const * filename , int x , int y , int comp , const void * data , int quality )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_jpg`](../image.lm2#L77510):**

```lm2
image\stb\stbi_write_jpg(input_filename input_x input_y input_comp input_data input_quality)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:1825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1825)

Источник: [stb_image_write.h:202](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L202) · [stb_image_write.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L202)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_51941b5f51f8bb98"></a>
## `stbi_write_jpg_strided`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `x` | `int` | Ширина исходного изображения JPEG в пикселях. † |
| `y` | `int` | Высота исходного изображения JPEG в пикселях. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const_void_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |
| `quality` | `int` | Запрошенное качество кодирования JPEG. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_jpg_strided ( char const * filename , int x , int y , int comp , const void * data , ptrdiff_t stride_in_bytes , int quality )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_jpg_strided`](../image.lm2#L77572):**

```lm2
image\stb\stbi_write_jpg_strided(input_filename input_x input_y input_comp input_data input_stride_in_bytes input_quality)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:1814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1814)

Источник: [stb_image_write.h:207](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L207) · [stb_image_write.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L207)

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
| `data` | `const_void_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |
| `quality` | `int` | Запрошенное качество кодирования JPEG. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_jpg_strided_to_func ( stbi_write_func * func , void * context , int x , int y , int comp , const void * data , ptrdiff_t stride_in_bytes , int quality )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_jpg_strided_to_func`](../image.lm2#L78891):**

```lm2
image\stb\stbi_write_jpg_strided_to_func(input_func input_context input_x input_y input_comp input_data input_stride_in_bytes input_quality)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:1800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1800)

Источник: [stb_image_write.h:225](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L225) · [stb_image_write.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L225)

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
| `data` | `const_void_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |
| `quality` | `int` | Запрошенное качество кодирования JPEG. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_jpg_to_func ( stbi_write_func * func , void * context , int x , int y , int comp , const void * data , int quality )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_jpg_to_func`](../image.lm2#L78823):**

```lm2
image\stb\stbi_write_jpg_to_func(input_func input_context input_x input_y input_comp input_data input_quality)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:1808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1808)

Источник: [stb_image_write.h:220](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L220) · [stb_image_write.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L220)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_76cc157f49b4c6ed"></a>
## `stbi_write_png`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const_void_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_png ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_png`](../image.lm2#L77540):**

```lm2
image\stb\stbi_write_png(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:1403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1403)

Источник: [stb_image_write.h:198](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L198)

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
| `data` | `const_void_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_png_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_png_to_func`](../image.lm2#L78856):**

```lm2
image\stb\stbi_write_png_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:1419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1419)

Источник: [stb_image_write.h:216](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L216)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_0148f501eb511ee9"></a>
## `stbi_write_tga`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const_void_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_tga ( char const * filename , int w , int h , int comp , const void * data )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_tga`](../image.lm2#L77490):**

```lm2
image\stb\stbi_write_tga(input_filename input_w input_h input_comp input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-737)

Источник: [stb_image_write.h:200](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L200)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_2f0fb5a827958057"></a>
## `stbi_write_tga_strided`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `w` | `int` | Ширина изображения, обрабатываемого операцией. † |
| `h` | `int` | Высота изображения, обрабатываемого операцией. † |
| `comp` | `int` | Количество компонентов или каналов, сообщаемое или используемое для изображения. † |
| `data` | `const_void_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_tga_strided ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_tga_strided`](../image.lm2#L77550):**

```lm2
image\stb\stbi_write_tga_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-726)

Источник: [stb_image_write.h:205](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L205)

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
| `data` | `const_void_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |
| `stride_in_bytes` | `ptrdiff_t` | Расстояние в байтах между соседними строками изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_tga_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_tga_strided_to_func`](../image.lm2#L78867):**

```lm2
image\stb\stbi_write_tga_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-712)

Источник: [stb_image_write.h:223](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L223)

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
| `data` | `const_void_ptr` | Пиксели изображения, передаваемые записывателю изображения. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbi_write_tga_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_write_tga_to_func`](../image.lm2#L78801):**

```lm2
image\stb\stbi_write_tga_to_func(input_func input_context input_w input_h input_comp input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-720)

Источник: [stb_image_write.h:218](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L218)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_a9e633ae3dc3039a"></a>
## `stbi_zlib_decode_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obuffer` | `@char` | Целевой буфер распакованных байтов. † |
| `olen` | `int` | Вместимость целевого буфера распаковки. † |
| `ibuffer` | `const_char_ptr` | Входные сжатые байты zlib или чистого DEFLATE. † |
| `ilen` | `int` | Длина сжатых входных данных в байтах. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_zlib_decode_buffer ( char * obuffer , int olen , const char * ibuffer , int ilen )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_zlib_decode_buffer`](../image.lm2#L78251):**

```lm2
image\stb\stbi_zlib_decode_buffer(input_obuffer input_olen input_ibuffer input_ilen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:596](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L596) · [stb_image.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L596)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_zlib_decode_buffer](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L596)


<a id="method-capi_6769853cc17a587f"></a>
## `stbi_zlib_decode_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_char_ptr` | Входные сжатые байты zlib или чистого DEFLATE. † |
| `len` | `int` | Длина сжатых входных данных в байтах. † |
| `outlen` | `@int` | Место возврата количества распакованных байтов. † |

**Тип результата LMX:** `@char`.

```c
STBIDEF char * stbi_zlib_decode_malloc ( const char * buffer , int len , int * outlen )
```

**Нативный результат:** `char *`.

**Форма вызова [`stbi_zlib_decode_malloc`](../image.lm2#L77621):**

```lm2
image\stb\stbi_zlib_decode_malloc(input_buffer input_len input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:595](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L595) · [stb_image.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L595)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_zlib_decode_malloc](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L595)


<a id="method-capi_ea955e0063a4c42e"></a>
## `stbi_zlib_decode_malloc_guesssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_char_ptr` | Входные сжатые байты zlib или чистого DEFLATE. † |
| `len` | `int` | Длина сжатых входных данных в байтах. † |
| `initial_size` | `int` | Начальный размер выделения для растущего буфера распаковки. † |
| `outlen` | `@int` | Место возврата количества распакованных байтов. † |

**Тип результата LMX:** `@char`.

```c
STBIDEF char * stbi_zlib_decode_malloc_guesssize ( const char * buffer , int len , int initial_size , int * outlen )
```

Клиент ZLIB — используется PNG, доступен для других целей.

**Нативный результат:** `char *`.

**Форма вызова [`stbi_zlib_decode_malloc_guesssize`](../image.lm2#L77589):**

```lm2
image\stb\stbi_zlib_decode_malloc_guesssize(input_buffer input_len input_initial_size input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:4600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-4600)

Источник: [stb_image.h:591](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L591) · [stb_image.h:593](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L593) · [stb_image.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L593)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_zlib_decode_malloc_guesssize](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L593)


<a id="method-capi_c66a0c5218e9642b"></a>
## `stbi_zlib_decode_malloc_guesssize_headerflag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_char_ptr` | Входные сжатые байты zlib или чистого DEFLATE. † |
| `len` | `int` | Длина сжатых входных данных в байтах. † |
| `initial_size` | `int` | Начальный размер выделения для растущего буфера распаковки. † |
| `outlen` | `@int` | Место возврата количества распакованных байтов. † |
| `parse_header` | `int` | Признак разбора заголовка zlib вокруг потока DEFLATE. † |

**Тип результата LMX:** `@char`.

```c
STBIDEF char * stbi_zlib_decode_malloc_guesssize_headerflag ( const char * buffer , int len , int initial_size , int * outlen , int parse_header )
```

**Нативный результат:** `char *`.

**Форма вызова [`stbi_zlib_decode_malloc_guesssize_headerflag`](../image.lm2#L77607):**

```lm2
image\stb\stbi_zlib_decode_malloc_guesssize_headerflag(input_buffer input_len input_initial_size input_outlen input_parse_header)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:4621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-4621)

Источник: [stb_image.h:594](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L594) · [stb_image.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L594)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_zlib_decode_malloc_guesssize_headerflag](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L594)


<a id="method-capi_8762bef6a229dccd"></a>
## `stbi_zlib_decode_noheader_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obuffer` | `@char` | Целевой буфер распакованных байтов. † |
| `olen` | `int` | Вместимость целевого буфера распаковки. † |
| `ibuffer` | `const_char_ptr` | Входные сжатые байты zlib или чистого DEFLATE. † |
| `ilen` | `int` | Длина сжатых входных данных в байтах. † |

**Тип результата LMX:** `int`.

```c
STBIDEF int stbi_zlib_decode_noheader_buffer ( char * obuffer , int olen , const char * ibuffer , int ilen )
```

**Нативный результат:** `int`.

**Форма вызова [`stbi_zlib_decode_noheader_buffer`](../image.lm2#L78259):**

```lm2
image\stb\stbi_zlib_decode_noheader_buffer(input_obuffer input_olen input_ibuffer input_ilen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image.h:4664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-4664)

Источник: [stb_image.h:599](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L599) · [stb_image.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L599)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_zlib_decode_noheader_buffer](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L599)


<a id="method-capi_c9689ef6f7256d9e"></a>
## `stbi_zlib_decode_noheader_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_char_ptr` | Входные сжатые байты zlib или чистого DEFLATE. † |
| `len` | `int` | Длина сжатых входных данных в байтах. † |
| `outlen` | `@int` | Место возврата количества распакованных байтов. † |

**Тип результата LMX:** `@char`.

```c
STBIDEF char * stbi_zlib_decode_noheader_malloc ( const char * buffer , int len , int * outlen )
```

**Нативный результат:** `char *`.

**Форма вызова [`stbi_zlib_decode_noheader_malloc`](../image.lm2#L77628):**

```lm2
image\stb\stbi_zlib_decode_noheader_malloc(input_buffer input_len input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:598](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L598) · [stb_image.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L598)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_zlib_decode_noheader_malloc](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L598)


<a id="method-capi_3af6b0963c29cc16"></a>
## `stbir_build_samplers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |

**Тип результата LMX:** `int`.

```c
STBIRDEF int stbir_build_samplers ( STBIR_RESIZE * resize )
```

===============================================================

=========================================================== Вы можете вызвать build_samplers, чтобы предварительно построить все внутренние данные, которые нам нужны для повторной выборки.
Затем, если вы вызовете resize_extended много раз с одним и тем же размером, вы заплатите стоимость только один раз.
Если вы позвоните build_samplers, в конечном итоге вам придется позвонить free_samplers.
--------------------------------

При этом создаются сэмплеры и выполняется одно распределение.

**Нативный результат:** `int`.

**Форма вызова [`stbir_build_samplers`](../image.lm2#L79578):**

```lm2
image\stb\stbir_build_samplers(input_resize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:10019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10019)

Источник: [stb_image_resize2.h:746](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L746) · [stb_image_resize2.h:757](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L757)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_0153428a8ff2c4e0"></a>
## `stbir_build_samplers_with_splits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `try_splits` | `int` | Запрошенное число частей работы, учитываемое при построении фильтров изменения размера. † |

**Тип результата LMX:** `int`.

```c
STBIRDEF int stbir_build_samplers_with_splits ( STBIR_RESIZE * resize , int try_splits )
```

=========================================================== Используйте эти function для многопоточности. 1) Сначала вы вызываете stbir_build_samplers_with_splits в main thread 2) Затем stbir_resize_extended_split в каждом thread 3) stbir_free_samplers , когда это делается в main thread --------------------------------

Это создаст сэмплеры для потоковой обработки.
Вы можете указать количество thread, которые хотите использовать (try_splits).
Он возвращает количество разбиений (thread), с помощью которых вы можете его вызвать.
Это может быть меньше: когда изображение не может быть разделено таким количеством способов или когда оценка сборки говорит, что большее количество thread не поможет.

**Нативный результат:** `int`.

**Форма вызова [`stbir_build_samplers_with_splits`](../image.lm2#L78037):**

```lm2
image\stb\stbir_build_samplers_with_splits(input_resize input_try_splits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:10003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10003)

Источник: [stb_image_resize2.h:768](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L768) · [stb_image_resize2.h:781](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L781) · [stb_image_resize2.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L781)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4aef9a118ed58a70"></a>
## `stbir_free_samplers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |

```c
STBIRDEF void stbir_free_samplers ( STBIR_RESIZE * resize )
```

Вы должны позвонить сюда, если вы звоните stbir_build_samplers или stbir_build_samplers_with_splits.

**Нативный результат:** `void`.

**Форма вызова [`stbir_free_samplers`](../image.lm2#L79592):**

```lm2
image\stb\stbir_free_samplers(input_resize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:9993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9993)

Источник: [stb_image_resize2.h:759](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L759) · [stb_image_resize2.h:760](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L760)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_b014bfb1105a2983"></a>
## `stbir_resize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input_pixels` | `const_void_ptr` | Пиксельные данные обрабатываемого изображения. † |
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

средний API

**Нативный результат:** `void *`.

**Форма вызова [`stbir_resize`](../image.lm2#L77817):**

```lm2
image\stb\stbir_resize(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_layout input_data_type input_edge input_filter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:10186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10186)

Источник: [stb_image_resize2.h:601](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L601) · [stb_image_resize2.h:602](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L602) · [stb_image_resize2.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L602)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1188ed2139a37eec"></a>
## `stbir_resize_build_profile_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out_info` | `@STBIR_PROFILE_INFO` | Структура результата с временными или профильными данными изменения размера. † |
| `resize` | `@STBIR_RESIZE_const` | Описание операции изменения размера изображения и её настройки. † |

```c
STBIRDEF void stbir_resize_build_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize )
```

используйте после вызова stbir_resize_extended (или stbir_build_samplers или stbir_build_samplers_with_splits)

**Нативный результат:** `void`.

**Форма вызова [`stbir_resize_build_profile_info`](../image.lm2#L77941):**

```lm2
image\stb\stbir_resize_build_profile_info(input_out_info input_resize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:10198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10198)

Источник: [stb_image_resize2.h:875](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L875) · [stb_image_resize2.h:876](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L876) · [stb_image_resize2.h:876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L876)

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

**Форма вызова [`stbir_resize_extended`](../image.lm2#L79583):**

```lm2
image\stb\stbir_resize_extended(input_resize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:10024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10024)

Источник: [stb_image_resize2.h:765](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L765)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_815bd6999038b718"></a>
## `stbir_resize_extended_profile_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out_info` | `@STBIR_PROFILE_INFO` | Структура результата с временными или профильными данными изменения размера. † |
| `resize` | `@STBIR_RESIZE_const` | Описание операции изменения размера изображения и её настройки. † |

```c
STBIRDEF void stbir_resize_extended_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize )
```

использовать после вызова stbir_resize_extended

**Нативный результат:** `void`.

**Форма вызова [`stbir_resize_extended_profile_info`](../image.lm2#L77948):**

```lm2
image\stb\stbir_resize_extended_profile_info(input_out_info input_resize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:10250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10250)

Источник: [stb_image_resize2.h:878](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L878) · [stb_image_resize2.h:879](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L879) · [stb_image_resize2.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L879)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_03897341e6f0702f"></a>
## `stbir_resize_extended_split`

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

Эта function выполняет разделение изменения размера (вы вызываете эту function для каждого разделения в нескольких thread). Разделение — это часть выходного пиксельного пространства изменения размера.

Обратите внимание, что вы должны вызвать stbir_build_samplers_with_splits перед stbir_resize_extended_split!

Обычно вы всегда будете называть stbir_resize_extended_split с split_start как thread_index и "1" для split_count.
Но если у вас возникла странная ситуация, когда вам MIGHT нужны thread 8, а иногда только thread 4, вы можете использовать 0,2,4,6  для split_start и использовать "2" для split_count каждый раз, чтобы превратиться в Изменение размера резьбы 4. (Это необычно).

**Нативный результат:** `int`.

**Форма вызова [`stbir_resize_extended_split`](../image.lm2#L78053):**

```lm2
image\stb\stbir_resize_extended_split(input_resize input_split_start input_split_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:10062](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10062)

Источник: [stb_image_resize2.h:783](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L783) · [stb_image_resize2.h:794](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L794) · [stb_image_resize2.h:794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L794)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_ff6fed144300de9e"></a>
## `stbir_resize_float_linear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input_pixels` | `const_float_ptr` | Пиксельные данные обрабатываемого изображения. † |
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

**Форма вызова [`stbir_resize_float_linear`](../image.lm2#L77744):**

```lm2
image\stb\stbir_resize_float_linear(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:10176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10176)

Источник: [stb_image_resize2.h:549](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L549) · [stb_image_resize2.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L549)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1fe61da615a9aed5"></a>
## `stbir_resize_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `input_pixels` | `const_void_ptr` | Пиксельные данные обрабатываемого изображения. † |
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

API расширенной сложности

Во-первых, вы всегда должны вызывать stbir_resize_init в structure изменения размера перед любыми другими вызовами!

**Нативный результат:** `void`.

**Форма вызова [`stbir_resize_init`](../image.lm2#L77994):**

```lm2
image\stb\stbir_resize_init(input_resize input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_layout input_data_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:9731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9731)

Источник: [stb_image_resize2.h:684](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L684) · [stb_image_resize2.h:688](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L688) · [stb_image_resize2.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L688) · [stb_image_resize2.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L689) · [stb_image_resize2.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L690)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_8fb79974020cb91d"></a>
## `stbir_resize_split_profile_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out_info` | `@STBIR_PROFILE_INFO` | Структура результата с временными или профильными данными изменения размера. † |
| `resize` | `@STBIR_RESIZE_const` | Описание операции изменения размера изображения и её настройки. † |
| `split_start` | `int` | Индекс первой обрабатываемой части изменения размера. † |
| `split_num` | `int` | Индекс части изменения размера, для которой запрашивается профиль. † |

```c
STBIRDEF void stbir_resize_split_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize , int split_start , int split_num )
```

использовать после вызова stbir_resize_extended_split

**Нативный результат:** `void`.

**Форма вызова [`stbir_resize_split_profile_info`](../image.lm2#L77964):**

```lm2
image\stb\stbir_resize_split_profile_info(input_out_info input_resize input_split_start input_split_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:10212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10212)

Источник: [stb_image_resize2.h:881](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L881) · [stb_image_resize2.h:882](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L882) · [stb_image_resize2.h:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L882)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1819c98f201f7a77"></a>
## `stbir_resize_uint8_linear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input_pixels` | `const_uchar_ptr` | Пиксельные данные обрабатываемого изображения. † |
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

**Форма вызова [`stbir_resize_uint8_linear`](../image.lm2#L77770):**

```lm2
image\stb\stbir_resize_uint8_linear(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:10157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10157)

Источник: [stb_image_resize2.h:545](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L545) · [stb_image_resize2.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L545)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_3d54da49d518a8c2"></a>
## `stbir_resize_uint8_srgb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input_pixels` | `const_uchar_ptr` | Пиксельные данные обрабатываемого изображения. † |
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

=========================================================== Простое-сложное API

Если output_pixels равен NULL (0), , то мы выделим buffer и вернем его вам.
--------------------------------

**Нативный результат:** `unsigned char *`.

**Форма вызова [`stbir_resize_uint8_srgb`](../image.lm2#L77784):**

```lm2
image\stb\stbir_resize_uint8_srgb(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:10166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10166)

Источник: [stb_image_resize2.h:535](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L535) · [stb_image_resize2.h:541](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L541) · [stb_image_resize2.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L541)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_08200c0bdf2b84ca"></a>
## `stbir_set_buffer_ptrs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Описание операции изменения размера изображения и её настройки. † |
| `input_pixels` | `const_void_ptr` | Пиксельные данные обрабатываемого изображения. † |
| `input_stride_in_bytes` | `stbir_int64` | Расстояние в байтах между соседними строками изображения. † |
| `output_pixels` | `@` | Пиксельные данные обрабатываемого изображения. † |
| `output_stride_in_bytes` | `stbir_int64` | Расстояние в байтах между соседними строками изображения. † |

```c
STBIRDEF void stbir_set_buffer_ptrs ( STBIR_RESIZE * resize , const void * input_pixels , stbir_int64 input_stride_in_bytes , void * output_pixels , stbir_int64 output_stride_in_bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`stbir_set_buffer_ptrs`](../image.lm2#L78011):**

```lm2
image\stb\stbir_set_buffer_ptrs(input_resize input_input_pixels input_input_stride_in_bytes input_output_pixels input_output_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:9777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9777)

Источник: [stb_image_resize2.h:700](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L700)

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

**Форма вызова [`stbir_set_datatypes`](../image.lm2#L78159):**

```lm2
image\stb\stbir_set_datatypes(input_resize input_input_type input_output_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:9750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9750)

Источник: [stb_image_resize2.h:697](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L697) · [stb_image_resize2.h:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L697)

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

**Форма вызова [`stbir_set_edgemodes`](../image.lm2#L78173):**

```lm2
image\stb\stbir_set_edgemodes(input_resize input_horizontal_edge input_vertical_edge)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:9788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9788)

Источник: [stb_image_resize2.h:710](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L710) · [stb_image_resize2.h:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L710)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_807d4f994d675e39"></a>
## `stbir_set_filter_callbacks`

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

Старая версия callback фильтра (для обратной совместимости) — для нового кода используйте stbir_set_filter_callbacks_new.

**Нативный результат:** `int`.

**Форма вызова [`stbir_set_filter_callbacks`](../image.lm2#L78133):**

```lm2
image\stb\stbir_set_filter_callbacks(input_resize input_horizontal_filter input_horizontal_support input_vertical_filter input_vertical_support)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:9824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9824)

Источник: [stb_image_resize2.h:734](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L734) · [stb_image_resize2.h:735](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L735) · [stb_image_resize2.h:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L735)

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

**Форма вызова [`stbir_set_filter_callbacks_new`](../image.lm2#L78113):**

```lm2
image\stb\stbir_set_filter_callbacks_new(input_resize input_horizontal_filter input_horizontal_support input_horizontal_radius input_vertical_filter input_vertical_support input_vertical_radius)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:9804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9804)

Источник: [stb_image_resize2.h:732](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L732) · [stb_image_resize2.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L732)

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

**Форма вызова [`stbir_set_filters`](../image.lm2#L78187):**

```lm2
image\stb\stbir_set_filters(input_resize input_horizontal_filter input_vertical_filter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:9796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9796)

Источник: [stb_image_resize2.h:712](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L712) · [stb_image_resize2.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L712)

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

**Форма вызова [`stbir_set_input_subrect`](../image.lm2#L78219):**

```lm2
image\stb\stbir_set_input_subrect(input_resize input_s0 input_t0 input_s1 input_t1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:9856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9856)

Источник: [stb_image_resize2.h:738](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L738) · [stb_image_resize2.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L738)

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

**Форма вызова [`stbir_set_non_pm_alpha_speed_over_quality`](../image.lm2#L78023):**

```lm2
image\stb\stbir_set_non_pm_alpha_speed_over_quality(input_resize input_non_pma_alpha_speed_over_quality)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:9849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9849)

Источник: [stb_image_resize2.h:745](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L745) · [stb_image_resize2.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L745)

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

**Форма вызова [`stbir_set_output_pixel_subrect`](../image.lm2#L78071):**

```lm2
image\stb\stbir_set_output_pixel_subrect(input_resize input_subx input_suby input_subw input_subh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:9876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9876)

Источник: [stb_image_resize2.h:739](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L739) · [stb_image_resize2.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L739)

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

**Форма вызова [`stbir_set_pixel_callbacks`](../image.lm2#L78146):**

```lm2
image\stb\stbir_set_pixel_callbacks(input_resize input_input_cb input_output_cb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:9758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9758)

Источник: [stb_image_resize2.h:698](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L698) · [stb_image_resize2.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L698)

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

**Форма вызова [`stbir_set_pixel_layouts`](../image.lm2#L78201):**

```lm2
image\stb\stbir_set_pixel_layouts(input_resize input_input_pixel_layout input_output_pixel_layout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:9840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9840)

Источник: [stb_image_resize2.h:709](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L709) · [stb_image_resize2.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L709)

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

**Форма вызова [`stbir_set_pixel_subrect`](../image.lm2#L78080):**

```lm2
image\stb\stbir_set_pixel_subrect(input_resize input_subx input_suby input_subw input_subh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:9891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9891)

Источник: [stb_image_resize2.h:737](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L737) · [stb_image_resize2.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L737)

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

**Форма вызова [`stbir_set_user_data`](../image.lm2#L78091):**

```lm2
image\stb\stbir_set_user_data(input_resize input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_resize2.h:9770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9770)

Источник: [stb_image_resize2.h:699](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L699)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_75c40c0af4d9dd45"></a>
## `stbiw_convert_wchar_to_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@char` | Целевой байтовый буфер UTF-8. † |
| `bufferlen` | `size_t` | Длина или размер данных, на которые ссылается `buffer`. † |
| `input` | `const_wchar_t_ptr` | Входные данные, используемые операцией. † |

**Тип результата LMX:** `int`.

```c
STBIWDEF int stbiw_convert_wchar_to_utf8 ( char * buffer , size_t bufferlen , const wchar_t * input )
```

**Нативный результат:** `int`.

**Форма вызова [`stbiw_convert_wchar_to_utf8`](../image.lm2#L78280):**

```lm2
image\stb\stbiw_convert_wchar_to_utf8(input_buffer input_bufferlen input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_image_write.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-338)

Источник: [stb_image_write.h:210](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L210) · [stb_image_write.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L210)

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

**Форма вызова [`stbrp_init_target`](../image.lm2#L78933):**

```lm2
image\stb\stbrp_init_target(input_context input_width input_height input_nodes input_num_nodes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [stb_rect_pack.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-262) · [stb_truetype.h:4032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4032)

Источник: [stb_rect_pack.h:131](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L131) · [stb_rect_pack.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_rect_pack.h#L131)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_7089a08a9068cff7"></a>
## `stbrp_pack_rects`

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

В основном для внутреннего использования, но это максимальное поддерживаемое значение координат.

**Нативный результат:** `int`.

**Форма вызова [`stbrp_pack_rects`](../image.lm2#L78948):**

```lm2
image\stb\stbrp_pack_rects(input_context input_rects input_num_rects)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [stb_rect_pack.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-547) · [stb_truetype.h:4043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4043)

Источник: [stb_rect_pack.h:89](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L89) · [stb_rect_pack.h:91](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L91) · [stb_rect_pack.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_rect_pack.h#L91)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_cc91fb9034ef88a5"></a>
## `stbrp_setup_allow_out_of_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@stbrp_context` | Контекст упаковки прямоугольников в заданную область. † |
| `allow_out_of_mem` | `int` | Разрешение неуспеха упаковки при недостатке рабочих узлов вместо квантования ширин. † |

```c
STBRP_DEF void stbrp_setup_allow_out_of_mem ( stbrp_context * context , int allow_out_of_mem )
```

Инициализировать упаковщик прямоугольников, чтобы: упаковать прямоугольник размером 'width' на 'height' по размерам, используя временное storage, предоставляемое array 'nodes' длиной 'num_nodes'.

Вы должны вызывать эту function каждый раз, когда начинаете упаковывать новую цель.

function "shutdown" нет. memory 'nodes' должна оставаться действительной для следующего вызова (или вызовов) stbrp_pack_rects(), но может быть освобождена после завершения вызова (или вызовов).

Примечание. Чтобы гарантировать наилучшие результаты, выполните одно из следующих действий:
1. убедитесь, что 'num_nodes' >= 'width'
 или 2. вызовите stbrp_allow_out_of_mem(), определенный ниже с помощью 'allow_out_of_mem = 1'

Если вы не выполните ни одно из вышеперечисленных действий, ширина будет квантована до кратных малых целых чисел, чтобы гарантировать, что алгоритму не исчерпается временная memory.

Если вы сделаете #2, то будет использоваться неквантованный алгоритм, но у алгоритма может не хватить временной memory, и он не сможет упаковать некоторые прямоугольники.

**Нативный результат:** `void`.

**Форма вызова [`stbrp_setup_allow_out_of_mem`](../image.lm2#L78904):**

```lm2
image\stb\stbrp_setup_allow_out_of_mem(input_context input_allow_out_of_mem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_rect_pack.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-242)

Источник: [stb_rect_pack.h:132](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L132) · [stb_rect_pack.h:152](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L152) · [stb_rect_pack.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_rect_pack.h#L152)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_00aefcbf38860088"></a>
## `stbrp_setup_heuristic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@stbrp_context` | Контекст упаковки прямоугольников в заданную область. † |
| `heuristic` | `int` | Используемый алгоритм выбора при упаковке прямоугольников. † |

```c
STBRP_DEF void stbrp_setup_heuristic ( stbrp_context * context , int heuristic )
```

При необходимости вызовите эту function после инициализации, но перед выполнением какой-либо упаковки, чтобы изменить обработку сценария нехватки временной memory, описанного выше. Если вы снова вызовете init, оно будет сброшено до значения по умолчанию (false).

**Нативный результат:** `void`.

**Форма вызова [`stbrp_setup_heuristic`](../image.lm2#L78916):**

```lm2
image\stb\stbrp_setup_heuristic(input_context input_heuristic)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_rect_pack.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-230)

Источник: [stb_rect_pack.h:153](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L153) · [stb_rect_pack.h:158](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L158) · [stb_rect_pack.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_rect_pack.h#L158)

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

**Форма вызова [`stbsp_set_separators`](../text.lm2#L9506):**

```lm2
text\stb\stbsp_set_separators(input_comma input_period)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_sprintf.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-274)

Источник: [stb_sprintf.h:214](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L214) · [stb_sprintf.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L274)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_756a3c9aeecce38b"></a>
## `stbsp_snprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | Целевой или промежуточный буфер форматированного текста. † |
| `count` | `int` | Максимальный размер выходного буфера ограниченного форматирования. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
extern int stbsp_snprintf ( char * buf , int count , char const * fmt , ... ) __attribute__ ( ( format ( printf , 3 , 4 ) ) )
```

**Нативный результат:** `int`.

**Форма вызова `stbsp_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [stb_sprintf.h:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1460)

Источник: [stb_sprintf.h:211](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L211) · [stb_sprintf.h:1460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L1460)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_92920780d2264111"></a>
## `stbsp_sprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | Целевой или промежуточный буфер форматированного текста. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
extern int stbsp_sprintf ( char * buf , char const * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

**Нативный результат:** `int`.

**Форма вызова `stbsp_sprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [stb_sprintf.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1376)

Источник: [stb_sprintf.h:210](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L210) · [stb_sprintf.h:1376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L1376)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4f546e3a07ae66df"></a>
## `stbsp_vsnprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | Целевой или промежуточный буфер форматированного текста. † |
| `count` | `int` | Максимальный размер выходного буфера ограниченного форматирования. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
extern int stbsp_vsnprintf ( char * buf , int count , char const * fmt , va_list va )
```

**Нативный результат:** `int`.

**Форма вызова [`stbsp_vsnprintf`](../text.lm2#L9554):**

```lm2
text\stb\stbsp_vsnprintf(input_buf input_count input_fmt input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_sprintf.h:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1430)

Источник: [stb_sprintf.h:209](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L209) · [stb_sprintf.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L1430)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_559c22560b0d2966"></a>
## `stbsp_vsprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | Целевой или промежуточный буфер форматированного текста. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
extern int stbsp_vsprintf ( char * buf , char const * fmt , va_list va )
```

**Нативный результат:** `int`.

**Форма вызова [`stbsp_vsprintf`](../text.lm2#L9538):**

```lm2
text\stb\stbsp_vsprintf(input_buf input_fmt input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_sprintf.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1472)

Источник: [stb_sprintf.h:208](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L208) · [stb_sprintf.h:1472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L1472)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_c77a61bc6bff860e"></a>
## `stbsp_vsprintfcb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `callback` | `@STBSP_SPRINTFCB` | Функция обратного вызова, принимающая готовые фрагменты форматированного текста. † |
| `user` | `@` | Пользовательский контекст функции форматированного вывода. † |
| `buf` | `@char` | Целевой или промежуточный буфер форматированного текста. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
extern int stbsp_vsprintfcb ( STBSP_SPRINTFCB * callback , void * user , char * buf , char const * fmt , va_list va )
```

**Нативный результат:** `int`.

**Форма вызова [`stbsp_vsprintfcb`](../text.lm2#L9524):**

```lm2
text\stb\stbsp_vsprintfcb(input_callback input_user input_buf input_fmt input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_sprintf.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-349)

Источник: [stb_sprintf.h:213](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L213) · [stb_sprintf.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L349)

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

**Форма вызова [`stbte_action`](../image.lm2#L78979):**

```lm2
image\stb\stbte_action(input_tm input_act)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:4083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4083)

Источник: [stb_tilemap_editor.h:438](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L438) · [stb_tilemap_editor.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L438)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_dabac9fe3dccbdce"></a>
## `stbte_clear_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |

```c
extern void stbte_clear_map ( stbte_tilemap * tm )
```

устанавливает размеры уровня, переопределяет предыдущие значения stbte_create_map() или все, что изменил пользователь

**Нативный результат:** `void`.

**Форма вызова [`stbte_clear_map`](../image.lm2#L79664):**

```lm2
image\stb\stbte_clear_map(input_tm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1213)

Источник: [stb_tilemap_editor.h:467](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L467) · [stb_tilemap_editor.h:470](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L470)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_511292a4e83e5d18"></a>
## `stbte_create_map`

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

/////

создание

**Нативный результат:** `stbte_tilemap *`.

**Форма вызова [`stbte_create_map`](../image.lm2#L77320):**

```lm2
image\stb\stbte_create_map(input_map_x input_map_y input_map_layers input_spacing_x input_spacing_y input_max_tiles)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1007)

Источник: [stb_tilemap_editor.h:362](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L362) · [stb_tilemap_editor.h:367](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L367) · [stb_tilemap_editor.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L367)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4fb3a4259d2c5406"></a>
## `stbte_define_tile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `id` | `ushort` | Идентификатор плитки, регистрируемой или выбираемой операцией. † |
| `layermask` | `uint` | Битовая маска слоёв карты, на которых разрешена плитка. † |
| `category` | `const_char_ptr` | Категория палитры, назначаемая плитке. † |

```c
extern void stbte_define_tile ( stbte_tilemap * tm , unsigned short id , unsigned int layermask , const char * category )
```

создать редактируемую тайловую карту map_x : размеры карты по горизонтали (пользователь может изменить это в редакторе), <= STBTE_MAX_TILEMAP_X map_y : размеры карты по вертикали (пользователь может изменить это в редакторе) <= STBTE_MAX_TILEMAP_Y map_layers : количество слоев для использования (фиксированное), <= STBTE_MAX_LAYERS spacing_x : начальное горизонтальное расстояние между левыми краями фрагментов карты в stb_tilemap_editor пикселей spacing_y : начальное вертикальное расстояние между верхними краями фрагментов карты в пикселях stb_tilemap_editor max_tiles : максимальное количество фрагментов, которые можно определить

Если недостаточно memory, возвращается NULL.

**Нативный результат:** `void`.

**Форма вызова [`stbte_define_tile`](../image.lm2#L79238):**

```lm2
image\stb\stbte_define_tile(input_tm input_id input_layermask input_category)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1102)

Источник: [stb_tilemap_editor.h:368](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L368) · [stb_tilemap_editor.h:378](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L378) · [stb_tilemap_editor.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L378)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_806236b1268dae8d"></a>
## `stbte_draw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |

```c
extern void stbte_draw ( stbte_tilemap * tm )
```

вызовите это один раз, чтобы установить размер; если вы измените размер, вызовите его снова

//////

каждый frame

**Нативный результат:** `void`.

**Форма вызова [`stbte_draw`](../image.lm2#L79670):**

```lm2
image\stb\stbte_draw(input_tm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:4053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4053)

Источник: [stb_tilemap_editor.h:388](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L388) · [stb_tilemap_editor.h:396](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L396)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_a7605ed409c7cf0d"></a>
## `stbte_get_dimensions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `max_x` | `@int` | Место возврата размера карты плиток по оси x. † |
| `max_y` | `@int` | Место возврата размера карты плиток по оси y. † |

```c
extern void stbte_get_dimensions ( stbte_tilemap * tm , int * max_x , int * max_y )
```

/////////////

сохранить/загрузить

format файла редактора не существует. Вам придется сохранять и загружать данные самостоятельно с помощью следующих function. Вы также можете использовать эти function для получения данных для непосредственной генерации уровней в игровом format. (Но сначала обязательно сохраните! Вы также можете периодически выполнять автоматическое сохранение во временный файл и т. д. и т. п.)

**Нативный результат:** `void`.

**Форма вызова [`stbte_get_dimensions`](../image.lm2#L79207):**

```lm2
image\stb\stbte_get_dimensions(input_tm input_max_x input_max_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1135)

Источник: [stb_tilemap_editor.h:440](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L440) · [stb_tilemap_editor.h:451](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L451) · [stb_tilemap_editor.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L451)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_af3317934b98a7f6"></a>
## `stbte_get_link`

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

получить array свойств, связанный с плиткой по координатам x,y. это array чисел с плавающей запятой длиной STBTE_MAX_PROPERTIES; вам нужно интерпретировать слоты в соответствии с выбранной вами семантикой

**Нативный результат:** `void`.

**Форма вызова [`stbte_get_link`](../image.lm2#L79193):**

```lm2
image\stb\stbte_get_link(input_tm input_x input_y input_destx input_desty)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:1157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1157)

Источник: [stb_tilemap_editor.h:459](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L459) · [stb_tilemap_editor.h:463](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L463) · [stb_tilemap_editor.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L463)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4a0d48d8520c0ff9"></a>
## `stbte_get_properties`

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

возвращает array коротких фрагментов длиной 'map_layers'. каждое короткое замыкание представляет собой одно из значений tile_id из define_tile или STBTE_EMPTY.

**Нативный результат:** `float *`.

**Форма вызова [`stbte_get_properties`](../image.lm2#L79035):**

```lm2
image\stb\stbte_get_properties(input_tm input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1149)

Источник: [stb_tilemap_editor.h:455](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L455) · [stb_tilemap_editor.h:458](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L458) · [stb_tilemap_editor.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L458)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_2c4cadb7c10b5f9c"></a>
## `stbte_get_tile`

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

получить размеры уровня, так как пользователь может их менять

**Нативный результат:** `short *`.

**Форма вызова [`stbte_get_tile`](../image.lm2#L79049):**

```lm2
image\stb\stbte_get_tile(input_tm input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1141)

Источник: [stb_tilemap_editor.h:452](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L452) · [stb_tilemap_editor.h:454](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L454) · [stb_tilemap_editor.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L454)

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

**Форма вызова [`stbte_mouse_button`](../image.lm2#L79155):**

```lm2
image\stb\stbte_mouse_button(input_tm input_x input_y input_right input_down input_shifted input_scrollkey)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:4067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4067)

Источник: [stb_tilemap_editor.h:411](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L411) · [stb_tilemap_editor.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L411)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4d8c6aeb7b46cccf"></a>
## `stbte_mouse_move`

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

в противном случае подключите их явно:

**Нативный результат:** `void`.

**Форма вызова [`stbte_mouse_move`](../image.lm2#L79134):**

```lm2
image\stb\stbte_mouse_move(input_tm input_x input_y input_shifted input_scrollkey)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:4059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4059)

Источник: [stb_tilemap_editor.h:409](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L409) · [stb_tilemap_editor.h:410](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L410) · [stb_tilemap_editor.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L410)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_f6f9ee0790aaa186"></a>
## `stbte_mouse_sdl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `sdl_event` | `const_void_ptr` | Событие ввода SDL, преобразуемое во ввод редактора. † |
| `xscale` | `float` | Масштаб координат x мыши SDL. † |
| `yscale` | `float` | Масштаб координат y мыши SDL. † |
| `xoffset` | `int` | Смещение преобразованных координат x мыши. † |
| `yoffset` | `int` | Смещение преобразованных координат y мыши. † |

```c
extern void stbte_mouse_sdl ( stbte_tilemap * tm , const void * sdl_event , float xscale , float yscale , int xoffset , int yoffset )
```

/////////

пользовательский ввод

если вы используете SDL, вызовите следующую function для SDL_MOUSEMOTION, SDL_MOUSEBUTTONDOWN, SDL_MOUSEBUTTONUP, SDL_MOUSEWHEEL;
. Преобразование позволяет масштабировать координаты мыши SDL до координат stb_tilemap_editor.

**Нативный результат:** `void`.

**Форма вызова [`stbte_mouse_sdl`](../image.lm2#L78968):**

```lm2
image\stb\stbte_mouse_sdl(input_tm input_sdl_event input_xscale input_yscale input_xoffset input_yoffset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:4114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4114)

Источник: [stb_tilemap_editor.h:400](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L400) · [stb_tilemap_editor.h:407](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L407) · [stb_tilemap_editor.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L407)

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

**Форма вызова [`stbte_mouse_wheel`](../image.lm2#L79064):**

```lm2
image\stb\stbte_mouse_wheel(input_tm input_x input_y input_vscroll)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:4078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4078)

Источник: [stb_tilemap_editor.h:412](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L412) · [stb_tilemap_editor.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L412)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_9588c99fd0c14ae8"></a>
## `stbte_set_background_tile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `id` | `short` | Идентификатор плитки, регистрируемой или выбираемой операцией. † |

```c
extern void stbte_set_background_tile ( stbte_tilemap * tm , short id )
```

установить ссылку, идущую от x,y к destx,desty. чтобы принудительно отключить ссылку, используйте destx=desty=-1

/////

необязательно

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_background_tile`](../image.lm2#L79219):**

```lm2
image\stb\stbte_set_background_tile(input_tm input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1067)

Источник: [stb_tilemap_editor.h:481](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L481) · [stb_tilemap_editor.h:489](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L489) · [stb_tilemap_editor.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L489)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_ec07c5eec417aa7c"></a>
## `stbte_set_dimensions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `max_x` | `int` | Новый размер карты плиток по оси x. † |
| `max_y` | `int` | Новый размер карты плиток по оси y. † |

```c
extern void stbte_set_dimensions ( stbte_tilemap * tm , int max_x , int max_y )
```

возвращает array шорт map_layers. каждое короткое замыкание представляет собой одно из значений tile_id из define_tile или STBTE_EMPTY.

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_dimensions`](../image.lm2#L79020):**

```lm2
image\stb\stbte_set_dimensions(input_tm input_max_x input_max_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1203)

Источник: [stb_tilemap_editor.h:1200](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L1200) · [stb_tilemap_editor.h:466](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L466) · [stb_tilemap_editor.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L466)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_4df59943f9f126f7"></a>
## `stbte_set_display`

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

вызовите это несколько раз для каждого тайла, чтобы установить определения тайла в редактируемую карту тайлов tm : карта тайлов, созданная stbte_create_map id : уникальный идентификатор для каждого тайла, 0 <= id < 32768 Layermask : bitmask, на каких слоях разрешена плитка: 1 = слой 0, 255 = Слои 0..7 (Обратите внимание, что на экране редактор нумерует слои от 1, а не от 0) слой 0 — самый дальний назад, слой 1 — прямо перед слоем 0 и т. д. Категория: к какой категории относится эта плитка сгруппированы в

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_display`](../image.lm2#L77388):**

```lm2
image\stb\stbte_set_display(input_x0 input_y0 input_x1 input_y1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1094)

Источник: [stb_tilemap_editor.h:379](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L379) · [stb_tilemap_editor.h:387](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L387) · [stb_tilemap_editor.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L387)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_d7c89bc5cab91b33"></a>
## `stbte_set_layername`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@stbte_tilemap` | Состояние редактора тайловой карты: редактируемая сетка и состояние интерфейса. † |
| `layer` | `int` | Слой карты плиток, выбранный операцией. † |
| `layername` | `const_char_ptr` | Отображаемое имя слоя карты плиток. † |

```c
extern void stbte_set_layername ( stbte_tilemap * tm , int layer , const char * layername )
```

вызовите это, чтобы установить интервал между фрагментами карты и интервал между фрагментами палитры. если вы измените масштаб отображения, вызовите его еще раз (например, вы можете реализовать масштабирование карты самостоятельно)

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_layername`](../image.lm2#L79005):**

```lm2
image\stb\stbte_set_layername(input_tm input_layer input_layername)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1123)

Источник: [stb_tilemap_editor.h:498](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L498) · [stb_tilemap_editor.h:501](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L501) · [stb_tilemap_editor.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L501)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1191b307ec9adde5"></a>
## `stbte_set_link`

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

установите значение n-го слота плитки в координатах x,y

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_link`](../image.lm2#L79117):**

```lm2
image\stb\stbte_set_link(input_tm input_x input_y input_destx input_desty)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:1190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1190)

Источник: [stb_tilemap_editor.h:478](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L478) · [stb_tilemap_editor.h:480](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L480) · [stb_tilemap_editor.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L480)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_e09398c2769cea36"></a>
## `stbte_set_property`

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

плитка — это ваш tile_id из define_tile или STBTE_EMPTY

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_property`](../image.lm2#L79082):**

```lm2
image\stb\stbte_set_property(input_tm input_x input_y input_n input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1174)

Источник: [stb_tilemap_editor.h:475](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L475) · [stb_tilemap_editor.h:477](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L477) · [stb_tilemap_editor.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L477)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_eeac7db476c9d225"></a>
## `stbte_set_sidewidths`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `left` | `int` | Ширина левой боковой панели редактора. † |
| `right` | `int` | Признак события правой кнопки мыши. † |

```c
extern void stbte_set_sidewidths ( int left , int right )
```

выбирает плитку для заполнения нижнего слоя и используется для очистки нижних плиток; должен быть таким же ID, что и

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_sidewidths`](../image.lm2#L77300):**

```lm2
image\stb\stbte_set_sidewidths(input_left input_right)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1088)

Источник: [stb_tilemap_editor.h:490](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L490) · [stb_tilemap_editor.h:493](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L493) · [stb_tilemap_editor.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L493)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_05f69fb1070ac321"></a>
## `stbte_set_spacing`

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

вызовите это один раз, чтобы установить ширину левой и правой стороны. не вызывайте его снова, поскольку пользователь может его изменить

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_spacing`](../image.lm2#L79100):**

```lm2
image\stb\stbte_set_spacing(input_tm input_spacing_x input_spacing_y input_palette_spacing_x input_palette_spacing_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1080)

Источник: [stb_tilemap_editor.h:494](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L494) · [stb_tilemap_editor.h:497](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L497) · [stb_tilemap_editor.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L497)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_8b7857ec52df51c1"></a>
## `stbte_set_tile`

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

очищает карту, включая регион за пределами определенного региона, поэтому, если пользователь развернет карту, он не увидит там мусора

**Нативный результат:** `void`.

**Форма вызова [`stbte_set_tile`](../image.lm2#L79174):**

```lm2
image\stb\stbte_set_tile(input_tm input_x input_y input_layer input_tile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:1230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1230)

Источник: [stb_tilemap_editor.h:471](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L471) · [stb_tilemap_editor.h:474](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L474) · [stb_tilemap_editor.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L474)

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

**Форма вызова [`stbte_tick`](../image.lm2#L78990):**

```lm2
image\stb\stbte_tick(input_tm input_time_in_seconds_since_last_frame)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_tilemap_editor.h:4106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4106)

Источник: [stb_tilemap_editor.h:398](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L398) · [stb_tilemap_editor.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L398)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_31c1b15144c8f4fd"></a>
## `stbtt_BakeFontBitmap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_uchar_ptr` | Байты шрифта TrueType/OpenType или коллекции шрифтов. † |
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

**Форма вызова [`stbtt_BakeFontBitmap`](../text.lm2#L1838):**

```lm2
text\font\stb\stbtt_BakeFontBitmap(input_data input_offset input_pixel_height input_pixels input_pw input_ph input_first_char input_num_chars input_chardata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:5179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5179)

Источник: [stb_truetype.h:537](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L537) · [stb_truetype.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L537) · [stb_truetype.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L540) · [stb_truetype.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L539) · [stb_truetype.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L538)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_BakeFontBitmap](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L537)


<a id="method-capi_ba1ec8be22fdecc7"></a>
## `stbtt_CompareUTF8toUTF16_bigendian`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `const_char_ptr` | Строка UTF-8, используемая первым операндом сравнения. † |
| `len1` | `int` | Длина строки UTF-8 в байтах. † |
| `s2` | `const_char_ptr` | Строка UTF-16 с порядком байтов от старшего к младшему, используемая вторым операндом сравнения. † |
| `len2` | `int` | Длина данных UTF-16 в байтах. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_CompareUTF8toUTF16_bigendian ( const char * s1 , int len1 , const char * s2 , int len2 )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_CompareUTF8toUTF16_bigendian`](../text.lm2#L1759):**

```lm2
text\font\stb\stbtt_CompareUTF8toUTF16_bigendian(input_s1 input_len1 input_s2 input_len2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:5206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5206)

Источник: [stb_truetype.h:1049](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1049) · [stb_truetype.h:1049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L1049)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_CompareUTF8toUTF16_bigendian](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1049)


<a id="method-capi_7ce163514c6fa80a"></a>
## `stbtt_FindGlyphIndex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `unicode_codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_FindGlyphIndex ( const stbtt_fontinfo * info , int unicode_codepoint )
```

Учитывая offset в файле, определяющем шрифт, эта function создает необходимую кэшированную информацию для остальной части системы. Вы должны выделить stbtt_fontinfo самостоятельно, а stbtt_InitFont заполнит его. Вам не нужно делать ничего особенного, чтобы освободить его, поскольку содержимое представляет собой чистые данные без каких-либо дополнительных structure данных. Возвращает 0 в случае сбоя.

///////////////////////////////////////////////////////////////////////////

CHARACTER TO GLYPH-INDEX CONVERSION

**Нативный результат:** `int`.

**Форма вызова [`stbtt_FindGlyphIndex`](../text.lm2#L2096):**

```lm2
text\font\stb\stbtt_FindGlyphIndex(input_info input_unicode_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1525)

Источник: [stb_truetype.h:738](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L738) · [stb_truetype.h:749](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L749)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_FindGlyphIndex](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L749)


<a id="method-capi_1d388d4ec20cd9ff"></a>
## `stbtt_FindMatchingFont`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fontdata` | `const_uchar_ptr` | Байты шрифта TrueType/OpenType или коллекции шрифтов. † |
| `name` | `const_char_ptr` | Имя шрифта для поиска в данных шрифтов. † |
| `flags` | `int` | Флаги начертания, ограничивающие поиск по имени шрифта. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_FindMatchingFont ( const unsigned char * fontdata , const char * name , int flags )
```

Эти function вычисляют дискретизированное field SDF для одного символа, подходящее для хранения в одноканальной texture, выборки с билинейной фильтрацией и тестирования на соответствие значению, превышающему некоторый порог, для создания масштабируемых шрифтов. info -- масштаб шрифта -- управляет размером результирующего растрового изображения SDF так же, как при создании обычного растрового глифа/кодовой точки -- символ для создания SDF для заполнения -- дополнительные "pixels" вокруг символа, которые заполняются расстоянием до символа (не 0), что позволяет использовать такие эффекты, как битовые контуры onedge_value -- значение 0-255  для проверки SDF для восстановления символа (т.е. изоконтура символа) pixel_dist_scale -- на какое значение должен увеличиться SDF при перемещении на один SDF "pixel"  от края (на 0..255 scale), если положительный, > onedge_value находится внутри; если отрицательное значение, < onedge_value находится внутри width,height -- выходная высота и ширина растрового изображения SDF (включая заполнение) xoff,yoff -- выходное начало символа, return value -- двумерный array byte 0..255, width*высота в размере

pixel_dist_scale и onedge_value — это масштаб и offset, которые позволяют оптимально использовать ограниченный 0..255  для вашего приложения, жертвуя точностью и спецэффектами. Значения SDF вне диапазона 0..255 a ограничиваются значением 0..255.

Пример:
Scale = stbtt_ScaleForPixelHeight(22)
padding = 5
onedge_value = 180
pixel_dist_scale = 180/5.0 = 36.0

Это создаст растровое изображение SDF, в котором высота символа составляет около 22 пикселей, а высота всего растрового изображения — около 22+5+5=32  пикселей. Чтобы создать фигуру с заливкой, выберите SDF в каждом пикселе и заполните пиксель, если значение SDF больше или равно 180/255. (. На самом деле вам понадобится сглаживание, что выходит за рамки этого примера.) Кроме того, вы можете вычислить контуры offset (например, для обводки границы символа внутри и снаружи или только снаружи). Например, чтобы заполнить вне символа до пикселей 3 SDF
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

**Нативный результат:** `int`.

**Форма вызова [`stbtt_FindMatchingFont`](../text.lm2#L1777):**

```lm2
text\font\stb\stbtt_FindMatchingFont(input_fontdata input_name input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:5201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5201)

Источник: [stb_truetype.h:967](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L967) · [stb_truetype.h:1038](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1038) · [stb_truetype.h:1038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L1038)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_FindMatchingFont](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1038)


<a id="method-capi_34837e5b78113425"></a>
## `stbtt_FindSVGDoc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `gl` | `int` | Индекс глифа, для которого запрашивается SVG-документ. † |

**Тип результата LMX:** `@uchar`.

```c
STBTT_DEF unsigned char * stbtt_FindSVGDoc ( const stbtt_fontinfo * info , int gl )
```

освобождает данные, выделенные выше

**Нативный результат:** `unsigned char *`.

**Форма вызова [`stbtt_FindSVGDoc`](../text.lm2#L2070):**

```lm2
text\font\stb\stbtt_FindSVGDoc(input_info input_gl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2790)

Источник: [stb_truetype.h:875](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L875) · [stb_truetype.h:877](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L877) · [stb_truetype.h:877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L877)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_FindSVGDoc](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L877)


<a id="method-capi_54f6f7d976b3da29"></a>
## `stbtt_FreeBitmap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bitmap` | `@uchar` | Освобождаемая ранее выделенная память растра или поля расстояний глифа. † |
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
STBTT_DEF void stbtt_FreeBitmap ( unsigned char * bitmap , void * userdata )
```

заполняет svg данными SVG персонажа. возвращает размер данных или 0, если SVG не найден.

///////////////////////////////////////////////////////////////////////////

BITMAP RENDERING

**Нативный результат:** `void`.

**Форма вызова [`stbtt_FreeBitmap`](../text.lm2#L2904):**

```lm2
text\font\stb\stbtt_FreeBitmap(input_bitmap input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:3823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3823)

Источник: [stb_truetype.h:880](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L880) · [stb_truetype.h:888](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L888) · [stb_truetype.h:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L888)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_FreeBitmap](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L888)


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

**Форма вызова [`stbtt_FreeSDF`](../text.lm2#L2910):**

```lm2
text\font\stb\stbtt_FreeSDF(input_bitmap input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:4889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4889)

Источник: [stb_truetype.h:962](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L962) · [stb_truetype.h:962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L962)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_FreeSDF](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L962)


<a id="method-capi_a1664a7c19edeba7"></a>
## `stbtt_FreeShape`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `vertices` | `@stbtt_vertex` | Освобождаемый ранее выделенный массив вершин контура глифа. † |

```c
STBTT_DEF void stbtt_FreeShape ( const stbtt_fontinfo * info , stbtt_vertex * vertices )
```

возвращает количество vertex и заполняет *vertices pointer на них, они выражены в координатах "unscaled"

Форма представляет собой серию контуров. Каждый из них начинается с STBTT_moveto, затем состоит из серии смешанных сегментов STBTT_lineto и STBTT_curveto. Lineto рисует линию от предыдущей конечной точки до ее x,y; кривая to рисует квадратичную кривую Безье от предыдущей конечной точки до ее x,y, используя cx,cy в качестве контрольной точки Безье.

**Нативный результат:** `void`.

**Форма вызова [`stbtt_FreeShape`](../text.lm2#L2516):**

```lm2
text\font\stb\stbtt_FreeShape(input_info input_vertices)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2785)

Источник: [stb_truetype.h:864](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L864) · [stb_truetype.h:874](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L874) · [stb_truetype.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L874)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_FreeShape](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L874)


<a id="method-capi_76c8c0417902bfe2"></a>
## `stbtt_GetBakedQuad`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chardata` | `@const_stbtt_bakedchar` | Записи метрик глифов и их размещения в атласе для подготовленных символов. † |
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

**Форма вызова [`stbtt_GetBakedQuad`](../text.lm2#L1861):**

```lm2
text\font\stb\stbtt_GetBakedQuad(input_chardata input_pw input_ph input_char_index input_xpos input_ypos input_q input_opengl_fillrule)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:3974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3974)

Источник: [stb_truetype.h:553](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L553) · [stb_truetype.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L554) · [stb_truetype.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L553) · [stb_truetype.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L556) · [stb_truetype.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L555)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetBakedQuad](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L553)


<a id="method-capi_b2fcb8f5df8f3f61"></a>
## `stbtt_GetCodepointBitmap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

освобождает растровое изображение, расположенное ниже

**Нативный результат:** `unsigned char *`.

**Форма вызова [`stbtt_GetCodepointBitmap`](../text.lm2#L1977):**

```lm2
text\font\stb\stbtt_GetCodepointBitmap(input_info input_scale_x input_scale_y input_codepoint input_width input_height input_xoff input_yoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:3912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3912)

Источник: [stb_truetype.h:889](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L889) · [stb_truetype.h:891](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L891) · [stb_truetype.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L891)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointBitmap](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L891)


<a id="method-capi_0fa04ae3cf9e49ac"></a>
## `stbtt_GetCodepointBitmapBox`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

то же, что stbtt_MakeCodepointBitmapSubpixel, но выполняется предварительная фильтрация (см. stbtt_PackSetOversampling)

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetCodepointBitmapBox`](../text.lm2#L2203):**

```lm2
text\font\stb\stbtt_GetCodepointBitmapBox(input_font input_codepoint input_scale_x input_scale_y input_ix0 input_iy0 input_ix1 input_iy1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2862)

Источник: [stb_truetype.h:915](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L915) · [stb_truetype.h:918](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L918) · [stb_truetype.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L918)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointBitmapBox](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L918)


<a id="method-capi_abc6931c06e702cc"></a>
## `stbtt_GetCodepointBitmapBoxSubpixel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

получить bbox растрового изображения, центрированный вокруг начала координат глифа; поэтому ширина растрового изображения равна ix1-ix0, высота — iy1-iy0, а место для размещения растрового изображения в левом верхнем углу — (leftSideBearing*scale,iy0). (Обратите внимание, что растровое изображение использует y-увеличение вниз, а фигура использует y-увеличение вверх, поэтому CodepointBitmapBox и CodepointBox инвертируются.)

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetCodepointBitmapBoxSubpixel`](../text.lm2#L2153):**

```lm2
text\font\stb\stbtt_GetCodepointBitmapBoxSubpixel(input_font input_codepoint input_scale_x input_scale_y input_shift_x input_shift_y input_ix0 input_iy0 input_ix1 input_iy1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2857)

Источник: [stb_truetype.h:919](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L919) · [stb_truetype.h:925](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L925) · [stb_truetype.h:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L925)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointBitmapBoxSubpixel](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L925)


<a id="method-capi_45c81b55e7b4835b"></a>
## `stbtt_GetCodepointBitmapSubpixel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

выделяет достаточно большое одноканальное растровое изображение с разрешением 8 бит на пиксель и отображает в нем указанный символ/глиф в указанном масштабе со сглаживанием. 0 — без покрытия (прозрачный), 255 — полностью закрытый (непрозрачный). *width и *height заполняются шириной и высотой растрового изображения, которые хранятся слева направо и сверху вниз.

xoff/yoff — это offset в пикселях от начала координат глифа до верхнего левого угла растрового изображения.

**Нативный результат:** `unsigned char *`.

**Форма вызова [`stbtt_GetCodepointBitmapSubpixel`](../text.lm2#L1925):**

```lm2
text\font\stb\stbtt_GetCodepointBitmapSubpixel(input_info input_scale_x input_scale_y input_shift_x input_shift_y input_codepoint input_width input_height input_xoff input_yoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:3897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3897)

Источник: [stb_truetype.h:892](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L892) · [stb_truetype.h:900](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L900) · [stb_truetype.h:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L900)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointBitmapSubpixel](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L900)


<a id="method-capi_9aac3fcb8f60a71b"></a>
## `stbtt_GetCodepointBox`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |
| `x0` | `@int` | Место возврата минимальной координаты x границ шрифта или глифа. † |
| `y0` | `@int` | Место возврата минимальной координаты y границ шрифта или глифа. † |
| `x1` | `@int` | Место возврата максимальной координаты x границ шрифта или глифа. † |
| `y1` | `@int` | Место возврата максимальной координаты y границ шрифта или глифа. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetCodepointBox ( const stbtt_fontinfo * info , int codepoint , int * x0 , int * y0 , int * x1 , int * y1 )
```

дополнительная сумма для добавления к значению 'advance' между ch1 и ch2

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetCodepointBox`](../text.lm2#L2321):**

```lm2
text\font\stb\stbtt_GetCodepointBox(input_info input_codepoint input_x0 input_y0 input_x1 input_y1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:1687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1687)

Источник: [stb_truetype.h:810](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L810) · [stb_truetype.h:812](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L812) · [stb_truetype.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L812)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointBox](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L812)


<a id="method-capi_a9204f079e2ed5f9"></a>
## `stbtt_GetCodepointHMetrics`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |
| `advanceWidth` | `@int` | Горизонтальное продвижение после глифа. † |
| `leftSideBearing` | `@int` | Расстояние от начала глифа до левой границы его контура. † |

```c
STBTT_DEF void stbtt_GetCodepointHMetrics ( const stbtt_fontinfo * info , int codepoint , int * advanceWidth , int * leftSideBearing )
```

положение и толщина подчеркивания, как определено в таблице "post".

Возвращает 1 в случае успеха (таблица присутствует), 0 в случае неудачи.

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetCodepointHMetrics`](../text.lm2#L2271):**

```lm2
text\font\stb\stbtt_GetCodepointHMetrics(input_info input_codepoint input_advanceWidth input_leftSideBearing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2714)

Источник: [stb_truetype.h:800](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L800) · [stb_truetype.h:804](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L804)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointHMetrics](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L804)


<a id="method-capi_113d407437c1314f"></a>
## `stbtt_GetCodepointKernAdvance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `ch1` | `int` | Первая кодовая точка Unicode кернинговой пары. † |
| `ch2` | `int` | Вторая кодовая точка Unicode кернинговой пары. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetCodepointKernAdvance ( const stbtt_fontinfo * info , int ch1 , int ch2 )
```

leftSideBearing — это offset от текущего горизонтального положения до левого края символа. advanceWidth — это offset от текущего горизонтального положения до следующего горизонтального положения. Они выражаются в немасштабированных координатах.

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetCodepointKernAdvance`](../text.lm2#L2242):**

```lm2
text\font\stb\stbtt_GetCodepointKernAdvance(input_info input_ch1 input_ch2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2707)

Источник: [stb_truetype.h:805](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L805) · [stb_truetype.h:809](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L809) · [stb_truetype.h:809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L809)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointKernAdvance](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L809)


<a id="method-capi_c81c40eb31d4d962"></a>
## `stbtt_GetCodepointSDF`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

**Форма вызова [`stbtt_GetCodepointSDF`](../text.lm2#L2029):**

```lm2
text\font\stb\stbtt_GetCodepointSDF(input_info input_scale input_codepoint input_padding input_onedge_value input_pixel_dist_scale input_width input_height input_xoff input_yoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:4884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4884)

Источник: [stb_truetype.h:966](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L966) · [stb_truetype.h:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L966)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointSDF](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L966)


<a id="method-capi_3307e57ef7bbf927"></a>
## `stbtt_GetCodepointSVG`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `unicode_codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |
| `svg` | `const_char_ptr_ptr` | Место возврата данных SVG-документа глифа. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetCodepointSVG ( const stbtt_fontinfo * info , int unicode_codepoint , const char * * svg )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetCodepointSVG`](../text.lm2#L2123):**

```lm2
text\font\stb\stbtt_GetCodepointSVG(input_info input_unicode_codepoint input_svg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2824)

Источник: [stb_truetype.h:878](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L878) · [stb_truetype.h:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L878)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointSVG](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L878)


<a id="method-capi_9a6724ce88b93923"></a>
## `stbtt_GetCodepointShape`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `unicode_codepoint` | `int` | Кодовая точка Unicode, для которой обрабатывается глиф. † |
| `vertices` | `@@stbtt_vertex` | Место возврата массива вершин контура глифа. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetCodepointShape ( const stbtt_fontinfo * info , int unicode_codepoint , stbtt_vertex * * vertices )
```

возвращает ненулевое значение, если для этого глифа ничего не нарисовано

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetCodepointShape`](../text.lm2#L2368):**

```lm2
text\font\stb\stbtt_GetCodepointShape(input_info input_unicode_codepoint input_vertices)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:1635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1635)

Источник: [stb_truetype.h:860](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L860) · [stb_truetype.h:862](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L862) · [stb_truetype.h:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L862)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointShape](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L862)


<a id="method-capi_0f3421ec8b0096aa"></a>
## `stbtt_GetFontBoundingBox`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `x0` | `@int` | Место возврата минимальной координаты x границ шрифта или глифа. † |
| `y0` | `@int` | Место возврата минимальной координаты y границ шрифта или глифа. † |
| `x1` | `@int` | Место возврата максимальной координаты x границ шрифта или глифа. † |
| `y1` | `@int` | Место возврата максимальной координаты y границ шрифта или глифа. † |

```c
STBTT_DEF void stbtt_GetFontBoundingBox ( const stbtt_fontinfo * info , int * x0 , int * y0 , int * x1 , int * y1 )
```

аналогичен GetFontVMetrics, но возвращает значения "typographic" из таблицы OS/2  (специфично для файлов MS/Windows TTF).

Возвращает 1 в случае успеха (таблица присутствует), 0 в случае неудачи.

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetFontBoundingBox`](../text.lm2#L2490):**

```lm2
text\font\stb\stbtt_GetFontBoundingBox(input_info input_x0 input_y0 input_x1 input_y1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2749)

Источник: [stb_truetype.h:791](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L791) · [stb_truetype.h:796](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L796) · [stb_truetype.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L796)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetFontBoundingBox](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L796)


<a id="method-capi_3e5fd449fa1ed91d"></a>
## `stbtt_GetFontHMetrics`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `vertTypoAscender` | `@int` | Место возврата вертикальной типографской метрики верхнего выноса. † |
| `vertTypoDescender` | `@int` | Место возврата вертикальной типографской метрики нижнего выноса. † |
| `vertTypoLineGap` | `@int` | Место возврата вертикального типографского межстрочного интервала. † |

```c
STBTT_DEF void stbtt_GetFontHMetrics ( const stbtt_fontinfo * info , int * vertTypoAscender , int * vertTypoDescender , int * vertTypoLineGap )
```

восхождение — это координата над базовой линией, на которую простирается шрифт; спуск — это координата ниже базовой линии, на которую расширяется шрифт (т. е. обычно она отрицательна) lineGap — это расстояние между спуском одной строки и подъемом следующей строки... поэтому вам следует увеличить вертикальное положение на "*ascent - *descent + *lineGap", они выражены в немасштабированных координатах, поэтому вы должны умножить на коэффициент масштабирования для данного размера

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetFontHMetrics`](../text.lm2#L2471):**

```lm2
text\font\stb\stbtt_GetFontHMetrics(input_info input_vertTypoAscender input_vertTypoDescender input_vertTypoLineGap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2731)

Источник: [stb_truetype.h:780](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L780) · [stb_truetype.h:787](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L787) · [stb_truetype.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L787)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetFontHMetrics](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L787)


<a id="method-capi_b7d3d3b0e0ccc2fa"></a>
## `stbtt_GetFontNameDefault`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `output_buffer` | `@char` | Целевой буфер выбранного имени шрифта по умолчанию. † |
| `output_buffer_len` | `size_t` | Длина или размер данных, на которые ссылается `output_buffer`. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetFontNameDefault ( const stbtt_fontinfo * font , char * output_buffer , size_t output_buffer_len )
```

возвращает string (которая может быть byte double с обратным порядком byte, например, для Юникода) и помещает длину в byte в *length.

некоторые значения идентификаторов приведены ниже; подробнее см. спецификацию truetype:
https://developer.apple.com/fonts/TrueType-Reference-Manual/RM06/Chap6name.html
http://www.microsoft.com/typography/otspec/name.htm

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetFontNameDefault`](../text.lm2#L2384):**

```lm2
text\font\stb\stbtt_GetFontNameDefault(input_font input_output_buffer input_output_buffer_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:5041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5041)

Источник: [stb_truetype.h:1054](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1054) · [stb_truetype.h:1061](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1061) · [stb_truetype.h:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L1061)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetFontNameDefault](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1061)


<a id="method-capi_a7978dd191a94fd7"></a>
## `stbtt_GetFontNameString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `length` | `@int` | Место возврата длины выбранной записи имени шрифта в байтах. † |
| `platformID` | `int` | Идентификатор платформы для выбора записи имени шрифта. † |
| `encodingID` | `int` | Идентификатор кодировки для выбора записи имени шрифта. † |
| `languageID` | `int` | Идентификатор языка для выбора записи имени шрифта. † |
| `nameID` | `int` | Идентификатор категории записи имени. † |

**Тип результата LMX:** `const_char_ptr`.

```c
STBTT_DEF const char * stbtt_GetFontNameString ( const stbtt_fontinfo * font , int * length , int platformID , int encodingID , int languageID , int nameID )
```

возвращает 1/0 , идентична ли первая string, интерпретируемая как utf8, второй string, интерпретируемой как utf16 с прямым порядком байтов... полезно для string из следующей функции

**Нативный результат:** `const char *`.

**Форма вызова [`stbtt_GetFontNameString`](../text.lm2#L2406):**

```lm2
text\font\stb\stbtt_GetFontNameString(input_font input_length input_platformID input_encodingID input_languageID input_nameID)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:4946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4946)

Источник: [stb_truetype.h:1050](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1050) · [stb_truetype.h:1053](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1053) · [stb_truetype.h:1053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L1053)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetFontNameString](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1053)


<a id="method-capi_a63cb12e8e481b00"></a>
## `stbtt_GetFontOffsetForIndex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_uchar_ptr` | Байты шрифта TrueType/OpenType или коллекции шрифтов. † |
| `index` | `int` | Индекс шрифта во входной коллекции шрифтов. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetFontOffsetForIndex ( const unsigned char * data , int index )
```

Эта function определит количество шрифтов в файле шрифтов. Файлы коллекции TrueType (.ttc) могут содержать несколько шрифтов, а файлы шрифтов TrueType (.ttf) содержат только один шрифт. Количество шрифтов можно использовать для индексации с помощью предыдущей function, где index находится в диапазоне от нуля до одного меньше, чем общее количество шрифтов. В случае возникновения ошибки возвращается -1.

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetFontOffsetForIndex`](../text.lm2#L1793):**

```lm2
text\font\stb\stbtt_GetFontOffsetForIndex(input_data input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:5186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5186)

Источник: [stb_truetype.h:702](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L702) · [stb_truetype.h:708](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L708) · [stb_truetype.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L708)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetFontOffsetForIndex](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L708)


<a id="method-capi_a8c582c985c251ae"></a>
## `stbtt_GetFontUnderlineMetrics`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `position` | `@int` | Место возврата положения подчёркивания шрифта. † |
| `thickness` | `@int` | Место возврата толщины подчёркивания шрифта. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetFontUnderlineMetrics ( const stbtt_fontinfo * info , int * position , int * thickness )
```

ограничивающая рамка вокруг всех возможных символов

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetFontUnderlineMetrics`](../text.lm2#L2421):**

```lm2
text\font\stb\stbtt_GetFontUnderlineMetrics(input_info input_position input_thickness)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2757)

Источник: [stb_truetype.h:797](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L797) · [stb_truetype.h:799](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L799) · [stb_truetype.h:799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L799)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetFontUnderlineMetrics](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L799)


<a id="method-capi_b0a4056c7052fe65"></a>
## `stbtt_GetFontVMetrics`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `ascent` | `@int` | Метрика высоты шрифта над базовой линией. † |
| `descent` | `@int` | Метрика глубины шрифта под базовой линией. † |
| `lineGap` | `@int` | Метрика дополнительного межстрочного интервала шрифта. † |

```c
STBTT_DEF void stbtt_GetFontVMetrics ( const stbtt_fontinfo * info , int * ascent , int * descent , int * lineGap )
```

вычисляет коэффициент масштабирования для создания шрифта, размер EM которого сопоставлен с высотой 'pixels'. Вероятно, это то, что вычисляют традиционные API, но я не уверен.

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetFontVMetrics`](../text.lm2#L2438):**

```lm2
text\font\stb\stbtt_GetFontVMetrics(input_info input_ascent input_descent input_lineGap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2724)

Источник: [stb_truetype.h:775](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L775) · [stb_truetype.h:779](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L779)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetFontVMetrics](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L779)


<a id="method-capi_013af1b2b2453109"></a>
## `stbtt_GetFontVMetricsOS2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `typoAscent` | `@int` | Метрика высоты шрифта над базовой линией. † |
| `typoDescent` | `@int` | Метрика глубины шрифта под базовой линией. † |
| `typoLineGap` | `@int` | Метрика дополнительного межстрочного интервала шрифта. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetFontVMetricsOS2 ( const stbtt_fontinfo * info , int * typoAscent , int * typoDescent , int * typoLineGap )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetFontVMetricsOS2`](../text.lm2#L2453):**

```lm2
text\font\stb\stbtt_GetFontVMetricsOS2(input_info input_typoAscent input_typoDescent input_typoLineGap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2738)

Источник: [stb_truetype.h:790](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L790)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetFontVMetricsOS2](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L790)


<a id="method-capi_fa89d79d6f8641eb"></a>
## `stbtt_GetGlyphBitmap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

то же, что stbtt_GetCodepointBitmapBox, но для персонажа можно указать субпиксельный сдвиг

Следующие function эквивалентны вышеуказанным function, но работают с index глифов вместо кодовых точек Unicode (для эффективности)

**Нативный результат:** `unsigned char *`.

**Форма вызова [`stbtt_GetGlyphBitmap`](../text.lm2#L2001):**

```lm2
text\font\stb\stbtt_GetGlyphBitmap(input_info input_scale_x input_scale_y input_glyph input_width input_height input_xoff input_yoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:3868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3868)

Источник: [stb_truetype.h:926](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L926) · [stb_truetype.h:931](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L931) · [stb_truetype.h:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L931)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphBitmap](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L931)


<a id="method-capi_83c3387019b897ff"></a>
## `stbtt_GetGlyphBitmapBox`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

**Форма вызова [`stbtt_GetGlyphBitmapBox`](../text.lm2#L2225):**

```lm2
text\font\stb\stbtt_GetGlyphBitmapBox(input_font input_glyph input_scale_x input_scale_y input_ix0 input_iy0 input_ix1 input_iy1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2852)

Источник: [stb_truetype.h:936](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L936) · [stb_truetype.h:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L936)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphBitmapBox](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L936)


<a id="method-capi_0b33d68b6dea4f41"></a>
## `stbtt_GetGlyphBitmapBoxSubpixel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

**Форма вызова [`stbtt_GetGlyphBitmapBoxSubpixel`](../text.lm2#L2179):**

```lm2
text\font\stb\stbtt_GetGlyphBitmapBoxSubpixel(input_font input_glyph input_scale_x input_scale_y input_shift_x input_shift_y input_ix0 input_iy0 input_ix1 input_iy1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2834)

Источник: [stb_truetype.h:937](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L937) · [stb_truetype.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L937)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphBitmapBoxSubpixel](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L937)


<a id="method-capi_0e477a172496d271"></a>
## `stbtt_GetGlyphBitmapSubpixel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

**Форма вызова [`stbtt_GetGlyphBitmapSubpixel`](../text.lm2#L1952):**

```lm2
text\font\stb\stbtt_GetGlyphBitmapSubpixel(input_info input_scale_x input_scale_y input_shift_x input_shift_y input_glyph input_width input_height input_xoff input_yoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:3828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3828)

Источник: [stb_truetype.h:932](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L932) · [stb_truetype.h:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphBitmapSubpixel](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L932)


<a id="method-capi_92af9fea25f18ebb"></a>
## `stbtt_GetGlyphBox`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

**Форма вызова [`stbtt_GetGlyphBox`](../text.lm2#L2340):**

```lm2
text\font\stb\stbtt_GetGlyphBox(input_info input_glyph_index input_x0 input_y0 input_x1 input_y1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:1671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1671)

Источник: [stb_truetype.h:818](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L818) · [stb_truetype.h:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L818)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphBox](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L818)


<a id="method-capi_489d9036355a66ef"></a>
## `stbtt_GetGlyphHMetrics`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `glyph_index` | `int` | Индекс глифа в шрифте. † |
| `advanceWidth` | `@int` | Горизонтальное продвижение после глифа. † |
| `leftSideBearing` | `@int` | Расстояние от начала глифа до левой границы его контура. † |

```c
STBTT_DEF void stbtt_GetGlyphHMetrics ( const stbtt_fontinfo * info , int glyph_index , int * advanceWidth , int * leftSideBearing )
```

Получает ограничивающую рамку видимой части глифа в немасштабированных координатах.

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetGlyphHMetrics`](../text.lm2#L2300):**

```lm2
text\font\stb\stbtt_GetGlyphHMetrics(input_info input_glyph_index input_advanceWidth input_leftSideBearing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2363)

Источник: [stb_truetype.h:813](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L813) · [stb_truetype.h:815](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L815)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphHMetrics](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L815)


<a id="method-capi_c72f68e197285ca7"></a>
## `stbtt_GetGlyphKernAdvance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `glyph1` | `int` | Первый индекс глифа кернинговой пары. † |
| `glyph2` | `int` | Второй индекс глифа кернинговой пары. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetGlyphKernAdvance ( const stbtt_fontinfo * info , int glyph1 , int glyph2 )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetGlyphKernAdvance`](../text.lm2#L2255):**

```lm2
text\font\stb\stbtt_GetGlyphKernAdvance(input_info input_glyph1 input_glyph2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2694)

Источник: [stb_truetype.h:817](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L817) · [stb_truetype.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L817)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphKernAdvance](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L817)


<a id="method-capi_46c1e3194b691975"></a>
## `stbtt_GetGlyphSDF`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

освобождает растровое изображение SDF, расположенное ниже

**Нативный результат:** `unsigned char *`.

**Форма вызова [`stbtt_GetGlyphSDF`](../text.lm2#L2057):**

```lm2
text\font\stb\stbtt_GetGlyphSDF(input_info input_scale input_glyph input_padding input_onedge_value input_pixel_dist_scale input_width input_height input_xoff input_yoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:4692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4692)

Источник: [stb_truetype.h:963](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L963) · [stb_truetype.h:965](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L965) · [stb_truetype.h:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L965)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphSDF](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L965)


<a id="method-capi_796693376c813002"></a>
## `stbtt_GetGlyphSVG`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `gl` | `int` | Индекс глифа, для которого запрашивается SVG-документ. † |
| `svg` | `const_char_ptr_ptr` | Место возврата данных SVG-документа глифа. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetGlyphSVG ( const stbtt_fontinfo * info , int gl , const char * * svg )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetGlyphSVG`](../text.lm2#L2110):**

```lm2
text\font\stb\stbtt_GetGlyphSVG(input_info input_gl input_svg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2807)

Источник: [stb_truetype.h:879](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L879) · [stb_truetype.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L879)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphSVG](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L879)


<a id="method-capi_9a81821d53cfb931"></a>
## `stbtt_GetGlyphShape`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `glyph_index` | `int` | Индекс глифа в шрифте. † |
| `vertices` | `@@stbtt_vertex` | Место возврата массива вершин контура глифа. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetGlyphShape ( const stbtt_fontinfo * info , int glyph_index , stbtt_vertex * * vertices )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetGlyphShape`](../text.lm2#L2354):**

```lm2
text\font\stb\stbtt_GetGlyphShape(input_info input_glyph_index input_vertices)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2355)

Источник: [stb_truetype.h:863](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L863) · [stb_truetype.h:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L863)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphShape](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L863)


<a id="method-capi_461d6ab56b748f98"></a>
## `stbtt_GetGlyphVMetrics`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `glyph_index` | `int` | Индекс глифа в шрифте. † |
| `advanceHeight` | `@int` | Место возврата вертикального продвижения глифа. † |
| `topSideBearing` | `@int` | Место возврата верхнего бокового поля глифа. † |

```c
STBTT_DEF void stbtt_GetGlyphVMetrics ( const stbtt_fontinfo * info , int glyph_index , int * advanceHeight , int * topSideBearing )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetGlyphVMetrics`](../text.lm2#L2285):**

```lm2
text\font\stb\stbtt_GetGlyphVMetrics(input_info input_glyph_index input_advanceHeight input_topSideBearing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2375)

Источник: [stb_truetype.h:816](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L816) · [stb_truetype.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L816)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphVMetrics](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L816)


<a id="method-capi_005b33f77b8b2ad4"></a>
## `stbtt_GetKerningTable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `table` | `@stbtt_kerningentry` | Целевой массив записей кернинговых пар шрифта. † |
| `table_length` | `int` | Длина или размер данных, на которые ссылается `table`. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetKerningTable ( const stbtt_fontinfo * info , stbtt_kerningentry * table , int table_length )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetKerningTable`](../text.lm2#L2504):**

```lm2
text\font\stb\stbtt_GetKerningTable(input_info input_table input_table_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2396)

Источник: [stb_truetype.h:829](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L829) · [stb_truetype.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L829)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetKerningTable](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L829)


<a id="method-capi_188da48024c3241a"></a>
## `stbtt_GetKerningTableLength`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetKerningTableLength ( const stbtt_fontinfo * info )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetKerningTableLength`](../text.lm2#L2920):**

```lm2
text\font\stb\stbtt_GetKerningTableLength(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2381)

Источник: [stb_truetype.h:828](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L828)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetKerningTableLength](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L828)


<a id="method-capi_2b0769f198608214"></a>
## `stbtt_GetNumberOfFonts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_uchar_ptr` | Байты шрифта TrueType/OpenType или коллекции шрифтов. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_GetNumberOfFonts ( const unsigned char * data )
```

///////////////////////////////////////////////////////////////////////////

FONT LOADING

**Нативный результат:** `int`.

**Форма вызова [`stbtt_GetNumberOfFonts`](../text.lm2#L1743):**

```lm2
text\font\stb\stbtt_GetNumberOfFonts(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:5191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5191)

Источник: [stb_truetype.h:695](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L695) · [stb_truetype.h:701](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L701) · [stb_truetype.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L701)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetNumberOfFonts](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L701)


<a id="method-capi_08a4515e10f25499"></a>
## `stbtt_GetPackedQuad`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chardata` | `@const_stbtt_packedchar` | Записи метрик глифов и их размещения в атласе для подготовленных символов. † |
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

Если пропустить != 0, это указывает stb_truetype пропустить любые кодовые точки, для которых нет соответствующего глифа. Если Skip=0, что является значением по умолчанию, то кодовые точки без глифа получают глиф "missing character" шрифта, который по соглашению обычно представляет собой пустое поле.

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetPackedQuad`](../text.lm2#L2714):**

```lm2
text\font\stb\stbtt_GetPackedQuad(input_chardata input_pw input_ph input_char_index input_xpos input_ypos input_q input_align_to_integer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:4480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4480)

Источник: [stb_truetype.h:656](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L656) · [stb_truetype.h:661](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L661) · [stb_truetype.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L661) · [stb_truetype.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L662) · [stb_truetype.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L664) · [stb_truetype.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L663)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetPackedQuad](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L661)


<a id="method-capi_e8233bff2977512d"></a>
## `stbtt_GetScaledFontVMetrics`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fontdata` | `const_uchar_ptr` | Байты шрифта TrueType/OpenType или коллекции шрифтов. † |
| `index` | `int` | Индекс шрифта во входной коллекции шрифтов. † |
| `size` | `float` | Запрошенный размер шрифта для масштабирования вертикальных метрик. † |
| `ascent` | `@float` | Метрика высоты шрифта над базовой линией. † |
| `descent` | `@float` | Метрика глубины шрифта под базовой линией. † |
| `lineGap` | `@float` | Метрика дополнительного межстрочного интервала шрифта. † |

```c
STBTT_DEF void stbtt_GetScaledFontVMetrics ( const unsigned char * fontdata , int index , float size , float * ascent , float * descent , float * lineGap )
```

**Нативный результат:** `void`.

**Форма вызова [`stbtt_GetScaledFontVMetrics`](../text.lm2#L1812):**

```lm2
text\font\stb\stbtt_GetScaledFontVMetrics(input_fontdata input_index input_size input_ascent input_descent input_lineGap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:4467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4467)

Источник: [stb_truetype.h:568](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L568) · [stb_truetype.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L568)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetScaledFontVMetrics](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L568)


<a id="method-capi_064eb1312e950004"></a>
## `stbtt_InitFont`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `data` | `const_uchar_ptr` | Байты шрифта TrueType/OpenType или коллекции шрифтов. † |
| `offset` | `int` | Смещение выбранного шрифта в байтах внутри данных шрифтов. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_InitFont ( stbtt_fontinfo * info , const unsigned char * data , int offset )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_InitFont`](../text.lm2#L2760):**

```lm2
text\font\stb\stbtt_InitFont(input_info input_data input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:5196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5196)

Источник: [stb_truetype.h:737](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L737) · [stb_truetype.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L737)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_InitFont](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L737)


<a id="method-capi_734526c0ee35157a"></a>
## `stbtt_IsGlyphEmpty`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `glyph_index` | `int` | Индекс глифа в шрифте. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_IsGlyphEmpty ( const stbtt_fontinfo * info , int glyph_index )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_IsGlyphEmpty`](../text.lm2#L2081):**

```lm2
text\font\stb\stbtt_IsGlyphEmpty(input_info input_glyph_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:1692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1692)

Источник: [stb_truetype.h:859](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L859)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_IsGlyphEmpty](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L859)


<a id="method-capi_63faa20bd83e533c"></a>
## `stbtt_MakeCodepointBitmap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

то же, что stbtt_GetCodepointBitmap, но для персонажа можно указать субпиксельный сдвиг

**Нативный результат:** `void`.

**Форма вызова [`stbtt_MakeCodepointBitmap`](../text.lm2#L2666):**

```lm2
text\font\stb\stbtt_MakeCodepointBitmap(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:3917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3917)

Источник: [stb_truetype.h:901](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L901) · [stb_truetype.h:904](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L904) · [stb_truetype.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L904)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_MakeCodepointBitmap](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L904)


<a id="method-capi_680ed38b98edbeed"></a>
## `stbtt_MakeCodepointBitmapSubpixel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

то же самое, что stbtt_GetCodepointBitmap, но вы передаете в storage растровое изображение в виде 'output', с интервалом между строками 'out_stride' byte. растровое изображение обрезается до out_w/out_h bytes. Вызовите stbtt_GetCodepointBitmapBox, чтобы сначала получить информацию о ширине, высоте и расположении.

**Нативный результат:** `void`.

**Форма вызова [`stbtt_MakeCodepointBitmapSubpixel`](../text.lm2#L2616):**

```lm2
text\font\stb\stbtt_MakeCodepointBitmapSubpixel(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:3907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3907)

Источник: [stb_truetype.h:905](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L905) · [stb_truetype.h:910](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L910) · [stb_truetype.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L910)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_MakeCodepointBitmapSubpixel](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L910)


<a id="method-capi_a0a81f19afa31936"></a>
## `stbtt_MakeCodepointBitmapSubpixelPrefilter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

то же, что stbtt_MakeCodepointBitmap, но для персонажа можно указать субпиксельный сдвиг

**Нативный результат:** `void`.

**Форма вызова [`stbtt_MakeCodepointBitmapSubpixelPrefilter`](../text.lm2#L2586):**

```lm2
text\font\stb\stbtt_MakeCodepointBitmapSubpixelPrefilter(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_oversample_x input_oversample_y input_sub_x input_sub_y input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:3902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3902)

Источник: [stb_truetype.h:911](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L911) · [stb_truetype.h:914](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L914) · [stb_truetype.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L914)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_MakeCodepointBitmapSubpixelPrefilter](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L914)


<a id="method-capi_031a6f26cb84b557"></a>
## `stbtt_MakeGlyphBitmap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

**Форма вызова [`stbtt_MakeGlyphBitmap`](../text.lm2#L2688):**

```lm2
text\font\stb\stbtt_MakeGlyphBitmap(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_glyph)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:3892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3892)

Источник: [stb_truetype.h:933](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L933) · [stb_truetype.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L933)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_MakeGlyphBitmap](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L933)


<a id="method-capi_a52be9f9ed95f5f4"></a>
## `stbtt_MakeGlyphBitmapSubpixel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

**Форма вызова [`stbtt_MakeGlyphBitmapSubpixel`](../text.lm2#L2642):**

```lm2
text\font\stb\stbtt_MakeGlyphBitmapSubpixel(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_glyph)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:3873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3873)

Источник: [stb_truetype.h:934](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L934) · [stb_truetype.h:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L934)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_MakeGlyphBitmapSubpixel](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L934)


<a id="method-capi_c082555542385f1f"></a>
## `stbtt_MakeGlyphBitmapSubpixelPrefilter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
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

**Форма вызова [`stbtt_MakeGlyphBitmapSubpixelPrefilter`](../text.lm2#L2551):**

```lm2
text\font\stb\stbtt_MakeGlyphBitmapSubpixelPrefilter(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_oversample_x input_oversample_y input_sub_x input_sub_y input_glyph)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:4299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4299)

Источник: [stb_truetype.h:935](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L935) · [stb_truetype.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L935)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_MakeGlyphBitmapSubpixelPrefilter](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L935)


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

**Форма вызова [`stbtt_PackBegin`](../text.lm2#L2876):**

```lm2
text\font\stb\stbtt_PackBegin(input_spc input_pixels input_width input_height input_stride_in_bytes input_padding input_alloc_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:4072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4072)

Источник: [stb_truetype.h:592](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L592) · [stb_truetype.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L592)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackBegin](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L592)


<a id="method-capi_f5a045ed7289a027"></a>
## `stbtt_PackEnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Контекст размещения глифов в атласе. † |

```c
STBTT_DEF void stbtt_PackEnd ( stbtt_pack_context * spc )
```

Инициализирует context упаковки, хранящийся в переданном stbtt_pack_context. Будущие вызовы, использующие этот context, будут упаковывать символы в переданное здесь растровое изображение: растровое изображение канала 1, имеющее ширину * высоту. stride_in_bytes — это расстояние от одной строки до другой (или 0, что означает, что они плотно прилегают друг к другу). "padding" — это величина заполнения между каждым символом (обычно вам нужен '1' для растровых изображений, которые вы будете использовать в качестве texture с билинейной фильтрацией).

Возвращает 0 в случае неудачи и 1 в случае успеха.

**Нативный результат:** `void`.

**Форма вызова [`stbtt_PackEnd`](../text.lm2#L2933):**

```lm2
text\font\stb\stbtt_PackEnd(input_spc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:4104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4104)

Источник: [stb_truetype.h:593](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L593) · [stb_truetype.h:603](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L603)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackEnd](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L603)


<a id="method-capi_c040ced8deb7e132"></a>
## `stbtt_PackFontRange`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Контекст размещения глифов в атласе. † |
| `fontdata` | `const_uchar_ptr` | Байты шрифта TrueType/OpenType или коллекции шрифтов. † |
| `font_index` | `int` | Индекс шрифта в коллекции шрифтов. † |
| `font_size` | `float` | Запрошенный размер шрифта в интерпретации API упаковки шрифтов. † |
| `first_unicode_char_in_range` | `int` | Кодовая точка Unicode первого символа диапазона. † |
| `num_chars_in_range` | `int` | Количество символов Unicode в упаковываемом диапазоне. † |
| `chardata_for_range` | `@stbtt_packedchar` | Записи метрик глифов и их размещения в атласе для подготовленных символов. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_PackFontRange ( stbtt_pack_context * spc , const unsigned char * fontdata , int font_index , float font_size , int first_unicode_char_in_range , int num_chars_in_range , stbtt_packedchar * chardata_for_range )
```

Очищает context упаковки и освобождает всю memory.

**Нативный результат:** `int`.

**Форма вызова [`stbtt_PackFontRange`](../text.lm2#L2783):**

```lm2
text\font\stb\stbtt_PackFontRange(input_spc input_fontdata input_font_index input_font_size input_first_unicode_char_in_range input_num_chars_in_range input_chardata_for_range)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:4455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4455)

Источник: [stb_truetype.h:604](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L604) · [stb_truetype.h:608](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L608) · [stb_truetype.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L608)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackFontRange](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L608)


<a id="method-capi_953f8a6f064acbd9"></a>
## `stbtt_PackFontRanges`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Контекст размещения глифов в атласе. † |
| `fontdata` | `const_uchar_ptr` | Байты шрифта TrueType/OpenType или коллекции шрифтов. † |
| `font_index` | `int` | Индекс шрифта в коллекции шрифтов. † |
| `ranges` | `@stbtt_pack_range` | Диапазоны символов и настройки упаковки шрифта для каждого диапазона. † |
| `num_ranges` | `int` | Количество элементов `ranges`. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_PackFontRanges ( stbtt_pack_context * spc , const unsigned char * fontdata , int font_index , stbtt_pack_range * ranges , int num_ranges )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_PackFontRanges`](../text.lm2#L2801):**

```lm2
text\font\stb\stbtt_PackFontRanges(input_spc input_fontdata input_font_index input_ranges input_num_ranges)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:4419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4419)

Источник: [stb_truetype.h:633](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L633) · [stb_truetype.h:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L633)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackFontRanges](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L633)


<a id="method-capi_f1aabfbcccd96c88"></a>
## `stbtt_PackFontRangesGatherRects`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Контекст размещения глифов в атласе. † |
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `ranges` | `@stbtt_pack_range` | Диапазоны символов и настройки упаковки шрифта для каждого диапазона. † |
| `num_ranges` | `int` | Количество элементов `ranges`. † |
| `rects` | `@stbrp_rect` | Прямоугольники глифов, используемые при упаковке атласа шрифта. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_PackFontRangesGatherRects ( stbtt_pack_context * spc , const stbtt_fontinfo * info , stbtt_pack_range * ranges , int num_ranges , stbrp_rect * rects )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_PackFontRangesGatherRects`](../text.lm2#L2832):**

```lm2
text\font\stb\stbtt_PackFontRangesGatherRects(input_spc input_info input_ranges input_num_ranges input_rects)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:4264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4264)

Источник: [stb_truetype.h:667](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L667) · [stb_truetype.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L667)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackFontRangesGatherRects](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L667)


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

**Форма вызова [`stbtt_PackFontRangesPackRects`](../text.lm2#L2854):**

```lm2
text\font\stb\stbtt_PackFontRangesPackRects(input_spc input_rects input_num_rects)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:4414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4414)

Источник: [stb_truetype.h:668](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L668) · [stb_truetype.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L668)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackFontRangesPackRects](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L668)


<a id="method-capi_e594ce634eeed8a3"></a>
## `stbtt_PackFontRangesRenderIntoRects`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Контекст размещения глифов в атласе. † |
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `ranges` | `@stbtt_pack_range` | Диапазоны символов и настройки упаковки шрифта для каждого диапазона. † |
| `num_ranges` | `int` | Количество элементов `ranges`. † |
| `rects` | `@stbrp_rect` | Прямоугольники глифов, используемые при упаковке атласа шрифта. † |

**Тип результата LMX:** `int`.

```c
STBTT_DEF int stbtt_PackFontRangesRenderIntoRects ( stbtt_pack_context * spc , const stbtt_fontinfo * info , stbtt_pack_range * ranges , int num_ranges , stbrp_rect * rects )
```

**Нативный результат:** `int`.

**Форма вызова [`stbtt_PackFontRangesRenderIntoRects`](../text.lm2#L2841):**

```lm2
text\font\stb\stbtt_PackFontRangesRenderIntoRects(input_spc input_info input_ranges input_num_ranges input_rects)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:4323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4323)

Источник: [stb_truetype.h:669](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L669) · [stb_truetype.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L669)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackFontRangesRenderIntoRects](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L669)


<a id="method-capi_cf3483946d7657a4"></a>
## `stbtt_PackSetOversampling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Контекст размещения глифов в атласе. † |
| `h_oversample` | `uint` | Коэффициент горизонтальной избыточной дискретизации при растеризации глифов. † |
| `v_oversample` | `uint` | Коэффициент вертикальной избыточной дискретизации при растеризации глифов. † |

```c
STBTT_DEF void stbtt_PackSetOversampling ( stbtt_pack_context * spc , unsigned int h_oversample , unsigned int v_oversample )
```

Создает растровые изображения символов из нескольких диапазонов символов, хранящихся в диапазонах. Обычно это создает более упакованное растровое изображение, чем несколько вызовов stbtt_PackFontRange. Обратите внимание, что вы можете вызывать это несколько раз в пределах одного PackBegin/PackEnd.

**Нативный результат:** `void`.

**Форма вызова [`stbtt_PackSetOversampling`](../text.lm2#L2892):**

```lm2
text\font\stb\stbtt_PackSetOversampling(input_spc input_h_oversample input_v_oversample)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:4110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4110)

Источник: [stb_truetype.h:634](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L634) · [stb_truetype.h:639](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L639) · [stb_truetype.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L639)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackSetOversampling](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L639)


<a id="method-capi_ee76426260126798"></a>
## `stbtt_PackSetSkipMissingCodepoints`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Контекст размещения глифов в атласе. † |
| `skip` | `int` | Признак пропуска отсутствующих кодовых точек при упаковке шрифта. † |

```c
STBTT_DEF void stbtt_PackSetSkipMissingCodepoints ( stbtt_pack_context * spc , int skip )
```

Передискретизация шрифта повышает качество за счет более качественного позиционирования субпикселей и особенно ценна при меньших размерах текста.

Эта function устанавливает величину передискретизации для всех последующих вызовов stbtt_PackFontRange(s) или stbtt_PackFontRangesGatherRects для данного context пакета. Значение по умолчанию (без передискретизации) достигается с помощью h_oversample=1
 и v_oversample=1. . Общее количество необходимых пикселей h_oversample*v_oversample  больше, чем значение по умолчанию; например, передискретизация 2x2 требует в 4 раза больше памяти, чем 1x1. Для достижения наилучших результатов визуализируйте texture с передискретизацией с помощью билинейной фильтрации. Посмотрите файл readme в stb/tests/oversample для получения информации о шрифтах с избыточной выборкой.

Для использования с PackFontRangesGather и т. д. необходимо установить его перед вызовом PackFontRangesGatherRects.

**Нативный результат:** `void`.

**Форма вызова [`stbtt_PackSetSkipMissingCodepoints`](../text.lm2#L2814):**

```lm2
text\font\stb\stbtt_PackSetSkipMissingCodepoints(input_spc input_skip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:4120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4120)

Источник: [stb_truetype.h:640](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L640) · [stb_truetype.h:655](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L655) · [stb_truetype.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L655)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackSetSkipMissingCodepoints](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L655)


<a id="method-capi_fb7dd1bb3b3e8b53"></a>
## `stbtt_Rasterize`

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

растрировать фигуру с помощью квадратичного Безье в растровое изображение

**Нативный результат:** `void`.

**Форма вызова [`stbtt_Rasterize`](../text.lm2#L2746):**

```lm2
text\font\stb\stbtt_Rasterize(input_result input_flatness_in_pixels input_vertices input_num_verts input_scale_x input_scale_y input_shift_x input_shift_y input_x_off input_y_off input_invert input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:3810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3810)

Источник: [stb_truetype.h:947](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L947) · [stb_truetype.h:948](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L948) · [stb_truetype.h:949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L949) · [stb_truetype.h:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L955) · [stb_truetype.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L951) · [stb_truetype.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L948) · [stb_truetype.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L952) · [stb_truetype.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L953) · [stb_truetype.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L950) · [stb_truetype.h:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L954)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_Rasterize](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L948)


<a id="method-capi_24bd89dac92d4325"></a>
## `stbtt_ScaleForMappingEmToPixels`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `pixels` | `float` | Размер квадрата em шрифта в пикселях. † |

**Тип результата LMX:** `float`.

```c
STBTT_DEF float stbtt_ScaleForMappingEmToPixels ( const stbtt_fontinfo * info , float pixels )
```

вычисляет коэффициент масштабирования для создания шрифта шириной 'pixels'. Ширина измеряется как расстояние от левого подшипника до правого подшипника.

**Нативный результат:** `float`.

**Форма вызова [`stbtt_ScaleForMappingEmToPixels`](../text.lm2#L1875):**

```lm2
text\font\stb\stbtt_ScaleForMappingEmToPixels(input_info input_pixels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2779)

Источник: [stb_truetype.h:771](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L771) · [stb_truetype.h:774](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L774) · [stb_truetype.h:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L774)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_ScaleForMappingEmToPixels](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L774)


<a id="method-capi_949ec7b55761d7bc"></a>
## `stbtt_ScaleForPixelHeight`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `pixels` | `float` | Запрошенная высота шрифта в пикселях. † |

**Тип результата LMX:** `float`.

```c
STBTT_DEF float stbtt_ScaleForPixelHeight ( const stbtt_fontinfo * info , float pixels )
```

Если вы собираетесь выполнить несколько операций над одним и тем же символом и хотите ускорить процесс, вызовите эту function с символом, который собираетесь обрабатывать, а затем используйте function на основе глифов вместо function на основе кодовых точек. Возвращает 0, если код символа не определен в шрифте.

///////////////////////////////////////////////////////////////////////////

CHARACTER PROPERTIES

**Нативный результат:** `float`.

**Форма вызова [`stbtt_ScaleForPixelHeight`](../text.lm2#L1884):**

```lm2
text\font\stb\stbtt_ScaleForPixelHeight(input_info input_pixels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2767)

Источник: [stb_truetype.h:750](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L750) · [stb_truetype.h:762](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L762) · [stb_truetype.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L762)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_ScaleForPixelHeight](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L762)


<a id="method-capi_424663d9156b1df2"></a>
## `stbtt_ScaleForPixelWidth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_stbtt_fontinfo` | Описание шрифта TrueType/OpenType для доступа к глифам и метрикам. † |
| `pixels` | `float` | Запрошенная ширина шрифта в пикселях. † |

**Тип результата LMX:** `float`.

```c
STBTT_DEF float stbtt_ScaleForPixelWidth ( const stbtt_fontinfo * info , float pixels )
```

вычисляет коэффициент масштабирования для создания шрифта, высота "height" которого равна 'pixels'. Высота измеряется как расстояние от самого высокого верха до самого нижнего спускового устройства; другими словами, это эквивалентно вызову stbtt_GetFontVMetrics и вычислению: масштаб = пикселей / (подъем - спуск), поэтому, если вы предпочитаете измерять высоту только по подъему, используйте аналогичный расчет.

**Нативный результат:** `float`.

**Форма вызова [`stbtt_ScaleForPixelWidth`](../text.lm2#L1894):**

```lm2
text\font\stb\stbtt_ScaleForPixelWidth(input_info input_pixels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_truetype.h:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2773)

Источник: [stb_truetype.h:763](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L763) · [stb_truetype.h:770](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L770) · [stb_truetype.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L770)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_ScaleForPixelWidth](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L770)


<a id="method-capi_cb83e165e06122e7"></a>
## `stbvox_get_bounds`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |
| `bounds` | `float_array_2_by_3_parameter` | Массив результата для ограничивающего параллелепипеда воксельной сетки. † |

**Тип результата LMX:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_get_bounds ( stbvox_mesh_maker * mm , float bounds [ 2 ] [ 3 ] )
```

Устанавливает глобальные координаты для этого фрагмента, например, (0,0,0) относительные координаты будут в (x,y,z) в глобальных координатах.

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_get_bounds`](../image.lm2#L79252):**

```lm2
image\stb\stbvox_get_bounds(input_mm input_bounds)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_voxel_render.h:3619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3619)

Источник: [stb_voxel_render.h:481](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L481) · [stb_voxel_render.h:484](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L484) · [stb_voxel_render.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L484)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_c23a3aa620f90f15"></a>
## `stbvox_get_buffer_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |

**Тип результата LMX:** `STBVXDEC_int`.

```c
STBVXDEC int stbvox_get_buffer_count ( stbvox_mesh_maker * mm )
```

Вызовите это, чтобы установить buffer, в который stbvox будет записывать созданную им сетку. Он может строить более одной сетки параллельно (отличается parameter 'mesh'), и каждая сетка может состоять из более чем одного buffer (отличается parameter 'slot').

Несколько сеток находятся под вашим контролем; используйте входную переменную 'selector', чтобы выбрать, в какую сетку будут записываться vertex каждого вокселя.
Например, вы можете использовать это для создания отдельных сеток для непрозрачных и прозрачных данных.

Вы можете узнать количество слотов, позвонив по номеру stbvox_get_buffer_count, как описано ниже. Значение buffer для каждого слота зависит от STBVOX_CONFIG_MODE.

В режиме 0 и режиме 20 имеется только один слот. Данные сетки для этого слота представляют собой два чередующихся атрибута vertex: attr_vertex, один 32-bit uint, и attr_face, одиночный 32-bit uint.

В режиме 1 и режиме 21 имеется два слота. Первый buffer должен быть в четыре раза больше второго buffer. Первый buffer содержит один атрибут vertex: 'attr_vertex', один 32-bit uint.
Второй buffer содержит данные buffer texture (array битовых единиц 32), доступ к которым будет осуществляться через сэмплер, идентифицируемый STBVOX_UNIFORM_face_data.

**Нативный результат:** `STBVXDEC int`.

**Форма вызова [`stbvox_get_buffer_count`](../image.lm2#L79683):**

```lm2
image\stb\stbvox_get_buffer_count(input_mm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_voxel_render.h:3532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3532)

Источник: [stb_voxel_render.h:364](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L364) · [stb_voxel_render.h:388](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L388)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_cad5b81aac518059"></a>
## `stbvox_get_buffer_size_per_quad`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |
| `slot` | `int` | Слот буфера вершин выбранной сетки. † |

**Тип результата LMX:** `STBVXDEC_int`.

```c
STBVXDEC int stbvox_get_buffer_size_per_quad ( stbvox_mesh_maker * mm , int slot )
```

Возвращает количество buffer, необходимых для каждой сетки, как описано выше.

**Нативный результат:** `STBVXDEC int`.

**Форма вызова [`stbvox_get_buffer_size_per_quad`](../image.lm2#L79310):**

```lm2
image\stb\stbvox_get_buffer_size_per_quad(input_mm input_slot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_voxel_render.h:3538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3538)

Источник: [stb_voxel_render.h:389](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L389) · [stb_voxel_render.h:391](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L391) · [stb_voxel_render.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L391)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_9323da8a4d91dc5f"></a>
## `stbvox_get_fragment_shader`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@STBVXDEC_char`.

```c
STBVXDEC char * stbvox_get_fragment_shader ( void )
```

Возвращает вершинный shader (в настоящее время только для GLSL).

**Нативный результат:** `STBVXDEC char *`.

**Форма вызова [`stbvox_get_fragment_shader`](../image.lm2#L79495):**

```lm2
image\stb\stbvox_get_fragment_shader()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [stb_voxel_render.h:1976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-1976)

Источник: [stb_voxel_render.h:517](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L517) · [stb_voxel_render.h:519](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L519)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_6e1739c7604a1c10"></a>
## `stbvox_get_fragment_shader_alpha_only`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@STBVXDEC_char`.

```c
STBVXDEC char * stbvox_get_fragment_shader_alpha_only ( void )
```

Возвращает фрагментный shader (в настоящее время только для GLSL). Вы можете переопределить расчеты освещения и запотевания, добавив данные в конец этих расчетов; дополнительную информацию см. в документации #define.

**Нативный результат:** `STBVXDEC char *`.

**Форма вызова [`stbvox_get_fragment_shader_alpha_only`](../image.lm2#L79502):**

```lm2
image\stb\stbvox_get_fragment_shader_alpha_only()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [stb_voxel_render.h:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-1981)

Источник: [stb_voxel_render.h:520](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L520) · [stb_voxel_render.h:525](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L525)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_47a5add2bf4f4318"></a>
## `stbvox_get_input_description`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |

**Тип результата LMX:** `@STBVXDEC_stbvox_input_description`.

```c
STBVXDEC stbvox_input_description * stbvox_get_input_description ( stbvox_mesh_maker * mm )
```

Выбирает, в какую сетку будет выводить сетка (см. предыдущую function), если на входе не указан селектор для каждого воксела. (Сомневаюсь, что это полезно, но на всякий случай это здесь.)

**Нативный результат:** `STBVXDEC stbvox_input_description *`.

**Форма вызова [`stbvox_get_input_description`](../image.lm2#L79721):**

```lm2
image\stb\stbvox_get_input_description(input_mm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_voxel_render.h:3577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3577)

Источник: [stb_voxel_render.h:398](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L398) · [stb_voxel_render.h:402](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L402)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_894c56fd76f583d9"></a>
## `stbvox_get_quad_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |
| `mesh` | `int` | Индекс, выбирающий одну из создаваемых воксельных сеток. † |

**Тип результата LMX:** `STBVXDEC_int`.

```c
STBVXDEC int stbvox_get_quad_count ( stbvox_mesh_maker * mm , int mesh )
```

Вызовите эту function, чтобы создать данные сетки для текущего настроенного набора входных данных. Это добавляется к текущему настроенному output buffer сетки. В случае успеха возвращает 1. Если в buffer недостаточно места, он выводит столько, сколько может, и возвращает 0; вам необходимо переключить output buffer (либо вызвав stbvox_set_buffer для установки новых buffer, либо скопировав данные и вызвав stbvox_reset_buffers), а затем снова вызвать эту function, не меняя никаких входных parameter.

Обратите внимание, что эта function добавляет; вы можете вызывать его несколько раз, чтобы построить единую сетку. Например, Caveview использует фрагменты размером 32x32x255, но строит для него сетку, обрабатывая 32x32x16 за раз (это быстрее, поскольку повторно использует одни и те же input buffer 34x34x18 вместо input buffer 34x34x257).

Как только вы закончите создание сетки в заданном buffer, рассмотрите следующие function:

**Нативный результат:** `STBVXDEC int`.

**Форма вызова [`stbvox_get_quad_count`](../image.lm2#L79284):**

```lm2
image\stb\stbvox_get_quad_count(input_mm input_mesh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_voxel_render.h:3572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3572)

Источник: [stb_voxel_render.h:447](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L447) · [stb_voxel_render.h:464](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L464) · [stb_voxel_render.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L464)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_33173954bd4faaad"></a>
## `stbvox_get_transform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |
| `transform` | `float_array_3_by_3_parameter` | Матрица результата с преобразованием координат воксельной сетки. † |

**Тип результата LMX:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_get_transform ( stbvox_mesh_maker * mm , float transform [ 3 ] [ 3 ] )
```

Возвращает границы сетки в глобальных координатах. Используйте это, например. усеченная пирамида, отбраковывающая сетку. @BUG: здесь просто используются значения из stbvox_set_input_range(), поэтому, если вы строите путем добавления нескольких значений, это будет неправильно, и вам нужно установить stbvox_set_input_range() в полный размер. Однако когда-нибудь это переключится на отслеживание фактических границ *меша*.

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_get_transform`](../image.lm2#L79268):**

```lm2
image\stb\stbvox_get_transform(input_mm input_transform)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_voxel_render.h:3599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3599)

Источник: [stb_voxel_render.h:485](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L485) · [stb_voxel_render.h:492](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L492) · [stb_voxel_render.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L492)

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

**Форма вызова [`stbvox_get_uniform_info`](../image.lm2#L79402):**

```lm2
image\stb\stbvox_get_uniform_info(input_info input_uniform)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_voxel_render.h:2007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-2007)

Источник: [stb_voxel_render.h:532](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L532) · [stb_voxel_render.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L532)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_f74867018c1588ee"></a>
## `stbvox_get_vertex_shader`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@STBVXDEC_char`.

```c
STBVXDEC char * stbvox_get_vertex_shader ( void )
```

Вызовите эту function, если вы закончили работу с текущим output buffer, но хотите использовать его повторно (например, вы закончили добавление с помощью stbvox_make_mesh и скопировали данные в графический API, поэтому можете повторно использовать buffer).

///////////////////////////////////////////////////////////////////////////

RENDERING

**Нативный результат:** `STBVXDEC char *`.

**Форма вызова [`stbvox_get_vertex_shader`](../image.lm2#L79509):**

```lm2
image\stb\stbvox_get_vertex_shader()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [stb_voxel_render.h:1971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-1971)

Источник: [stb_voxel_render.h:506](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L506) · [stb_voxel_render.h:516](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L516)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_96928e739589ca31"></a>
## `stbvox_init_mesh_maker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |

**Тип результата LMX:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_init_mesh_maker ( stbvox_mesh_maker * mm )
```

///////////////////////////////////////////////////////////////////////////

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

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_init_mesh_maker`](../image.lm2#L79701):**

```lm2
image\stb\stbvox_init_mesh_maker(input_mm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_voxel_render.h:3523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3523)

Источник: [stb_voxel_render.h:247](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L247) · [stb_voxel_render.h:358](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L358)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_48c07bffc0480c33"></a>
## `stbvox_make_mesh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |

**Тип результата LMX:** `STBVXDEC_int`.

```c
STBVXDEC int stbvox_make_mesh ( stbvox_mesh_maker * mm )
```

Это устанавливает диапазон значений в 3D-array для вокселей, которые преобразует генератор сетки. Нижние значения являются включенными, более высокие значения являются исключительными, поэтому (0,0,0) to (16,16,16)  генерирует данные сетки, связанные с вокселами, до (15,15,15) , но не выше.

Генерация сетки создает грани на границе между открытым пространством и твердым пространством, но связывает их с твердым пространством, поэтому, если (15,0,0)
 открыт и (16,0,0)  сплошной), то сетка будет содержать границу между ними, если x0 <= 16 и x1 > 16.

Обратите внимание, что генератор сетки будет обращаться к элементам array 1 за пределами ограничений, установленных в этих parameter. Например, если вы установите ограничения (0,0,0) and (16,16,16), ), то генератор будет получать доступ ко всем вокселам между (-1,-1,-1)  и (16,16,16), ), включая (16,16,16).
. Возможно, вам придется выполнить pointer arithmetic, чтобы это заработало.

Например, Caveview обрабатывает фрагменты сетки размером 32x32x16, но делает это с использованием input buffer размером 34x34x18.

Нижние пределы: x0 >= 0, y0 >= 0 и z0 >= 0.

Верхние пределы зависят от режима, но все текущие method ограничены x1 < 127, y1 < 127, z1 < 255. Обратите внимание, что это не степени двойки; если вы хотите использовать фрагменты степени двойки (чтобы эффективно решать, в какой фрагмент попадает координата), вы ограничены максимум x1=64, y1=64, z1=128. Для классических миров в стиле Minecraft с ограниченной вертикальной протяженностью я рекомендую использовать один фрагмент на всю высоту, который ограничивает высоту блоками 255 (на один меньше, чем в Minecraft), и фрагментировать карту только по X и Y.

**Нативный результат:** `STBVXDEC int`.

**Форма вызова [`stbvox_make_mesh`](../image.lm2#L79691):**

```lm2
image\stb\stbvox_make_mesh(input_mm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_voxel_render.h:3492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3492)

Источник: [stb_voxel_render.h:416](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L416) · [stb_voxel_render.h:446](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L446)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_352cb68408eab05c"></a>
## `stbvox_reset_buffers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |

**Тип результата LMX:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_reset_buffers ( stbvox_mesh_maker * mm )
```

Возвращает данные 'transform' для форм shader. Ваша задача — установить это значение в shader перед рисованием сетки. Это единственная униформа, которую необходимо менять для каждой сетки. Обратите внимание, что это не матрица 3x3, а скорее масштаб для декодирования чисел с фиксированной запятой как чисел с плавающей запятой, преобразования относительно глобального пространства и специального перевода для генерации координат texture, который позволяет избежать проблем с точностью с плавающей запятой. @ TODO: в настоящее время мы добавляем глобальный перевод к vertex, а не умножаем на вид модели, но это означает, что если местоположение камеры и vertex находятся далеко от начала координат, мы теряем точность. Чтобы избежать этого, необходимо создать специальное представление модели с вычетом перевода (или его части).

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_reset_buffers`](../image.lm2#L79710):**

```lm2
image\stb\stbvox_reset_buffers(input_mm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_voxel_render.h:3543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3543)

Источник: [stb_voxel_render.h:493](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L493) · [stb_voxel_render.h:505](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L505)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_1ff5891f545ded51"></a>
## `stbvox_set_buffer`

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

Вызовите эту function, чтобы инициализировать контекстную structure создателя сетки, используемую для построения сеток. У вас должен быть один context для каждого thread, создающего сетки.

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_set_buffer`](../image.lm2#L79390):**

```lm2
image\stb\stbvox_set_buffer(input_mm input_mesh input_slot input_buffer input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_voxel_render.h:3552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3552)

Источник: [stb_voxel_render.h:359](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L359) · [stb_voxel_render.h:363](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L363) · [stb_voxel_render.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L363)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_e807f3f0c7e7629b"></a>
## `stbvox_set_default_mesh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Контекст построения сетки поверхности вокселей. † |
| `mesh` | `int` | Индекс, выбирающий одну из создаваемых воксельных сеток. † |

**Тип результата LMX:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_set_default_mesh ( stbvox_mesh_maker * mm , int mesh )
```

Возвращает, какая часть заданного buffer будет использована для каждого квадрата. Это позволяет вам выбирать правильные относительные размеры для каждого buffer, хотя значения фиксированы в зависимости от конфигурации, выбранной вами во время компиляции, а подробности описаны в stbvox_set_buffer.

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_set_default_mesh`](../image.lm2#L79298):**

```lm2
image\stb\stbvox_set_default_mesh(input_mm input_mesh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_voxel_render.h:3567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3567)

Источник: [stb_voxel_render.h:392](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L392) · [stb_voxel_render.h:397](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L397) · [stb_voxel_render.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L397)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_8bb6498540afc200"></a>
## `stbvox_set_input_range`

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

Это устанавливает stride между последовательными элементами 3D-array в stbvox_input_description. Значения Z всегда сохраняются последовательно. (Предпочтительная система координат для stbvox — X вправо, Y вперед, Z вверх.)

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_set_input_range`](../image.lm2#L79370):**

```lm2
image\stb\stbvox_set_input_range(input_mm input_x0 input_y0 input_z0 input_x1 input_y1 input_z1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_voxel_render.h:3582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3582)

Источник: [stb_voxel_render.h:411](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L411) · [stb_voxel_render.h:415](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L415) · [stb_voxel_render.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L415)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_5f1ff31e3abe52cd"></a>
## `stbvox_set_input_stride`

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

Этот вызов function возвращает pointer на часть stbvox_input_description stbvox_mesh_maker (которую в противном случае следует рассматривать как непрозрачную). Вы обнуляете эту structure, затем заполняете соответствующие pointer на данные, описывающие ваш воксельный object/мир.

Дополнительную документацию смотрите в описании stbvox_input_description ниже.

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_set_input_stride`](../image.lm2#L79327):**

```lm2
image\stb\stbvox_set_input_stride(input_mm input_x_stride_in_elements input_y_stride_in_elements)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_voxel_render.h:3636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3636)

Источник: [stb_voxel_render.h:403](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L403) · [stb_voxel_render.h:410](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L410) · [stb_voxel_render.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L410)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)


<a id="method-capi_7a680001d3816fa5"></a>
## `stbvox_set_mesh_coordinates`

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

Возвращает количество квадратов в сетке, сгенерированной в данный момент, в мм. Это сумма всех последовательных запусков stbvox_make_mesh, добавляющихся в один и тот же buffer. 'mesh' различает несколько пользовательских сеток, доступных через 'selector' или stbvox_set_default_mesh.

Обычно вы используете эту function, когда закончили построение сетки и хотите записать, как ее рисовать.

Обратите внимание, что index buffer нет; данные, хранящиеся в buffer, должны отображаться в виде четырехугольников (например, с помощью GL_QUAD); Если ваш API не поддерживает четырехугольники, вы можете создать один index buffer, достаточно большой, чтобы отрисовать самый большой vertex buffer, и повторно использовать его для каждого рендеринга.
(Обратите внимание, что если вы используете битовые index 32, вы будете использовать 24 byte пропускной способности на квадрат, что больше, чем byte 20 для данных сетки vertex/граней.)

**Нативный результат:** `STBVXDEC void`.

**Форма вызова [`stbvox_set_mesh_coordinates`](../image.lm2#L79346):**

```lm2
image\stb\stbvox_set_mesh_coordinates(input_mm input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_voxel_render.h:3629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3629)

Источник: [stb_voxel_render.h:465](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L465) · [stb_voxel_render.h:480](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L480) · [stb_voxel_render.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L480)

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

**Форма вызова [`strkey`](../image.lm2#L77329):**

```lm2
image\stb\strkey(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [stb_ds.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1672)

Источник: [stb_ds.h:1672](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L1672) · [stb_ds.h:1672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L1672)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)
