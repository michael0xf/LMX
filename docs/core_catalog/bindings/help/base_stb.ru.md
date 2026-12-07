# base:stb — справка по методам

Закреплённая версия исходников: `snapshot 6b5799bae8a1`. Лицензия: MIT или передача в общественное достояние; оба варианта сохранены.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_9ffe55bb7492a493"></a>
## `hexwave_change`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hex` | `HexWave *` | Параметр исходного C-объявления. |
| `reflect` | `int` | Параметр исходного C-объявления. |
| `peak_time` | `float` | Параметр исходного C-объявления. |
| `half_height` | `float` | Параметр исходного C-объявления. |
| `zero_wait` | `float` | Параметр исходного C-объявления. |

```c
STB_HEXWAVE_DEF void hexwave_change ( HexWave * hex , int reflect , float peak_time , float half_height , float zero_wait )
```

описание см. в документации выше

Reflection тестируется как 0 или ненулевой peak_time привязан к 0..1
half_height  не закреплен zero_wait зафиксирован к 0..1

**Native result:** `STB_HEXWAVE_DEF void`.

**Форма вызова:**

```lm2
image\stb\hexwave_change(hex := input_hex; reflect := input_reflect; peak_time := input_peak_time; half_height := input_half_height; zero_wait := input_zero_wait)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_hexwave.h:242](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L242) · [stb_hexwave.h:249](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L249)


<a id="method-capi_612c5e95808b5b36"></a>
## `hexwave_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hex` | `HexWave *` | Параметр исходного C-объявления. |
| `reflect` | `int` | Параметр исходного C-объявления. |
| `peak_time` | `float` | Параметр исходного C-объявления. |
| `half_height` | `float` | Параметр исходного C-объявления. |
| `zero_wait` | `float` | Параметр исходного C-объявления. |

```c
STB_HEXWAVE_DEF void hexwave_create ( HexWave * hex , int reflect , float peak_time , float half_height , float zero_wait )
```

user_buffer: передать тот же parameter, что и в hexwave_init.

**Native result:** `STB_HEXWAVE_DEF void`.

**Форма вызова:**

```lm2
image\stb\hexwave_create(hex := input_hex; reflect := input_reflect; peak_time := input_peak_time; half_height := input_half_height; zero_wait := input_zero_wait)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_hexwave.h:239](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L239) · [stb_hexwave.h:241](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L241)


<a id="method-capi_16f4cf6b52e69e2f"></a>
## `hexwave_generate_samples`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `output` | `float *` | Параметр исходного C-объявления. |
| `num_samples` | `int` | Параметр исходного C-объявления. |
| `hex` | `HexWave *` | Параметр исходного C-объявления. |
| `freq` | `float` | Параметр исходного C-объявления. |

```c
STB_HEXWAVE_DEF void hexwave_generate_samples ( float * output , int num_samples , HexWave * hex , float freq )
```

см. документы

**Native result:** `STB_HEXWAVE_DEF void`.

**Форма вызова:**

```lm2
image\stb\hexwave_generate_samples(output := input_output; num_samples := input_num_samples; hex := input_hex; freq := input_freq)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_hexwave.h:250](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L250) · [stb_hexwave.h:252](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L252)


<a id="method-capi_bb1dbabe2b2e2978"></a>
## `hexwave_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `width` | `int` | Параметр исходного C-объявления. |
| `oversample` | `int` | Параметр исходного C-объявления. |
| `user_buffer` | `float *` | Параметр исходного C-объявления. |

```c
STB_HEXWAVE_DEF void hexwave_init ( int width , int oversample , float * user_buffer )
```

buffer должен быть NULL или 4*(ширина*(oversample+1)*2 +

**Native result:** `STB_HEXWAVE_DEF void`.

**Форма вызова:**

```lm2
image\stb\hexwave_init(width := input_width; oversample := input_oversample; user_buffer := input_user_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_hexwave.h:556](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L556) · [stb_hexwave.h:228](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L228)


<a id="method-capi_91d4e43789850ccd"></a>
## `hexwave_shutdown`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `user_buffer` | `float *` | необязательно, если это предусмотрено, библиотека не будет выполнять выделение. |

```c
STB_HEXWAVE_DEF void hexwave_shutdown ( float * user_buffer )
```

ширина: размер BLEP, из 4..64, больше работает медленнее и больше memory, но меньше псевдонимов. Передискретизация: 2+, количество позиций подвыборки, больший размер использует больше memory, но меньше шума 16*width*(oversample+1) byte, должен оставаться выделенным, пока библиотека технически, для этого требуется только: 8*( ширина * (передискретизация + 1)) + 8*((ширина * передискретизация) + 1) byte

ширина может быть больше, чем 64, если вы зададите для STB_HEXWAVE_MAX_BLEP_LENGTH большее значение.

**Native result:** `STB_HEXWAVE_DEF void`.

**Форма вызова:**

```lm2
image\stb\hexwave_shutdown(user_buffer := input_user_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_hexwave.h:229](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L229) · [stb_hexwave.h:238](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L238)


<a id="method-capi_4b76c15cc15e2fe9"></a>
## `stb_c_lexer_get_location`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lexer` | `const stb_lexer *` | Параметр исходного C-объявления. |
| `where` | `const char *` | Параметр исходного C-объявления. |
| `loc` | `stb_lex_location *` | Параметр исходного C-объявления. |

```c
extern void stb_c_lexer_get_location ( const stb_lexer * lexer , const char * where , stb_lex_location * loc )
```

эта function возвращает ненулевое значение, если token анализируется, или 0, если он находится в EOF. Вывод: - lexer->token - это token ID, который является code point Unicode для одного token char, < 0 для многосимвольного или eof или ошибки - lexer->real_number — это константа double для CLEX_floatlit или CLEX_intlit, если STB_C_LEX_INTEGERS_AS_DOUBLES — lexer->int_number — integer константа для CLEX_intlit, если !STB_C_LEX_INTEGERS_AS_DOUBLES, или символ для CLEX_charlit - lexer->string — это string, завершающаяся 0, для CLEX_dqstring или CLEX_sqstring или CLEX_id — lexer->string_len — длина lexer->string в byte

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stb_c_lexer_get_location(lexer := input_lexer; where := input_where; loc := input_loc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_c_lexer.h:164](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L164) · [stb_c_lexer.h:172](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L172)


<a id="method-capi_1afa0594bb19df85"></a>
## `stb_c_lexer_get_token`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lexer` | `stb_lexer *` | Параметр исходного C-объявления. |

```c
extern int stb_c_lexer_get_token ( stb_lexer * lexer )
```

эта function инициализирует structure 'lexer'. Входные данные: - input_stream указывает на файл для анализа, загруженный в memory - input_stream_end указывает на конец файла или NULL, если вы используете 0-for-EOF - string_store  - storage, которое лексер может использовать для хранения проанализированных string. и идентификаторы — store_length — длина этого storage

Обратите внимание: если input_stream_end — это NULL, то входная string должна заканчиваться NUL, и разрешено использовать STB_C_LEX_USE_STDLIB для анализа чисел. Если вы хотите использовать не-NULL input_stream_end, STB_C_LEX_USE_STDLIB , необходимо установить значение N, иначе библиотека просто вернет ошибки синтаксического анализа.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stb_c_lexer_get_token(lexer := input_lexer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_c_lexer.h:151](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L151) · [stb_c_lexer.h:163](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L163)


<a id="method-capi_66dcdec71640afa6"></a>
## `stb_c_lexer_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lexer` | `stb_lexer *` | Параметр исходного C-объявления. |
| `input_stream` | `const char *` | Параметр исходного C-объявления. |
| `input_stream_end` | `const char *` | Параметр исходного C-объявления. |
| `string_store` | `char *` | Параметр исходного C-объявления. |
| `store_length` | `int` | Параметр исходного C-объявления. |

```c
extern void stb_c_lexer_init ( stb_lexer * lexer , const char * input_stream , const char * input_stream_end , char * string_store , int store_length )
```

function API

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stb_c_lexer_init(lexer := input_lexer; input_stream := input_input_stream; input_stream_end := input_input_stream_end; string_store := input_string_store; store_length := input_store_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_c_lexer.h:297](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L297) · [stb_c_lexer.h:150](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L150)


<a id="method-capi_53676c15ead4d085"></a>
## `stb_compress_bc4_block`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `unsigned char *` | Параметр исходного C-объявления. |
| `src_r_one_byte_per_pixel` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
STBDDEF void stb_compress_bc4_block ( unsigned char * dest , const unsigned char * src_r_one_byte_per_pixel )
```

**Native result:** `STBDDEF void`.

**Форма вызова:**

```lm2
image\stb\stb_compress_bc4_block(dest := input_dest; src_r_one_byte_per_pixel := input_src_r_one_byte_per_pixel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_dxt.h:60](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_dxt.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e54211c2571b933"></a>
## `stb_compress_bc5_block`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `unsigned char *` | Параметр исходного C-объявления. |
| `src_rg_two_byte_per_pixel` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
STBDDEF void stb_compress_bc5_block ( unsigned char * dest , const unsigned char * src_rg_two_byte_per_pixel )
```

**Native result:** `STBDDEF void`.

**Форма вызова:**

```lm2
image\stb\stb_compress_bc5_block(dest := input_dest; src_rg_two_byte_per_pixel := input_src_rg_two_byte_per_pixel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_dxt.h:61](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_dxt.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a195492b4a42878c"></a>
## `stb_compress_dxt_block`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `unsigned char *` | Параметр исходного C-объявления. |
| `src_rgba_four_bytes_per_pixel` | `const unsigned char *` | Параметр исходного C-объявления. |
| `alpha` | `int` | Параметр исходного C-объявления. |
| `mode` | `int` | Параметр исходного C-объявления. |

```c
STBDDEF void stb_compress_dxt_block ( unsigned char * dest , const unsigned char * src_rgba_four_bytes_per_pixel , int alpha , int mode )
```

**Native result:** `STBDDEF void`.

**Форма вызова:**

```lm2
image\stb\stb_compress_dxt_block(dest := input_dest; src_rgba_four_bytes_per_pixel := input_src_rgba_four_bytes_per_pixel; alpha := input_alpha; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_dxt.h:59](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_dxt.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6da1feb467611d74"></a>
## `stb_div_eucl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value_to_be_divided` | `int` | Параметр исходного C-объявления. |
| `value_to_divide_by` | `int` | Параметр исходного C-объявления. |

```c
extern int stb_div_eucl ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stb_div_eucl(value_to_be_divided := input_value_to_be_divided; value_to_divide_by := input_value_to_divide_by)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_divide.h:83](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39ab95dbb7d5c659"></a>
## `stb_div_floor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value_to_be_divided` | `int` | Параметр исходного C-объявления. |
| `value_to_divide_by` | `int` | Параметр исходного C-объявления. |

```c
extern int stb_div_floor ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stb_div_floor(value_to_be_divided := input_value_to_be_divided; value_to_divide_by := input_value_to_divide_by)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_divide.h:82](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39e65f8f6d8fb969"></a>
## `stb_div_trunc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value_to_be_divided` | `int` | Параметр исходного C-объявления. |
| `value_to_divide_by` | `int` | Параметр исходного C-объявления. |

```c
extern int stb_div_trunc ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stb_div_trunc(value_to_be_divided := input_value_to_be_divided; value_to_divide_by := input_value_to_divide_by)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_divide.h:81](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L81)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_10bb9e9335d8c255"></a>
## `stb_include_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `inject` | `const char *` | Параметр исходного C-объявления. |
| `path_to_includes` | `const char *` | Параметр исходного C-объявления. |
| `error` | `char [ 256 ]` | Параметр исходного C-объявления. |

```c
char * stb_include_file ( const char * filename , const char * inject , const char * path_to_includes , char error [ 256 ] )
```

Загрузите файл 'filename' и выполните обработку включения string в нем. обратите внимание, что 'filename' открывается напрямую; 'path_to_includes' не используется. Чтобы освободить return value, передайте его в stb_include_free().

**Native result:** `char *`.

**Форма вызова:**

```lm2
image\stb\stb_include_file(filename := input_filename; inject := input_inject; path_to_includes := input_path_to_includes; error := input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_include.h:76](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L76) · [stb_include.h:78](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L78)


<a id="method-capi_2fc037672ca2e91b"></a>
## `stb_include_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `char *` | Параметр исходного C-объявления. |

```c
void stb_include_free ( char * p )
```

Бесплатные возвратные значения stb_include_xxx

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stb_include_free(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_include.h:80](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L80) · [stb_include.h:81](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L81)


<a id="method-capi_c5643ba4d958ca38"></a>
## `stb_include_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `inject` | `const char *` | Параметр исходного C-объявления. |
| `path_to_includes` | `const char *` | Параметр исходного C-объявления. |
| `filename_for_line_directive` | `const char *` | Параметр исходного C-объявления. |
| `error` | `char [ 256 ]` | Параметр исходного C-объявления. |

```c
char * stb_include_string ( const char * str , const char * inject , const char * path_to_includes , const char * filename_for_line_directive , char error [ 256 ] )
```

Выполните обработку включения string 'str'. Чтобы освободить return value, передайте его в stb_include_free().

**Native result:** `char *`.

**Форма вызова:**

```lm2
image\stb\stb_include_string(str := input_str; inject := input_inject; path_to_includes := input_path_to_includes; filename_for_line_directive := input_filename_for_line_directive; error := input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_include.h:70](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L70) · [stb_include.h:71](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L71)


<a id="method-capi_8d28245e2bee953e"></a>
## `stb_include_strings`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `strs` | `const char * *` | Параметр исходного C-объявления. |
| `count` | `int` | Параметр исходного C-объявления. |
| `inject` | `const char *` | Параметр исходного C-объявления. |
| `path_to_includes` | `const char *` | Параметр исходного C-объявления. |
| `filename_for_line_directive` | `const char *` | Параметр исходного C-объявления. |
| `error` | `char [ 256 ]` | Параметр исходного C-объявления. |

```c
char * stb_include_strings ( const char * * strs , int count , const char * inject , const char * path_to_includes , const char * filename_for_line_directive , char error [ 256 ] )
```

Объедините string 'strs' и выполните обработку включения результата. Чтобы освободить return value, передайте его в stb_include_free().

**Native result:** `char *`.

**Форма вызова:**

```lm2
image\stb\stb_include_strings(strs := input_strs; count := input_count; inject := input_inject; path_to_includes := input_path_to_includes; filename_for_line_directive := input_filename_for_line_directive; error := input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_include.h:73](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L73) · [stb_include.h:74](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L74)


<a id="method-capi_a84a54298b712ddd"></a>
## `stb_leakcheck_calloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nelem` | `size_t` | Параметр исходного C-объявления. |
| `sz` | `size_t` | Параметр исходного C-объявления. |
| `file` | `const char *` | Параметр исходного C-объявления. |
| `line` | `int` | Параметр исходного C-объявления. |

```c
extern void * stb_leakcheck_calloc ( size_t nelem , size_t sz , const char * file , int line )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
image\stb\stb_leakcheck_calloc(nelem := input_nelem; sz := input_sz; file := input_file; line := input_line)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_leakcheck.h:158](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L158)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3cbc31fd45903c4e"></a>
## `stb_leakcheck_dumpmem`

### Аргументы

Без аргументов.

```c
extern void stb_leakcheck_dumpmem ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stb_leakcheck_dumpmem()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [stb_leakcheck.h:161](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L161)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c2ebc08b984b8042"></a>
## `stb_leakcheck_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |

```c
extern void stb_leakcheck_free ( void * ptr )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stb_leakcheck_free(ptr := input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_leakcheck.h:160](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L160)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07a8956af23d230e"></a>
## `stb_leakcheck_malloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sz` | `size_t` | Параметр исходного C-объявления. |
| `file` | `const char *` | Параметр исходного C-объявления. |
| `line` | `int` | Параметр исходного C-объявления. |

```c
extern void * stb_leakcheck_malloc ( size_t sz , const char * file , int line )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
image\stb\stb_leakcheck_malloc(sz := input_sz; file := input_file; line := input_line)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_leakcheck.h:157](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L157)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe7effb7d0d8e951"></a>
## `stb_leakcheck_realloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |
| `sz` | `size_t` | Параметр исходного C-объявления. |
| `file` | `const char *` | Параметр исходного C-объявления. |
| `line` | `int` | Параметр исходного C-объявления. |

```c
extern void * stb_leakcheck_realloc ( void * ptr , size_t sz , const char * file , int line )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
image\stb\stb_leakcheck_realloc(ptr := input_ptr; sz := input_sz; file := input_file; line := input_line)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_leakcheck.h:159](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L159)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb06337e95c622d7"></a>
## `stb_mod_eucl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value_to_be_divided` | `int` | Параметр исходного C-объявления. |
| `value_to_divide_by` | `int` | Параметр исходного C-объявления. |

```c
extern int stb_mod_eucl ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stb_mod_eucl(value_to_be_divided := input_value_to_be_divided; value_to_divide_by := input_value_to_divide_by)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_divide.h:86](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf6cf2931639ebc3"></a>
## `stb_mod_floor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value_to_be_divided` | `int` | Параметр исходного C-объявления. |
| `value_to_divide_by` | `int` | Параметр исходного C-объявления. |

```c
extern int stb_mod_floor ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stb_mod_floor(value_to_be_divided := input_value_to_be_divided; value_to_divide_by := input_value_to_divide_by)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_divide.h:85](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5b1fcd9f44886e77"></a>
## `stb_mod_trunc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value_to_be_divided` | `int` | Параметр исходного C-объявления. |
| `value_to_divide_by` | `int` | Параметр исходного C-объявления. |

```c
extern int stb_mod_trunc ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stb_mod_trunc(value_to_be_divided := input_value_to_be_divided; value_to_divide_by := input_value_to_divide_by)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_divide.h:84](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f1c35c9c4e3f33b4"></a>
## `stb_perlin_fbm_noise3`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `lacunarity` | `float` | Параметр исходного C-объявления. |
| `gain` | `float` | Параметр исходного C-объявления. |
| `octaves` | `int` | Параметр исходного C-объявления. |

```c
extern float stb_perlin_fbm_noise3 ( float x , float y , float z , float lacunarity , float gain , int octaves )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
math\stb\stb_perlin_fbm_noise3(x := input_x; y := input_y; z := input_z; lacunarity := input_lacunarity; gain := input_gain; octaves := input_octaves)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_perlin.h:121](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_43db81fc6c524cbf"></a>
## `stb_perlin_noise3`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `x_wrap` | `int` | Параметр исходного C-объявления. |
| `y_wrap` | `int` | Параметр исходного C-объявления. |
| `z_wrap` | `int` | Параметр исходного C-объявления. |

```c
extern float stb_perlin_noise3 ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
math\stb\stb_perlin_noise3(x := input_x; y := input_y; z := input_z; x_wrap := input_x_wrap; y_wrap := input_y_wrap; z_wrap := input_z_wrap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_perlin.h:111](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31e77bc04acc5963"></a>
## `stb_perlin_noise3_derivatives`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `x_wrap` | `int` | Параметр исходного C-объявления. |
| `y_wrap` | `int` | Параметр исходного C-объявления. |
| `z_wrap` | `int` | Параметр исходного C-объявления. |
| `seed` | `int` | Параметр исходного C-объявления. |
| `dx` | `float *` | Параметр исходного C-объявления. |
| `dy` | `float *` | Параметр исходного C-объявления. |
| `dz` | `float *` | Параметр исходного C-объявления. |

```c
extern float stb_perlin_noise3_derivatives ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap , int seed , float * dx , float * dy , float * dz )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
math\stb\stb_perlin_noise3_derivatives(x := input_x; y := input_y; z := input_z; x_wrap := input_x_wrap; y_wrap := input_y_wrap; z_wrap := input_z_wrap; seed := input_seed; dx := input_dx; dy := input_dy; dz := input_dz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_perlin.h:119](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ce1760ce1111811"></a>
## `stb_perlin_noise3_seed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `x_wrap` | `int` | Параметр исходного C-объявления. |
| `y_wrap` | `int` | Параметр исходного C-объявления. |
| `z_wrap` | `int` | Параметр исходного C-объявления. |
| `seed` | `int` | Параметр исходного C-объявления. |

```c
extern float stb_perlin_noise3_seed ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap , int seed )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
math\stb\stb_perlin_noise3_seed(x := input_x; y := input_y; z := input_z; x_wrap := input_x_wrap; y_wrap := input_y_wrap; z_wrap := input_z_wrap; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_perlin.h:117](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_83d6ee6775c718ed"></a>
## `stb_perlin_noise3_wrap_nonpow2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `x_wrap` | `int` | Параметр исходного C-объявления. |
| `y_wrap` | `int` | Параметр исходного C-объявления. |
| `z_wrap` | `int` | Параметр исходного C-объявления. |
| `seed` | `unsigned char` | Параметр исходного C-объявления. |

```c
extern float stb_perlin_noise3_wrap_nonpow2 ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap , unsigned char seed )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
math\stb\stb_perlin_noise3_wrap_nonpow2(x := input_x; y := input_y; z := input_z; x_wrap := input_x_wrap; y_wrap := input_y_wrap; z_wrap := input_z_wrap; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_perlin.h:118](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6193233e15f55521"></a>
## `stb_perlin_ridge_noise3`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `lacunarity` | `float` | Параметр исходного C-объявления. |
| `gain` | `float` | Параметр исходного C-объявления. |
| `offset` | `float` | Параметр исходного C-объявления. |
| `octaves` | `int` | Параметр исходного C-объявления. |

```c
extern float stb_perlin_ridge_noise3 ( float x , float y , float z , float lacunarity , float gain , float offset , int octaves )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
math\stb\stb_perlin_ridge_noise3(x := input_x; y := input_y; z := input_z; lacunarity := input_lacunarity; gain := input_gain; offset := input_offset; octaves := input_octaves)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_perlin.h:120](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8740dbae905613df"></a>
## `stb_perlin_turbulence_noise3`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `lacunarity` | `float` | Параметр исходного C-объявления. |
| `gain` | `float` | Параметр исходного C-объявления. |
| `octaves` | `int` | Параметр исходного C-объявления. |

```c
extern float stb_perlin_turbulence_noise3 ( float x , float y , float z , float lacunarity , float gain , int octaves )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
math\stb\stb_perlin_turbulence_noise3(x := input_x; y := input_y; z := input_z; lacunarity := input_lacunarity; gain := input_gain; octaves := input_octaves)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_perlin.h:122](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c40e5826bd2e1d6"></a>
## `stbcc_get_unique_id`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `g` | `stbcc_grid *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |

```c
extern unsigned int stbcc_get_unique_id ( stbcc_grid * g , int x , int y )
```

получить уникальный идентификатор подключенного компонента, в котором он находится; он не обязательно маленький, вам понадобится hash table или что-то еще, чтобы переназначить его (или просто используйте

**Native result:** `unsigned int`.

**Форма вызова:**

```lm2
image\stb\stbcc_get_unique_id(g := input_g; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_connected_components.h:133](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L133) · [stb_connected_components.h:135](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L135)


<a id="method-capi_f4f68748e9e2c5b4"></a>
## `stbcc_grid_sizeof`

### Аргументы

Без аргументов.

```c
extern size_t stbcc_grid_sizeof ( void )
```

///////////////////////////////////////////////////////////////////////////////////////

инициализация

вы выделяете structure данных сетки под этот размер (обратите внимание, что она будет очень большой!!!)

**Native result:** `size_t`.

**Форма вызова:**

```lm2
image\stb\stbcc_grid_sizeof()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [stb_connected_components.h:95](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L95) · [stb_connected_components.h:101](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L101)


<a id="method-capi_467a2d02c0bdd49f"></a>
## `stbcc_init_grid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `g` | `stbcc_grid *` | Параметр исходного C-объявления. |
| `map` | `unsigned char *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |

```c
extern void stbcc_init_grid ( stbcc_grid * g , unsigned char * map , int w , int h )
```

инициализировать сетку, значение карты [] равно 0 = проходимо, не-0 является сплошным

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbcc_init_grid(g := input_g; map := input_map; w := input_w; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_connected_components.h:103](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L103) · [stb_connected_components.h:104](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L104)


<a id="method-capi_10bfab31d13a94a6"></a>
## `stbcc_query_grid_node_connection`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `g` | `stbcc_grid *` | Параметр исходного C-объявления. |
| `x1` | `int` | Параметр исходного C-объявления. |
| `y1` | `int` | Параметр исходного C-объявления. |
| `x2` | `int` | Параметр исходного C-объявления. |
| `y2` | `int` | Параметр исходного C-объявления. |

```c
extern int stbcc_query_grid_node_connection ( stbcc_grid * g , int x1 , int y1 , int x2 , int y2 )
```

запрос, достижимы ли два квадрата сетки друг от друга

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbcc_query_grid_node_connection(g := input_g; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_connected_components.h:116](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L116) · [stb_connected_components.h:117](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L117)


<a id="method-capi_f782f266dbbe23e2"></a>
## `stbcc_query_grid_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `g` | `stbcc_grid *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |

```c
extern int stbcc_query_grid_open ( stbcc_grid * g , int x , int y )
```

запросить structure данных сетки, является ли данный квадрат открытым или нет

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbcc_query_grid_open(g := input_g; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_connected_components.h:130](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L130) · [stb_connected_components.h:131](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L131)


<a id="method-capi_487151b028e10e0b"></a>
## `stbcc_update_batch_begin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `g` | `stbcc_grid *` | Параметр исходного C-объявления. |

```c
extern void stbcc_update_batch_begin ( stbcc_grid * g )
```

///////////////////////////////////////////////////////////////////////////////////////

бонусные function

оберните несколько вызовов stbcc_update_grid в эти function, чтобы более эффективно вычислять несколько обновлений; не могу делать запросы внутри пакета

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbcc_update_batch_begin(g := input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_connected_components.h:120](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L120) · [stb_connected_components.h:127](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L127)


<a id="method-capi_bec6d8d551a229a3"></a>
## `stbcc_update_batch_end`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `g` | `stbcc_grid *` | Параметр исходного C-объявления. |

```c
extern void stbcc_update_batch_end ( stbcc_grid * g )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbcc_update_batch_end(g := input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_connected_components.h:128](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L128)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_becf28a738447ad2"></a>
## `stbcc_update_grid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `g` | `stbcc_grid *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `solid` | `int` | Параметр исходного C-объявления. |

```c
extern void stbcc_update_grid ( stbcc_grid * g , int x , int y , int solid )
```

///////////////////////////////////////////////////////////////////////////////////////

основной функционал

обновить состояние квадрата сетки, 0 = проходимо, не-0 твердое, я могу добавить пакетное обновление, если это необходимо

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbcc_update_grid(g := input_g; x := input_x; y := input_y; solid := input_solid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_connected_components.h:107](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L107) · [stb_connected_components.h:114](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L114)


<a id="method-capi_5af6aae7126dd558"></a>
## `stbds_arrfreef`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `void *` | Параметр исходного C-объявления. |

```c
extern void stbds_arrfreef ( void * a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\stb\stbds_arrfreef(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_ds.h:535](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L535)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c35c966fdd19f62"></a>
## `stbds_arrgrowf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `void *` | Параметр исходного C-объявления. |
| `elemsize` | `size_t` | Параметр исходного C-объявления. |
| `addlen` | `size_t` | Параметр исходного C-объявления. |
| `min_cap` | `size_t` | Параметр исходного C-объявления. |

```c
extern void * stbds_arrgrowf ( void * a , size_t elemsize , size_t addlen , size_t min_cap )
```

Реализация stbds_arr

int *prev_allocs[65536];
int num_prev;

**Native result:** `void *`.

**Форма вызова:**

```lm2
seq\stb\stbds_arrgrowf(a := input_a; elemsize := input_elemsize; addlen := input_addlen; min_cap := input_min_cap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_ds.h:812](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L812) · [stb_ds.h:534](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L534)


<a id="method-capi_6211526ca91c9657"></a>
## `stbds_hash_bytes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `void *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |
| `seed` | `size_t` | Параметр исходного C-объявления. |

```c
extern size_t stbds_hash_bytes ( void * p , size_t len , size_t seed )
```

это хеш-function, используемые внутри, если вы хотите их протестировать или использовать для других целей.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
seq\stb\stbds_hash_bytes(p := input_p; len := input_len; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_ds.h:517](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L517) · [stb_ds.h:518](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L518)


<a id="method-capi_bcca1658f75dc7f9"></a>
## `stbds_hash_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char *` | Параметр исходного C-объявления. |
| `seed` | `size_t` | Параметр исходного C-объявления. |

```c
extern size_t stbds_hash_string ( char * str , size_t seed )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
seq\stb\stbds_hash_string(str := input_str; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_ds.h:519](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L519)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_54e384ec538dab20"></a>
## `stbds_hmdel_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `void *` | Параметр исходного C-объявления. |
| `elemsize` | `size_t` | Параметр исходного C-объявления. |
| `key` | `const void *` | Параметр исходного C-объявления. |
| `keysize` | `size_t` | Параметр исходного C-объявления. |
| `keyoffset` | `size_t` | Параметр исходного C-объявления. |
| `mode` | `int` | Параметр исходного C-объявления. |

```c
extern void * stbds_hmdel_key ( void * a , size_t elemsize , const void * key , size_t keysize , size_t keyoffset , int mode )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
seq\stb\stbds_hmdel_key(a := input_a; elemsize := input_elemsize; key := input_key; keysize := input_keysize; keyoffset := input_keyoffset; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_ds.h:541](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L541)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e05defe3141c41e9"></a>
## `stbds_hmfree_func`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `void *` | Параметр исходного C-объявления. |
| `elemsize` | `size_t` | Параметр исходного C-объявления. |

```c
extern void stbds_hmfree_func ( void * p , size_t elemsize )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\stb\stbds_hmfree_func(p := input_p; elemsize := input_elemsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_ds.h:536](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L536)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f794267d886a135f"></a>
## `stbds_hmget_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `void *` | Параметр исходного C-объявления. |
| `elemsize` | `size_t` | Параметр исходного C-объявления. |
| `key` | `const void *` | Параметр исходного C-объявления. |
| `keysize` | `size_t` | Параметр исходного C-объявления. |
| `mode` | `int` | Параметр исходного C-объявления. |

```c
extern void * stbds_hmget_key ( void * a , size_t elemsize , const void * key , size_t keysize , int mode )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
seq\stb\stbds_hmget_key(a := input_a; elemsize := input_elemsize; key := input_key; keysize := input_keysize; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_ds.h:537](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L537)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ddb6bd12218d75c"></a>
## `stbds_hmget_key_ts`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `void *` | Параметр исходного C-объявления. |
| `elemsize` | `size_t` | Параметр исходного C-объявления. |
| `key` | `const void *` | Параметр исходного C-объявления. |
| `keysize` | `size_t` | Параметр исходного C-объявления. |
| `temp` | `ptrdiff_t *` | Параметр исходного C-объявления. |
| `mode` | `int` | Параметр исходного C-объявления. |

```c
extern void * stbds_hmget_key_ts ( void * a , size_t elemsize , const void * key , size_t keysize , ptrdiff_t * temp , int mode )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
seq\stb\stbds_hmget_key_ts(a := input_a; elemsize := input_elemsize; key := input_key; keysize := input_keysize; temp := input_temp; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_ds.h:538](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L538)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d091ee7573457a6"></a>
## `stbds_hminit_impl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `void *` | Параметр исходного C-объявления. |
| `elemsize` | `size_t` | Параметр исходного C-объявления. |

```c
extern void * stbds_hminit_impl ( void * a , size_t elemsize )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
seq\stb\stbds_hminit_impl(a := input_a; elemsize := input_elemsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_ds.h:543](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L543)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f2a5c9bca062d35"></a>
## `stbds_hmput_default`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `void *` | Параметр исходного C-объявления. |
| `elemsize` | `size_t` | Параметр исходного C-объявления. |

```c
extern void * stbds_hmput_default ( void * a , size_t elemsize )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
seq\stb\stbds_hmput_default(a := input_a; elemsize := input_elemsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_ds.h:539](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L539)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_657ae7af41d95dd2"></a>
## `stbds_hmput_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `void *` | Параметр исходного C-объявления. |
| `elemsize` | `size_t` | Параметр исходного C-объявления. |
| `key` | `const void *` | Параметр исходного C-объявления. |
| `keysize` | `size_t` | Параметр исходного C-объявления. |
| `mode` | `int` | Параметр исходного C-объявления. |

```c
extern void * stbds_hmput_key ( void * a , size_t elemsize , const void * key , size_t keysize , int mode )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
seq\stb\stbds_hmput_key(a := input_a; elemsize := input_elemsize; key := input_key; keysize := input_keysize; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_ds.h:540](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L540)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5bd3b03bb8fc2135"></a>
## `stbds_rand_seed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `seed` | `size_t` | Параметр исходного C-объявления. |

```c
extern void stbds_rand_seed ( size_t seed )
```

для защиты от злоумышленников задайте в библиотеке случайное число, хотя бы time(), но лучше чем сильнее

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\stb\stbds_rand_seed(seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_ds.h:514](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L514) · [stb_ds.h:515](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L515)


<a id="method-capi_1c0923d7e39681fe"></a>
## `stbds_shmode_func`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `elemsize` | `size_t` | Параметр исходного C-объявления. |
| `mode` | `int` | Параметр исходного C-объявления. |

```c
extern void * stbds_shmode_func ( size_t elemsize , int mode )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
seq\stb\stbds_shmode_func(elemsize := input_elemsize; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_ds.h:542](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L542)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c0df1e39f82fde06"></a>
## `stbds_stralloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `stbds_string_arena *` | Параметр исходного C-объявления. |
| `str` | `char *` | Параметр исходного C-объявления. |

```c
extern char * stbds_stralloc ( stbds_string_arena * a , char * str )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
seq\stb\stbds_stralloc(a := input_a; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_ds.h:523](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L523)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_893096e1f030d522"></a>
## `stbds_strreset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `stbds_string_arena *` | Параметр исходного C-объявления. |

```c
extern void stbds_strreset ( stbds_string_arena * a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\stb\stbds_strreset(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_ds.h:524](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L524)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_361fda3e73429a48"></a>
## `stbds_unit_tests`

### Аргументы

Без аргументов.

```c
extern void stbds_unit_tests ( void )
```

нужно #define STBDS_UNIT_TESTS, чтобы вызвать это

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\stb\stbds_unit_tests()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [stb_ds.h:526](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L526) · [stb_ds.h:527](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L527)


<a id="method-capi_1a428404bb9918e3"></a>
## `stbhw_build_tileset_from_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ts` | `stbhw_tileset *` | Параметр исходного C-объявления. |
| `pixels` | `unsigned char *` | Параметр исходного C-объявления. |
| `stride_in_bytes` | `int` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |

```c
STBHW_EXTERN int stbhw_build_tileset_from_image ( stbhw_tileset * ts , unsigned char * pixels , int stride_in_bytes , int w , int h )
```

создайте набор плиток из изображения, соответствующего шаблону, созданному этой библиотекой. (вы выделяете memory для stbhw_tileset, и function заполняет ее; memory для отдельных плиток — malloc()ed). возвращает ненулевое значение в случае успеха, 0 в случае ошибки.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbhw_build_tileset_from_image(ts := input_ts; pixels := input_pixels; stride_in_bytes := input_stride_in_bytes; w := input_w; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_herringbone_wang_tile.h:179](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L179) · [stb_herringbone_wang_tile.h:183](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L183)


<a id="method-capi_88cde5c564e536f0"></a>
## `stbhw_free_tileset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ts` | `stbhw_tileset *` | Параметр исходного C-объявления. |

```c
STBHW_EXTERN void stbhw_free_tileset ( stbhw_tileset * ts )
```

бесплатно набор тайлов, созданный stbhw_build_tileset_from_image

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbhw_free_tileset(ts := input_ts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_herringbone_wang_tile.h:186](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L186) · [stb_herringbone_wang_tile.h:187](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L187)


<a id="method-capi_8db19f06df79f425"></a>
## `stbhw_generate_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ts` | `stbhw_tileset *` | Параметр исходного C-объявления. |
| `weighting` | `int * *` | Параметр исходного C-объявления. |
| `pixels` | `unsigned char *` | Параметр исходного C-объявления. |
| `stride_in_bytes` | `int` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |

```c
STBHW_EXTERN int stbhw_generate_image ( stbhw_tileset * ts , int * * weighting , unsigned char * pixels , int stride_in_bytes , int w , int h )
```

создать карту размером w * h пикселей (3-byte каждый) возвращает ненулевое значение в случае успеха, 0 в случае ошибки не является thread-safe (использует глобальную structure данных, чтобы избежать управления memory) взвешивание должно быть NULL, поскольку взвешивание, отличное от NULL, в настоящее время не проверено

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbhw_generate_image(ts := input_ts; weighting := input_weighting; pixels := input_pixels; stride_in_bytes := input_stride_in_bytes; w := input_w; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_herringbone_wang_tile.h:189](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L189) · [stb_herringbone_wang_tile.h:193](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L193)


<a id="method-capi_cacd7946fdd106cd"></a>
## `stbhw_get_last_error`

### Аргументы

Без аргументов.

```c
STBHW_EXTERN const char * stbhw_get_last_error ( void )
```

возвращает описание последней ошибки, вызванной любой function (не thread-safe)

**Native result:** `const char *`.

**Форма вызова:**

```lm2
image\stb\stbhw_get_last_error()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [stb_herringbone_wang_tile.h:176](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L176) · [stb_herringbone_wang_tile.h:177](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L177)


<a id="method-capi_0853a51ca9ccf512"></a>
## `stbhw_get_template_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `stbhw_config *` | Параметр исходного C-объявления. |
| `w` | `int *` | Параметр исходного C-объявления. |
| `h` | `int *` | Параметр исходного C-объявления. |

```c
STBHW_EXTERN void stbhw_get_template_size ( stbhw_config * c , int * w , int * h )
```

вычисляет размер, необходимый для изображения шаблона

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbhw_get_template_size(c := input_c; w := input_w; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_herringbone_wang_tile.h:247](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L247) · [stb_herringbone_wang_tile.h:248](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L248)


<a id="method-capi_d6e525df10f9f125"></a>
## `stbhw_make_template`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `stbhw_config *` | Параметр исходного C-объявления. |
| `data` | `unsigned char *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `stride_in_bytes` | `int` | Параметр исходного C-объявления. |

```c
STBHW_EXTERN int stbhw_make_template ( stbhw_config * c , unsigned char * data , int w , int h , int stride_in_bytes )
```

генерирует изображение шаблона, предполагая, что данные имеют длину 3*w*h byte, format RGB

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbhw_make_template(c := input_c; data := input_data; w := input_w; h := input_h; stride_in_bytes := input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_herringbone_wang_tile.h:250](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L250) · [stb_herringbone_wang_tile.h:251](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L251)


<a id="method-capi_0648a58f911d6bc7"></a>
## `stbi_convert_iphone_png_to_rgb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `flag_true_if_should_convert` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF void stbi_convert_iphone_png_to_rgb ( int flag_true_if_should_convert )
```

указать, следует ли нам обрабатывать изображения iPhone обратно в канонический format или просто передавать их через "as-is"

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbi_convert_iphone_png_to_rgb(flag_true_if_should_convert := input_flag_true_if_should_convert)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:577](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L577) · [stb_image.h:579](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L579)


<a id="method-capi_69a41aa08169ad1b"></a>
## `stbi_convert_iphone_png_to_rgb_thread`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `flag_true_if_should_convert` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF void stbi_convert_iphone_png_to_rgb_thread ( int flag_true_if_should_convert )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbi_convert_iphone_png_to_rgb_thread(flag_true_if_should_convert := input_flag_true_if_should_convert)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:588](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L588)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_da7cb34b0f3634d0"></a>
## `stbi_convert_wchar_to_utf8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `char *` | Параметр исходного C-объявления. |
| `bufferlen` | `size_t` | Параметр исходного C-объявления. |
| `input` | `const wchar_t *` | Параметр исходного C-объявления. |

```c
STBIDEF int stbi_convert_wchar_to_utf8 ( char * buffer , size_t bufferlen , const wchar_t * input )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_convert_wchar_to_utf8(buffer := input_buffer; bufferlen := input_bufferlen; input := input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:479](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L479)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9faf0fed717456d1"></a>
## `stbi_failure_reason`

### Аргументы

Без аргументов.

```c
STBIDEF const char * stbi_failure_reason ( void )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
image\stb\stbi_failure_reason()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [stb_image.h:530](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L530)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07b5de06ebbabf2a"></a>
## `stbi_flip_vertically_on_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `flip_boolean` | `int` | Параметр исходного C-объявления. |

```c
STBIWDEF void stbi_flip_vertically_on_write ( int flip_boolean )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbi_flip_vertically_on_write(flip_boolean := input_flip_boolean)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:227](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L227)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1abc6016d0def3c"></a>
## `stbi_hdr_to_ldr_gamma`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `gamma` | `float` | Параметр исходного C-объявления. |

```c
STBIDEF void stbi_hdr_to_ldr_gamma ( float gamma )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbi_hdr_to_ldr_gamma(gamma := input_gamma)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:510](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L510)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0017123b4dd58aa7"></a>
## `stbi_hdr_to_ldr_scale`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `scale` | `float` | Параметр исходного C-объявления. |

```c
STBIDEF void stbi_hdr_to_ldr_scale ( float scale )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbi_hdr_to_ldr_scale(scale := input_scale)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:511](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L511)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9f0f827715e7044d"></a>
## `stbi_image_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `retval_from_stbi_load` | `void *` | Параметр исходного C-объявления. |

```c
STBIDEF void stbi_image_free ( void * retval_from_stbi_load )
```

освободите загруженное изображение -- это всего лишь free()

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbi_image_free(retval_from_stbi_load := input_retval_from_stbi_load)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:532](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L532) · [stb_image.h:533](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L533)


<a id="method-capi_924ba7fe92dcc409"></a>
## `stbi_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `comp` | `int *` | Параметр исходного C-объявления. |

```c
STBIDEF int stbi_info ( char const * filename , int * x , int * y , int * comp )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_info(filename := input_filename; x := input_x; y := input_y; comp := input_comp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:564](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L564)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ffb8d0cef572122"></a>
## `stbi_info2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |

```c
STBIDEF stbi_info_res stbi_info2 ( char const * filename )
```

**Native result:** `stbi_info_res`.

**Форма вызова:**

```lm2
image\stb\stbi_info2(filename := input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:553](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L553)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ed6f87da2f145640"></a>
## `stbi_info2_from_callbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `clbk` | `stbi_io_callbacks const *` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
STBIDEF stbi_info_res stbi_info2_from_callbacks ( stbi_io_callbacks const * clbk , void * user )
```

**Native result:** `stbi_info_res`.

**Форма вызова:**

```lm2
image\stb\stbi_info2_from_callbacks(clbk := input_clbk; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:550](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L550)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0965de590fb48fb2"></a>
## `stbi_info2_from_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `FILE *` | Параметр исходного C-объявления. |

```c
STBIDEF stbi_info_res stbi_info2_from_file ( FILE * f )
```

**Native result:** `stbi_info_res`.

**Форма вызова:**

```lm2
image\stb\stbi_info2_from_file(f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:554](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L554)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_208e4a6c1cac3d19"></a>
## `stbi_info2_from_memory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `stbi_uc const *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF stbi_info_res stbi_info2_from_memory ( stbi_uc const * buffer , int len )
```

**Native result:** `stbi_info_res`.

**Форма вызова:**

```lm2
image\stb\stbi_info2_from_memory(buffer := input_buffer; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:549](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L549)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c7079c3f82437d7"></a>
## `stbi_info_from_callbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `clbk` | `stbi_io_callbacks const *` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `comp` | `int *` | Параметр исходного C-объявления. |

```c
STBIDEF int stbi_info_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * comp )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_info_from_callbacks(clbk := input_clbk; user := input_user; x := input_x; y := input_y; comp := input_comp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:559](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L559)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70315afc7cd80d80"></a>
## `stbi_info_from_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `FILE *` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `comp` | `int *` | Параметр исходного C-объявления. |

```c
STBIDEF int stbi_info_from_file ( FILE * f , int * x , int * y , int * comp )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_info_from_file(f := input_f; x := input_x; y := input_y; comp := input_comp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:565](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L565)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12797a4bed6a8c3c"></a>
## `stbi_info_from_memory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `stbi_uc const *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `comp` | `int *` | Параметр исходного C-объявления. |

```c
STBIDEF int stbi_info_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * comp )
```

получить размеры и компоненты изображения без полного декодирования (старый API)

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_info_from_memory(buffer := input_buffer; len := input_len; x := input_x; y := input_y; comp := input_comp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:557](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L557) · [stb_image.h:558](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L558)


<a id="method-capi_3889ece2565c1dea"></a>
## `stbi_is_16_bit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |

```c
STBIDEF int stbi_is_16_bit ( char const * filename )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_is_16_bit(filename := input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:566](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L566)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d373e22fe50229ee"></a>
## `stbi_is_16_bit_from_callbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `clbk` | `stbi_io_callbacks const *` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
STBIDEF int stbi_is_16_bit_from_callbacks ( stbi_io_callbacks const * clbk , void * user )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_is_16_bit_from_callbacks(clbk := input_clbk; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:561](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L561)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6360e5466c592f45"></a>
## `stbi_is_16_bit_from_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `FILE *` | Параметр исходного C-объявления. |

```c
STBIDEF int stbi_is_16_bit_from_file ( FILE * f )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_is_16_bit_from_file(f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:567](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L567)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8bff1819179428f3"></a>
## `stbi_is_16_bit_from_memory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `stbi_uc const *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF int stbi_is_16_bit_from_memory ( stbi_uc const * buffer , int len )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_is_16_bit_from_memory(buffer := input_buffer; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:560](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L560)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5957a98128561320"></a>
## `stbi_is_hdr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |

```c
STBIDEF int stbi_is_hdr ( char const * filename )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_is_hdr(filename := input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:523](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L523)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b9b91bed27dff0c"></a>
## `stbi_is_hdr_from_callbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `clbk` | `stbi_io_callbacks const *` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
STBIDEF int stbi_is_hdr_from_callbacks ( stbi_io_callbacks const * clbk , void * user )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_is_hdr_from_callbacks(clbk := input_clbk; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:520](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L520)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aab5484293591037"></a>
## `stbi_is_hdr_from_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `FILE *` | Параметр исходного C-объявления. |

```c
STBIDEF int stbi_is_hdr_from_file ( FILE * f )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_is_hdr_from_file(f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:524](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L524)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b38869fa315f23e"></a>
## `stbi_is_hdr_from_memory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `stbi_uc const *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF int stbi_is_hdr_from_memory ( stbi_uc const * buffer , int len )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_is_hdr_from_memory(buffer := input_buffer; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:521](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L521)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e788f47e5c5540ce"></a>
## `stbi_ldr_to_hdr_gamma`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `gamma` | `float` | Параметр исходного C-объявления. |

```c
STBIDEF void stbi_ldr_to_hdr_gamma ( float gamma )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbi_ldr_to_hdr_gamma(gamma := input_gamma)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:515](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L515)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73d10a9ddf44a605"></a>
## `stbi_ldr_to_hdr_scale`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `scale` | `float` | Параметр исходного C-объявления. |

```c
STBIDEF void stbi_ldr_to_hdr_scale ( float scale )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbi_ldr_to_hdr_scale(scale := input_scale)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:516](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L516)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ef4d228ee73a8300"></a>
## `stbi_load`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `channels_in_file` | `int *` | Параметр исходного C-объявления. |
| `desired_channels` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF stbi_uc * stbi_load ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_uc *`.

**Форма вызова:**

```lm2
image\stb\stbi_load(filename := input_filename; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:469](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L469)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3d1c88d30a1d8ac"></a>
## `stbi_load_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `channels_in_file` | `int *` | Параметр исходного C-объявления. |
| `desired_channels` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF stbi_us * stbi_load_16 ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_us *`.

**Форма вызова:**

```lm2
image\stb\stbi_load_16(filename := input_filename; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:491](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L491)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52b404e7dfec095c"></a>
## `stbi_load_16_from_callbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `clbk` | `stbi_io_callbacks const *` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `channels_in_file` | `int *` | Параметр исходного C-объявления. |
| `desired_channels` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF stbi_us * stbi_load_16_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_us *`.

**Форма вызова:**

```lm2
image\stb\stbi_load_16_from_callbacks(clbk := input_clbk; user := input_user; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:488](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L488)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a22a48a124f22b0"></a>
## `stbi_load_16_from_memory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `stbi_uc const *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `channels_in_file` | `int *` | Параметр исходного C-объявления. |
| `desired_channels` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF stbi_us * stbi_load_16_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )
```

/////////////////////////////////

16-bit на канал интерфейс

**Native result:** `stbi_us *`.

**Форма вызова:**

```lm2
image\stb\stbi_load_16_from_memory(buffer := input_buffer; len := input_len; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:482](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L482) · [stb_image.h:487](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L487)


<a id="method-capi_63f4398042afd023"></a>
## `stbi_load_from_callbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `clbk` | `stbi_io_callbacks const *` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `channels_in_file` | `int *` | Параметр исходного C-объявления. |
| `desired_channels` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF stbi_uc * stbi_load_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_uc *`.

**Форма вызова:**

```lm2
image\stb\stbi_load_from_callbacks(clbk := input_clbk; user := input_user; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:466](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L466)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89715e7a5d12f9cc"></a>
## `stbi_load_from_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `FILE *` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `channels_in_file` | `int *` | Параметр исходного C-объявления. |
| `desired_channels` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF stbi_uc * stbi_load_from_file ( FILE * f , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_uc *`.

**Форма вызова:**

```lm2
image\stb\stbi_load_from_file(f := input_f; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:470](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L470)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93e91ba8166864dd"></a>
## `stbi_load_from_file_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `FILE *` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `channels_in_file` | `int *` | Параметр исходного C-объявления. |
| `desired_channels` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF stbi_us * stbi_load_from_file_16 ( FILE * f , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_us *`.

**Форма вызова:**

```lm2
image\stb\stbi_load_from_file_16(f := input_f; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:492](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L492)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_063ce5573bf961ee"></a>
## `stbi_load_from_memory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `stbi_uc const *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `channels_in_file` | `int *` | Параметр исходного C-объявления. |
| `desired_channels` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF stbi_uc * stbi_load_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )
```

/////////////////////////////////

8-bit на канал интерфейс

**Native result:** `stbi_uc *`.

**Форма вызова:**

```lm2
image\stb\stbi_load_from_memory(buffer := input_buffer; len := input_len; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:460](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L460) · [stb_image.h:465](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L465)


<a id="method-capi_b5b10c442ca2b571"></a>
## `stbi_load_gif_from_memory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `stbi_uc const *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |
| `delays` | `int * *` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `z` | `int *` | Параметр исходного C-объявления. |
| `comp` | `int *` | Параметр исходного C-объявления. |
| `req_comp` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF stbi_uc * stbi_load_gif_from_memory ( stbi_uc const * buffer , int len , int * * delays , int * x , int * y , int * z , int * comp , int req_comp )
```

для stbi_load_from_file pointer файла остается сразу после изображения

**Native result:** `stbi_uc *`.

**Форма вызова:**

```lm2
image\stb\stbi_load_gif_from_memory(buffer := input_buffer; len := input_len; delays := input_delays; x := input_x; y := input_y; z := input_z; comp := input_comp; req_comp := input_req_comp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:471](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L471) · [stb_image.h:475](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L475)


<a id="method-capi_e47d197b591ac2dc"></a>
## `stbi_loadf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `channels_in_file` | `int *` | Параметр исходного C-объявления. |
| `desired_channels` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF float * stbi_loadf ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `float *`.

**Форма вызова:**

```lm2
image\stb\stbi_loadf(filename := input_filename; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:504](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L504)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_16e530e2fafb691d"></a>
## `stbi_loadf_from_callbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `clbk` | `stbi_io_callbacks const *` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `channels_in_file` | `int *` | Параметр исходного C-объявления. |
| `desired_channels` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF float * stbi_loadf_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `float *`.

**Форма вызова:**

```lm2
image\stb\stbi_loadf_from_callbacks(clbk := input_clbk; user := input_user; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:501](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L501)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e39fc20fea207ce"></a>
## `stbi_loadf_from_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `FILE *` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `channels_in_file` | `int *` | Параметр исходного C-объявления. |
| `desired_channels` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF float * stbi_loadf_from_file ( FILE * f , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `float *`.

**Форма вызова:**

```lm2
image\stb\stbi_loadf_from_file(f := input_f; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:505](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L505)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ecb151984dd9342"></a>
## `stbi_loadf_from_memory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `stbi_uc const *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |
| `x` | `int *` | Параметр исходного C-объявления. |
| `y` | `int *` | Параметр исходного C-объявления. |
| `channels_in_file` | `int *` | Параметр исходного C-объявления. |
| `desired_channels` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF float * stbi_loadf_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )
```

/////////////////////////////////

float-поканальный интерфейс

**Native result:** `float *`.

**Форма вызова:**

```lm2
image\stb\stbi_loadf_from_memory(buffer := input_buffer; len := input_len; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:495](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L495) · [stb_image.h:500](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L500)


<a id="method-capi_f6a8bf57c199493f"></a>
## `stbi_set_flip_vertically_on_load`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `flag_true_if_should_flip` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF void stbi_set_flip_vertically_on_load ( int flag_true_if_should_flip )
```

переверните изображение по вертикали, чтобы первый пиксель в выходном array был внизу слева

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbi_set_flip_vertically_on_load(flag_true_if_should_flip := input_flag_true_if_should_flip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:581](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L581) · [stb_image.h:582](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L582)


<a id="method-capi_8aaf4d9f0d959019"></a>
## `stbi_set_flip_vertically_on_load_thread`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `flag_true_if_should_flip` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF void stbi_set_flip_vertically_on_load_thread ( int flag_true_if_should_flip )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbi_set_flip_vertically_on_load_thread(flag_true_if_should_flip := input_flag_true_if_should_flip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:589](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L589)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe812cfdf83974c7"></a>
## `stbi_set_unpremultiply_on_load`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `flag_true_if_should_unpremultiply` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF void stbi_set_unpremultiply_on_load ( int flag_true_if_should_unpremultiply )
```

для format изображений, в которых явно указано, что у них предварительно умножена альфа, мы просто возвращаем цвета, хранящиеся в файле. установите этот flag, чтобы принудительно отменить предварительное умножение. результаты не определены, если переполнение без предварительного умножения.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbi_set_unpremultiply_on_load(flag_true_if_should_unpremultiply := input_flag_true_if_should_unpremultiply)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:572](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L572) · [stb_image.h:575](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L575)


<a id="method-capi_ef438d1748b09964"></a>
## `stbi_set_unpremultiply_on_load_thread`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `flag_true_if_should_unpremultiply` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF void stbi_set_unpremultiply_on_load_thread ( int flag_true_if_should_unpremultiply )
```

как указано выше, но применяется только к изображениям, загруженным в thread, вызывающий function. Эта function доступна только в том случае, если ваш compiler поддерживает локальные переменные thread; вызов его не сможет связать, если ваш compiler этого не сделает

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbi_set_unpremultiply_on_load_thread(flag_true_if_should_unpremultiply := input_flag_true_if_should_unpremultiply)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:584](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L584) · [stb_image.h:587](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L587)


<a id="method-capi_e7dac00cd0de75cd"></a>
## `stbi_write_bmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_bmp ( char const * filename , int w , int h , int comp , const void * data )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_bmp(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:199](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L199)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe87935f800455ea"></a>
## `stbi_write_bmp_strided`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `stride_in_bytes` | `ptrdiff_t` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_bmp_strided ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_bmp_strided(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:204](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L204)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_196ddfa85b99d7ce"></a>
## `stbi_write_bmp_strided_to_func`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `stbi_write_func *` | Параметр исходного C-объявления. |
| `context` | `void *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `stride_in_bytes` | `ptrdiff_t` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_bmp_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_bmp_strided_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:222](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L222)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_135b6d9467943518"></a>
## `stbi_write_bmp_to_func`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `stbi_write_func *` | Параметр исходного C-объявления. |
| `context` | `void *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_bmp_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_bmp_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:217](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L217)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3abea94ea4efe8b4"></a>
## `stbi_write_hdr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const float *` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_hdr ( char const * filename , int w , int h , int comp , const float * data )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_hdr(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:201](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L201)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2150fc436d2c35e5"></a>
## `stbi_write_hdr_strided`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const float *` | Параметр исходного C-объявления. |
| `stride_in_bytes` | `ptrdiff_t` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_hdr_strided ( char const * filename , int w , int h , int comp , const float * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_hdr_strided(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:206](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L206)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_168e7d846adbfff3"></a>
## `stbi_write_hdr_strided_to_func`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `stbi_write_func *` | Параметр исходного C-объявления. |
| `context` | `void *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const float *` | Параметр исходного C-объявления. |
| `stride_in_bytes` | `ptrdiff_t` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_hdr_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const float * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_hdr_strided_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:224](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L224)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_10df3bd1855df4b9"></a>
## `stbi_write_hdr_to_func`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `stbi_write_func *` | Параметр исходного C-объявления. |
| `context` | `void *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const float *` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_hdr_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const float * data )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_hdr_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:219](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L219)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ce20466e35d80b5"></a>
## `stbi_write_jpg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `quality` | `int` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_jpg ( char const * filename , int x , int y , int comp , const void * data , int quality )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_jpg(filename := input_filename; x := input_x; y := input_y; comp := input_comp; data := input_data; quality := input_quality)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:202](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L202)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51941b5f51f8bb98"></a>
## `stbi_write_jpg_strided`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `stride_in_bytes` | `ptrdiff_t` | Параметр исходного C-объявления. |
| `quality` | `int` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_jpg_strided ( char const * filename , int x , int y , int comp , const void * data , ptrdiff_t stride_in_bytes , int quality )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_jpg_strided(filename := input_filename; x := input_x; y := input_y; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes; quality := input_quality)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:207](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L207)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a74df54f1ea5e88f"></a>
## `stbi_write_jpg_strided_to_func`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `stbi_write_func *` | Параметр исходного C-объявления. |
| `context` | `void *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `stride_in_bytes` | `ptrdiff_t` | Параметр исходного C-объявления. |
| `quality` | `int` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_jpg_strided_to_func ( stbi_write_func * func , void * context , int x , int y , int comp , const void * data , ptrdiff_t stride_in_bytes , int quality )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_jpg_strided_to_func(func := input_func; context := input_context; x := input_x; y := input_y; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes; quality := input_quality)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:225](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L225)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0882fbcc24af6f94"></a>
## `stbi_write_jpg_to_func`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `stbi_write_func *` | Параметр исходного C-объявления. |
| `context` | `void *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `quality` | `int` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_jpg_to_func ( stbi_write_func * func , void * context , int x , int y , int comp , const void * data , int quality )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_jpg_to_func(func := input_func; context := input_context; x := input_x; y := input_y; comp := input_comp; data := input_data; quality := input_quality)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:220](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L220)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_76cc157f49b4c6ed"></a>
## `stbi_write_png`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `stride_in_bytes` | `ptrdiff_t` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_png ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_png(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:198](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L198)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd058da881dd03c8"></a>
## `stbi_write_png_to_func`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `stbi_write_func *` | Параметр исходного C-объявления. |
| `context` | `void *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `stride_in_bytes` | `ptrdiff_t` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_png_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_png_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:216](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L216)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0148f501eb511ee9"></a>
## `stbi_write_tga`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_tga ( char const * filename , int w , int h , int comp , const void * data )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_tga(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:200](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L200)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f0fb5a827958057"></a>
## `stbi_write_tga_strided`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `stride_in_bytes` | `ptrdiff_t` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_tga_strided ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_tga_strided(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:205](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L205)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ab832acd61d92df"></a>
## `stbi_write_tga_strided_to_func`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `stbi_write_func *` | Параметр исходного C-объявления. |
| `context` | `void *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `stride_in_bytes` | `ptrdiff_t` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_tga_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_tga_strided_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:223](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L223)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d19eab730276fe09"></a>
## `stbi_write_tga_to_func`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `stbi_write_func *` | Параметр исходного C-объявления. |
| `context` | `void *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `comp` | `int` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbi_write_tga_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_write_tga_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:218](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L218)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a9e633ae3dc3039a"></a>
## `stbi_zlib_decode_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obuffer` | `char *` | Параметр исходного C-объявления. |
| `olen` | `int` | Параметр исходного C-объявления. |
| `ibuffer` | `const char *` | Параметр исходного C-объявления. |
| `ilen` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF int stbi_zlib_decode_buffer ( char * obuffer , int olen , const char * ibuffer , int ilen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_zlib_decode_buffer(obuffer := input_obuffer; olen := input_olen; ibuffer := input_ibuffer; ilen := input_ilen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:596](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L596)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6769853cc17a587f"></a>
## `stbi_zlib_decode_malloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `const char *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |
| `outlen` | `int *` | Параметр исходного C-объявления. |

```c
STBIDEF char * stbi_zlib_decode_malloc ( const char * buffer , int len , int * outlen )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
image\stb\stbi_zlib_decode_malloc(buffer := input_buffer; len := input_len; outlen := input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:595](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L595)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea955e0063a4c42e"></a>
## `stbi_zlib_decode_malloc_guesssize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `const char *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |
| `initial_size` | `int` | Параметр исходного C-объявления. |
| `outlen` | `int *` | Параметр исходного C-объявления. |

```c
STBIDEF char * stbi_zlib_decode_malloc_guesssize ( const char * buffer , int len , int initial_size , int * outlen )
```

Клиент ZLIB — используется PNG, доступен для других целей.

**Native result:** `char *`.

**Форма вызова:**

```lm2
image\stb\stbi_zlib_decode_malloc_guesssize(buffer := input_buffer; len := input_len; initial_size := input_initial_size; outlen := input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:591](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L591) · [stb_image.h:593](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L593)


<a id="method-capi_c66a0c5218e9642b"></a>
## `stbi_zlib_decode_malloc_guesssize_headerflag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `const char *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |
| `initial_size` | `int` | Параметр исходного C-объявления. |
| `outlen` | `int *` | Параметр исходного C-объявления. |
| `parse_header` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF char * stbi_zlib_decode_malloc_guesssize_headerflag ( const char * buffer , int len , int initial_size , int * outlen , int parse_header )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
image\stb\stbi_zlib_decode_malloc_guesssize_headerflag(buffer := input_buffer; len := input_len; initial_size := input_initial_size; outlen := input_outlen; parse_header := input_parse_header)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:594](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L594)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8762bef6a229dccd"></a>
## `stbi_zlib_decode_noheader_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obuffer` | `char *` | Параметр исходного C-объявления. |
| `olen` | `int` | Параметр исходного C-объявления. |
| `ibuffer` | `const char *` | Параметр исходного C-объявления. |
| `ilen` | `int` | Параметр исходного C-объявления. |

```c
STBIDEF int stbi_zlib_decode_noheader_buffer ( char * obuffer , int olen , const char * ibuffer , int ilen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbi_zlib_decode_noheader_buffer(obuffer := input_obuffer; olen := input_olen; ibuffer := input_ibuffer; ilen := input_ilen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:599](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L599)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9689ef6f7256d9e"></a>
## `stbi_zlib_decode_noheader_malloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `const char *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |
| `outlen` | `int *` | Параметр исходного C-объявления. |

```c
STBIDEF char * stbi_zlib_decode_noheader_malloc ( const char * buffer , int len , int * outlen )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
image\stb\stbi_zlib_decode_noheader_malloc(buffer := input_buffer; len := input_len; outlen := input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image.h:598](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L598)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3af6b0963c29cc16"></a>
## `stbir_build_samplers`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |

```c
STBIRDEF int stbir_build_samplers ( STBIR_RESIZE * resize )
```

===============================================================

=========================================================== Вы можете вызвать build_samplers, чтобы предварительно построить все внутренние данные, которые нам нужны для повторной выборки.
Затем, если вы вызовете resize_extended много раз с одним и тем же размером, вы заплатите стоимость только один раз.
Если вы позвоните build_samplers, в конечном итоге вам придется позвонить free_samplers.
--------------------------------

При этом создаются сэмплеры и выполняется одно распределение.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbir_build_samplers(resize := input_resize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:746](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L746) · [stb_image_resize2.h:757](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L757)


<a id="method-capi_0153428a8ff2c4e0"></a>
## `stbir_build_samplers_with_splits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |
| `try_splits` | `int` | Параметр исходного C-объявления. |

```c
STBIRDEF int stbir_build_samplers_with_splits ( STBIR_RESIZE * resize , int try_splits )
```

=========================================================== Используйте эти function для многопоточности. 1) Сначала вы вызываете stbir_build_samplers_with_splits в main thread 2) Затем stbir_resize_extended_split в каждом thread 3) stbir_free_samplers , когда это делается в main thread --------------------------------

Это создаст сэмплеры для потоковой обработки.
Вы можете указать количество thread, которые хотите использовать (try_splits).
Он возвращает количество разбиений (thread), с помощью которых вы можете его вызвать.
Это может быть меньше: когда изображение не может быть разделено таким количеством способов или когда оценка сборки говорит, что большее количество thread не поможет.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbir_build_samplers_with_splits(resize := input_resize; try_splits := input_try_splits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:768](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L768) · [stb_image_resize2.h:781](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L781)


<a id="method-capi_4aef9a118ed58a70"></a>
## `stbir_free_samplers`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |

```c
STBIRDEF void stbir_free_samplers ( STBIR_RESIZE * resize )
```

Вы должны позвонить сюда, если вы звоните stbir_build_samplers или stbir_build_samplers_with_splits.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbir_free_samplers(resize := input_resize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:759](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L759) · [stb_image_resize2.h:760](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L760)


<a id="method-capi_b014bfb1105a2983"></a>
## `stbir_resize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input_pixels` | `const void *` | Параметр исходного C-объявления. |
| `input_w` | `int` | Параметр исходного C-объявления. |
| `input_h` | `int` | Параметр исходного C-объявления. |
| `input_stride_in_bytes` | `stbir_int64` | Параметр исходного C-объявления. |
| `output_pixels` | `void *` | Параметр исходного C-объявления. |
| `output_w` | `int` | Параметр исходного C-объявления. |
| `output_h` | `int` | Параметр исходного C-объявления. |
| `output_stride_in_bytes` | `stbir_int64` | Параметр исходного C-объявления. |
| `pixel_layout` | `stbir_pixel_layout` | Параметр исходного C-объявления. |
| `data_type` | `stbir_datatype` | Параметр исходного C-объявления. |
| `edge` | `stbir_edge` | Параметр исходного C-объявления. |
| `filter` | `stbir_filter` | Параметр исходного C-объявления. |

```c
STBIRDEF void * stbir_resize ( const void * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , void * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_layout , stbir_datatype data_type , stbir_edge edge , stbir_filter filter )
```

средний API

**Native result:** `void *`.

**Форма вызова:**

```lm2
image\stb\stbir_resize(input_pixels := input_input_pixels; input_w := input_input_w; input_h := input_input_h; input_stride_in_bytes := input_input_stride_in_bytes; output_pixels := input_output_pixels; output_w := input_output_w; output_h := input_output_h; output_stride_in_bytes := input_output_stride_in_bytes; pixel_layout := input_pixel_layout; data_type := input_data_type; edge := input_edge; filter := input_filter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:601](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L601) · [stb_image_resize2.h:602](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L602)


<a id="method-capi_1188ed2139a37eec"></a>
## `stbir_resize_build_profile_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out_info` | `STBIR_PROFILE_INFO *` | Параметр исходного C-объявления. |
| `resize` | `STBIR_RESIZE const *` | Параметр исходного C-объявления. |

```c
STBIRDEF void stbir_resize_build_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize )
```

используйте после вызова stbir_resize_extended (или stbir_build_samplers или stbir_build_samplers_with_splits)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbir_resize_build_profile_info(out_info := input_out_info; resize := input_resize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:875](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L875) · [stb_image_resize2.h:876](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L876)


<a id="method-capi_e256e4651278c9a2"></a>
## `stbir_resize_extended`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |

```c
STBIRDEF int stbir_resize_extended ( STBIR_RESIZE * resize )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbir_resize_extended(resize := input_resize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:765](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L765)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_815bd6999038b718"></a>
## `stbir_resize_extended_profile_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out_info` | `STBIR_PROFILE_INFO *` | Параметр исходного C-объявления. |
| `resize` | `STBIR_RESIZE const *` | Параметр исходного C-объявления. |

```c
STBIRDEF void stbir_resize_extended_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize )
```

использовать после вызова stbir_resize_extended

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbir_resize_extended_profile_info(out_info := input_out_info; resize := input_resize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:878](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L878) · [stb_image_resize2.h:879](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L879)


<a id="method-capi_03897341e6f0702f"></a>
## `stbir_resize_extended_split`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |
| `split_start` | `int` | Параметр исходного C-объявления. |
| `split_count` | `int` | Параметр исходного C-объявления. |

```c
STBIRDEF int stbir_resize_extended_split ( STBIR_RESIZE * resize , int split_start , int split_count )
```

Эта function выполняет разделение изменения размера (вы вызываете эту function для каждого разделения в нескольких thread). Разделение — это часть выходного пиксельного пространства изменения размера.

Обратите внимание, что вы должны вызвать stbir_build_samplers_with_splits перед stbir_resize_extended_split!

Обычно вы всегда будете называть stbir_resize_extended_split с split_start как thread_index и "1" для split_count.
Но если у вас возникла странная ситуация, когда вам MIGHT нужны thread 8, а иногда только thread 4, вы можете использовать 0,2,4,6  для split_start и использовать "2" для split_count каждый раз, чтобы превратиться в Изменение размера резьбы 4. (Это необычно).

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbir_resize_extended_split(resize := input_resize; split_start := input_split_start; split_count := input_split_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:783](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L783) · [stb_image_resize2.h:794](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L794)


<a id="method-capi_ff6fed144300de9e"></a>
## `stbir_resize_float_linear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input_pixels` | `const float *` | Параметр исходного C-объявления. |
| `input_w` | `int` | Параметр исходного C-объявления. |
| `input_h` | `int` | Параметр исходного C-объявления. |
| `input_stride_in_bytes` | `stbir_int64` | Параметр исходного C-объявления. |
| `output_pixels` | `float *` | Параметр исходного C-объявления. |
| `output_w` | `int` | Параметр исходного C-объявления. |
| `output_h` | `int` | Параметр исходного C-объявления. |
| `output_stride_in_bytes` | `stbir_int64` | Параметр исходного C-объявления. |
| `pixel_type` | `stbir_pixel_layout` | Параметр исходного C-объявления. |

```c
STBIRDEF float * stbir_resize_float_linear ( const float * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , float * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_type )
```

**Native result:** `float *`.

**Форма вызова:**

```lm2
image\stb\stbir_resize_float_linear(input_pixels := input_input_pixels; input_w := input_input_w; input_h := input_input_h; input_stride_in_bytes := input_input_stride_in_bytes; output_pixels := input_output_pixels; output_w := input_output_w; output_h := input_output_h; output_stride_in_bytes := input_output_stride_in_bytes; pixel_type := input_pixel_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:549](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L549)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1fe61da615a9aed5"></a>
## `stbir_resize_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |
| `input_pixels` | `const void *` | Параметр исходного C-объявления. |
| `input_w` | `int` | Параметр исходного C-объявления. |
| `input_h` | `int` | Параметр исходного C-объявления. |
| `input_stride_in_bytes` | `stbir_int64` | Параметр исходного C-объявления. |
| `output_pixels` | `void *` | Параметр исходного C-объявления. |
| `output_w` | `int` | Параметр исходного C-объявления. |
| `output_h` | `int` | Параметр исходного C-объявления. |
| `output_stride_in_bytes` | `stbir_int64` | Параметр исходного C-объявления. |
| `pixel_layout` | `stbir_pixel_layout` | Параметр исходного C-объявления. |
| `data_type` | `stbir_datatype` | Параметр исходного C-объявления. |

```c
STBIRDEF void stbir_resize_init ( STBIR_RESIZE * resize , const void * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , void * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_layout , stbir_datatype data_type )
```

API расширенной сложности

Во-первых, вы всегда должны вызывать stbir_resize_init в structure изменения размера перед любыми другими вызовами!

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbir_resize_init(resize := input_resize; input_pixels := input_input_pixels; input_w := input_input_w; input_h := input_input_h; input_stride_in_bytes := input_input_stride_in_bytes; output_pixels := input_output_pixels; output_w := input_output_w; output_h := input_output_h; output_stride_in_bytes := input_output_stride_in_bytes; pixel_layout := input_pixel_layout; data_type := input_data_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:684](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L684) · [stb_image_resize2.h:688](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L688)


<a id="method-capi_8fb79974020cb91d"></a>
## `stbir_resize_split_profile_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out_info` | `STBIR_PROFILE_INFO *` | Параметр исходного C-объявления. |
| `resize` | `STBIR_RESIZE const *` | Параметр исходного C-объявления. |
| `split_start` | `int` | Параметр исходного C-объявления. |
| `split_num` | `int` | Параметр исходного C-объявления. |

```c
STBIRDEF void stbir_resize_split_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize , int split_start , int split_num )
```

использовать после вызова stbir_resize_extended_split

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbir_resize_split_profile_info(out_info := input_out_info; resize := input_resize; split_start := input_split_start; split_num := input_split_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:881](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L881) · [stb_image_resize2.h:882](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L882)


<a id="method-capi_1819c98f201f7a77"></a>
## `stbir_resize_uint8_linear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input_pixels` | `const unsigned char *` | Параметр исходного C-объявления. |
| `input_w` | `int` | Параметр исходного C-объявления. |
| `input_h` | `int` | Параметр исходного C-объявления. |
| `input_stride_in_bytes` | `stbir_int64` | Параметр исходного C-объявления. |
| `output_pixels` | `unsigned char *` | Параметр исходного C-объявления. |
| `output_w` | `int` | Параметр исходного C-объявления. |
| `output_h` | `int` | Параметр исходного C-объявления. |
| `output_stride_in_bytes` | `stbir_int64` | Параметр исходного C-объявления. |
| `pixel_type` | `stbir_pixel_layout` | Параметр исходного C-объявления. |

```c
STBIRDEF unsigned char * stbir_resize_uint8_linear ( const unsigned char * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , unsigned char * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_type )
```

**Native result:** `unsigned char *`.

**Форма вызова:**

```lm2
image\stb\stbir_resize_uint8_linear(input_pixels := input_input_pixels; input_w := input_input_w; input_h := input_input_h; input_stride_in_bytes := input_input_stride_in_bytes; output_pixels := input_output_pixels; output_w := input_output_w; output_h := input_output_h; output_stride_in_bytes := input_output_stride_in_bytes; pixel_type := input_pixel_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:545](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L545)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3d54da49d518a8c2"></a>
## `stbir_resize_uint8_srgb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input_pixels` | `const unsigned char *` | Параметр исходного C-объявления. |
| `input_w` | `int` | Параметр исходного C-объявления. |
| `input_h` | `int` | Параметр исходного C-объявления. |
| `input_stride_in_bytes` | `stbir_int64` | Параметр исходного C-объявления. |
| `output_pixels` | `unsigned char *` | Параметр исходного C-объявления. |
| `output_w` | `int` | Параметр исходного C-объявления. |
| `output_h` | `int` | Параметр исходного C-объявления. |
| `output_stride_in_bytes` | `stbir_int64` | Параметр исходного C-объявления. |
| `pixel_type` | `stbir_pixel_layout` | Параметр исходного C-объявления. |

```c
STBIRDEF unsigned char * stbir_resize_uint8_srgb ( const unsigned char * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , unsigned char * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_type )
```

=========================================================== Простое-сложное API

Если output_pixels равен NULL (0), , то мы выделим buffer и вернем его вам.
--------------------------------

**Native result:** `unsigned char *`.

**Форма вызова:**

```lm2
image\stb\stbir_resize_uint8_srgb(input_pixels := input_input_pixels; input_w := input_input_w; input_h := input_input_h; input_stride_in_bytes := input_input_stride_in_bytes; output_pixels := input_output_pixels; output_w := input_output_w; output_h := input_output_h; output_stride_in_bytes := input_output_stride_in_bytes; pixel_type := input_pixel_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:535](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L535) · [stb_image_resize2.h:541](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L541)


<a id="method-capi_08200c0bdf2b84ca"></a>
## `stbir_set_buffer_ptrs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |
| `input_pixels` | `const void *` | Параметр исходного C-объявления. |
| `input_stride_in_bytes` | `stbir_int64` | Параметр исходного C-объявления. |
| `output_pixels` | `void *` | Параметр исходного C-объявления. |
| `output_stride_in_bytes` | `stbir_int64` | Параметр исходного C-объявления. |

```c
STBIRDEF void stbir_set_buffer_ptrs ( STBIR_RESIZE * resize , const void * input_pixels , stbir_int64 input_stride_in_bytes , void * output_pixels , stbir_int64 output_stride_in_bytes )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbir_set_buffer_ptrs(resize := input_resize; input_pixels := input_input_pixels; input_stride_in_bytes := input_input_stride_in_bytes; output_pixels := input_output_pixels; output_stride_in_bytes := input_output_stride_in_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:700](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L700)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a51dff097f65b289"></a>
## `stbir_set_datatypes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |
| `input_type` | `stbir_datatype` | Параметр исходного C-объявления. |
| `output_type` | `stbir_datatype` | Параметр исходного C-объявления. |

```c
STBIRDEF void stbir_set_datatypes ( STBIR_RESIZE * resize , stbir_datatype input_type , stbir_datatype output_type )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbir_set_datatypes(resize := input_resize; input_type := input_input_type; output_type := input_output_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:697](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L697)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a507970306830b55"></a>
## `stbir_set_edgemodes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |
| `horizontal_edge` | `stbir_edge` | Параметр исходного C-объявления. |
| `vertical_edge` | `stbir_edge` | Параметр исходного C-объявления. |

```c
STBIRDEF int stbir_set_edgemodes ( STBIR_RESIZE * resize , stbir_edge horizontal_edge , stbir_edge vertical_edge )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbir_set_edgemodes(resize := input_resize; horizontal_edge := input_horizontal_edge; vertical_edge := input_vertical_edge)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:710](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L710)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_807d4f994d675e39"></a>
## `stbir_set_filter_callbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |
| `horizontal_filter` | `stbir__kernel_callback *` | Параметр исходного C-объявления. |
| `horizontal_support` | `stbir__support_callback *` | Параметр исходного C-объявления. |
| `vertical_filter` | `stbir__kernel_callback *` | Параметр исходного C-объявления. |
| `vertical_support` | `stbir__support_callback *` | Параметр исходного C-объявления. |

```c
STBIRDEF int stbir_set_filter_callbacks ( STBIR_RESIZE * resize , stbir__kernel_callback * horizontal_filter , stbir__support_callback * horizontal_support , stbir__kernel_callback * vertical_filter , stbir__support_callback * vertical_support )
```

Старая версия callback фильтра (для обратной совместимости) — для нового кода используйте stbir_set_filter_callbacks_new.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbir_set_filter_callbacks(resize := input_resize; horizontal_filter := input_horizontal_filter; horizontal_support := input_horizontal_support; vertical_filter := input_vertical_filter; vertical_support := input_vertical_support)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:734](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L734) · [stb_image_resize2.h:735](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L735)


<a id="method-capi_dcf819341bbba78a"></a>
## `stbir_set_filter_callbacks_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |
| `horizontal_filter` | `stbir__kernel_callback_new *` | Параметр исходного C-объявления. |
| `horizontal_support` | `stbir__support_callback_new *` | Параметр исходного C-объявления. |
| `horizontal_radius` | `stbir__radius_callback_new *` | Параметр исходного C-объявления. |
| `vertical_filter` | `stbir__kernel_callback_new *` | Параметр исходного C-объявления. |
| `vertical_support` | `stbir__support_callback_new *` | Параметр исходного C-объявления. |
| `vertical_radius` | `stbir__radius_callback_new *` | Параметр исходного C-объявления. |

```c
STBIRDEF int stbir_set_filter_callbacks_new ( STBIR_RESIZE * resize , stbir__kernel_callback_new * horizontal_filter , stbir__support_callback_new * horizontal_support , stbir__radius_callback_new * horizontal_radius , stbir__kernel_callback_new * vertical_filter , stbir__support_callback_new * vertical_support , stbir__radius_callback_new * vertical_radius )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbir_set_filter_callbacks_new(resize := input_resize; horizontal_filter := input_horizontal_filter; horizontal_support := input_horizontal_support; horizontal_radius := input_horizontal_radius; vertical_filter := input_vertical_filter; vertical_support := input_vertical_support; vertical_radius := input_vertical_radius)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:732](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L732)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d5f73500c85f6c54"></a>
## `stbir_set_filters`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |
| `horizontal_filter` | `stbir_filter` | Параметр исходного C-объявления. |
| `vertical_filter` | `stbir_filter` | Параметр исходного C-объявления. |

```c
STBIRDEF int stbir_set_filters ( STBIR_RESIZE * resize , stbir_filter horizontal_filter , stbir_filter vertical_filter )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbir_set_filters(resize := input_resize; horizontal_filter := input_horizontal_filter; vertical_filter := input_vertical_filter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:712](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L712)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8fd8a9c6520e220"></a>
## `stbir_set_input_subrect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |
| `s0` | `stbir_real` | Параметр исходного C-объявления. |
| `t0` | `stbir_real` | Параметр исходного C-объявления. |
| `s1` | `stbir_real` | Параметр исходного C-объявления. |
| `t1` | `stbir_real` | Параметр исходного C-объявления. |

```c
STBIRDEF int stbir_set_input_subrect ( STBIR_RESIZE * resize , stbir_real s0 , stbir_real t0 , stbir_real s1 , stbir_real t1 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbir_set_input_subrect(resize := input_resize; s0 := input_s0; t0 := input_t0; s1 := input_s1; t1 := input_t1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:738](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L738)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_763d5770bb2dd361"></a>
## `stbir_set_non_pm_alpha_speed_over_quality`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |
| `non_pma_alpha_speed_over_quality` | `int` | Параметр исходного C-объявления. |

```c
STBIRDEF int stbir_set_non_pm_alpha_speed_over_quality ( STBIR_RESIZE * resize , int non_pma_alpha_speed_over_quality )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbir_set_non_pm_alpha_speed_over_quality(resize := input_resize; non_pma_alpha_speed_over_quality := input_non_pma_alpha_speed_over_quality)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:745](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L745)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4aeb4be2ab780d7c"></a>
## `stbir_set_output_pixel_subrect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |
| `subx` | `int` | Параметр исходного C-объявления. |
| `suby` | `int` | Параметр исходного C-объявления. |
| `subw` | `int` | Параметр исходного C-объявления. |
| `subh` | `int` | Параметр исходного C-объявления. |

```c
STBIRDEF int stbir_set_output_pixel_subrect ( STBIR_RESIZE * resize , int subx , int suby , int subw , int subh )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbir_set_output_pixel_subrect(resize := input_resize; subx := input_subx; suby := input_suby; subw := input_subw; subh := input_subh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:739](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L739)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9be0ea0f30ac903e"></a>
## `stbir_set_pixel_callbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |
| `input_cb` | `stbir_input_callback *` | Параметр исходного C-объявления. |
| `output_cb` | `stbir_output_callback *` | Параметр исходного C-объявления. |

```c
STBIRDEF void stbir_set_pixel_callbacks ( STBIR_RESIZE * resize , stbir_input_callback * input_cb , stbir_output_callback * output_cb )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbir_set_pixel_callbacks(resize := input_resize; input_cb := input_input_cb; output_cb := input_output_cb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:698](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L698)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f73351b628826de0"></a>
## `stbir_set_pixel_layouts`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |
| `input_pixel_layout` | `stbir_pixel_layout` | Параметр исходного C-объявления. |
| `output_pixel_layout` | `stbir_pixel_layout` | Параметр исходного C-объявления. |

```c
STBIRDEF int stbir_set_pixel_layouts ( STBIR_RESIZE * resize , stbir_pixel_layout input_pixel_layout , stbir_pixel_layout output_pixel_layout )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbir_set_pixel_layouts(resize := input_resize; input_pixel_layout := input_input_pixel_layout; output_pixel_layout := input_output_pixel_layout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:709](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L709)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_99465efdbabc57e8"></a>
## `stbir_set_pixel_subrect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |
| `subx` | `int` | Параметр исходного C-объявления. |
| `suby` | `int` | Параметр исходного C-объявления. |
| `subw` | `int` | Параметр исходного C-объявления. |
| `subh` | `int` | Параметр исходного C-объявления. |

```c
STBIRDEF int stbir_set_pixel_subrect ( STBIR_RESIZE * resize , int subx , int suby , int subw , int subh )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbir_set_pixel_subrect(resize := input_resize; subx := input_subx; suby := input_suby; subw := input_subw; subh := input_subh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:737](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L737)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd86b3d562392281"></a>
## `stbir_set_user_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
STBIRDEF void stbir_set_user_data ( STBIR_RESIZE * resize , void * user_data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbir_set_user_data(resize := input_resize; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_resize2.h:699](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L699)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_75c40c0af4d9dd45"></a>
## `stbiw_convert_wchar_to_utf8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `char *` | Параметр исходного C-объявления. |
| `bufferlen` | `size_t` | Параметр исходного C-объявления. |
| `input` | `const wchar_t *` | Параметр исходного C-объявления. |

```c
STBIWDEF int stbiw_convert_wchar_to_utf8 ( char * buffer , size_t bufferlen , const wchar_t * input )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbiw_convert_wchar_to_utf8(buffer := input_buffer; bufferlen := input_bufferlen; input := input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_image_write.h:210](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L210)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ef482fd5e940770"></a>
## `stbrp_init_target`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `context` | `stbrp_context *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `nodes` | `stbrp_node *` | Параметр исходного C-объявления. |
| `num_nodes` | `int` | Параметр исходного C-объявления. |

```c
STBRP_DEF void stbrp_init_target ( stbrp_context * context , int width , int height , stbrp_node * nodes , int num_nodes )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbrp_init_target(context := input_context; width := input_width; height := input_height; nodes := input_nodes; num_nodes := input_num_nodes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_rect_pack.h:131](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7089a08a9068cff7"></a>
## `stbrp_pack_rects`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `context` | `stbrp_context *` | Параметр исходного C-объявления. |
| `rects` | `stbrp_rect *` | Параметр исходного C-объявления. |
| `num_rects` | `int` | Параметр исходного C-объявления. |

```c
STBRP_DEF int stbrp_pack_rects ( stbrp_context * context , stbrp_rect * rects , int num_rects )
```

В основном для внутреннего использования, но это максимальное поддерживаемое значение координат.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\stb\stbrp_pack_rects(context := input_context; rects := input_rects; num_rects := input_num_rects)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_rect_pack.h:89](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L89) · [stb_rect_pack.h:91](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L91)


<a id="method-capi_cc91fb9034ef88a5"></a>
## `stbrp_setup_allow_out_of_mem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `context` | `stbrp_context *` | Параметр исходного C-объявления. |
| `allow_out_of_mem` | `int` | Параметр исходного C-объявления. |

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

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbrp_setup_allow_out_of_mem(context := input_context; allow_out_of_mem := input_allow_out_of_mem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_rect_pack.h:132](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L132) · [stb_rect_pack.h:152](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L152)


<a id="method-capi_00aefcbf38860088"></a>
## `stbrp_setup_heuristic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `context` | `stbrp_context *` | Параметр исходного C-объявления. |
| `heuristic` | `int` | Параметр исходного C-объявления. |

```c
STBRP_DEF void stbrp_setup_heuristic ( stbrp_context * context , int heuristic )
```

При необходимости вызовите эту function после инициализации, но перед выполнением какой-либо упаковки, чтобы изменить обработку сценария нехватки временной memory, описанного выше. Если вы снова вызовете init, оно будет сброшено до значения по умолчанию (false).

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbrp_setup_heuristic(context := input_context; heuristic := input_heuristic)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_rect_pack.h:153](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L153) · [stb_rect_pack.h:158](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L158)


<a id="method-capi_c2548970fa8dcf88"></a>
## `stbsp_set_separators`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `comma` | `char` | Параметр исходного C-объявления. |
| `period` | `char` | Параметр исходного C-объявления. |

```c
extern void stbsp_set_separators ( char comma , char period )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\stb\stbsp_set_separators(comma := input_comma; period := input_period)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_sprintf.h:214](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L214)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_756a3c9aeecce38b"></a>
## `stbsp_snprintf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `char *` | Параметр исходного C-объявления. |
| `count` | `int` | Параметр исходного C-объявления. |
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
extern int stbsp_snprintf ( char * buf , int count , char const * fmt , ... ) __attribute__ ( ( format ( printf , 3 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [stb_sprintf.h:211](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L211)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_92920780d2264111"></a>
## `stbsp_sprintf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `char *` | Параметр исходного C-объявления. |
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
extern int stbsp_sprintf ( char * buf , char const * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

**Native result:** `int`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [stb_sprintf.h:210](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L210)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f546e3a07ae66df"></a>
## `stbsp_vsnprintf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `char *` | Параметр исходного C-объявления. |
| `count` | `int` | Параметр исходного C-объявления. |
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `va` | `va_list` | Параметр исходного C-объявления. |

```c
extern int stbsp_vsnprintf ( char * buf , int count , char const * fmt , va_list va )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\stb\stbsp_vsnprintf(buf := input_buf; count := input_count; fmt := input_fmt; va := input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_sprintf.h:209](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L209)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_559c22560b0d2966"></a>
## `stbsp_vsprintf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `char *` | Параметр исходного C-объявления. |
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `va` | `va_list` | Параметр исходного C-объявления. |

```c
extern int stbsp_vsprintf ( char * buf , char const * fmt , va_list va )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\stb\stbsp_vsprintf(buf := input_buf; fmt := input_fmt; va := input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_sprintf.h:208](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L208)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c77a61bc6bff860e"></a>
## `stbsp_vsprintfcb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `callback` | `STBSP_SPRINTFCB *` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |
| `buf` | `char *` | Параметр исходного C-объявления. |
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `va` | `va_list` | Параметр исходного C-объявления. |

```c
extern int stbsp_vsprintfcb ( STBSP_SPRINTFCB * callback , void * user , char * buf , char const * fmt , va_list va )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\stb\stbsp_vsprintfcb(callback := input_callback; user := input_user; buf := input_buf; fmt := input_fmt; va := input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_sprintf.h:213](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L213)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_715d3351c35f2904"></a>
## `stbte_action`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `act` | `enum stbte_action` | Параметр исходного C-объявления. |

```c
extern void stbte_action ( stbte_tilemap * tm , enum stbte_action act )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_action(tm := input_tm; act := input_act)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:438](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L438)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dabac9fe3dccbdce"></a>
## `stbte_clear_map`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |

```c
extern void stbte_clear_map ( stbte_tilemap * tm )
```

устанавливает размеры уровня, переопределяет предыдущие значения stbte_create_map() или все, что изменил пользователь

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_clear_map(tm := input_tm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:467](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L467) · [stb_tilemap_editor.h:470](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L470)


<a id="method-capi_511292a4e83e5d18"></a>
## `stbte_create_map`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `map_x` | `int` | Параметр исходного C-объявления. |
| `map_y` | `int` | Параметр исходного C-объявления. |
| `map_layers` | `int` | Параметр исходного C-объявления. |
| `spacing_x` | `int` | Параметр исходного C-объявления. |
| `spacing_y` | `int` | Параметр исходного C-объявления. |
| `max_tiles` | `int` | Параметр исходного C-объявления. |

```c
extern stbte_tilemap * stbte_create_map ( int map_x , int map_y , int map_layers , int spacing_x , int spacing_y , int max_tiles )
```

/////

создание

**Native result:** `stbte_tilemap *`.

**Форма вызова:**

```lm2
image\stb\stbte_create_map(map_x := input_map_x; map_y := input_map_y; map_layers := input_map_layers; spacing_x := input_spacing_x; spacing_y := input_spacing_y; max_tiles := input_max_tiles)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:362](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L362) · [stb_tilemap_editor.h:367](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L367)


<a id="method-capi_4fb3a4259d2c5406"></a>
## `stbte_define_tile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `id` | `unsigned short` | Параметр исходного C-объявления. |
| `layermask` | `unsigned int` | Параметр исходного C-объявления. |
| `category` | `const char *` | Параметр исходного C-объявления. |

```c
extern void stbte_define_tile ( stbte_tilemap * tm , unsigned short id , unsigned int layermask , const char * category )
```

создать редактируемую тайловую карту map_x : размеры карты по горизонтали (пользователь может изменить это в редакторе), <= STBTE_MAX_TILEMAP_X map_y : размеры карты по вертикали (пользователь может изменить это в редакторе) <= STBTE_MAX_TILEMAP_Y map_layers : количество слоев для использования (фиксированное), <= STBTE_MAX_LAYERS spacing_x : начальное горизонтальное расстояние между левыми краями фрагментов карты в stb_tilemap_editor пикселей spacing_y : начальное вертикальное расстояние между верхними краями фрагментов карты в пикселях stb_tilemap_editor max_tiles : максимальное количество фрагментов, которые можно определить

Если недостаточно memory, возвращается NULL.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_define_tile(tm := input_tm; id := input_id; layermask := input_layermask; category := input_category)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:368](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L368) · [stb_tilemap_editor.h:378](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L378)


<a id="method-capi_806236b1268dae8d"></a>
## `stbte_draw`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |

```c
extern void stbte_draw ( stbte_tilemap * tm )
```

вызовите это один раз, чтобы установить размер; если вы измените размер, вызовите его снова

//////

каждый frame

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_draw(tm := input_tm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:388](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L388) · [stb_tilemap_editor.h:396](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L396)


<a id="method-capi_a7605ed409c7cf0d"></a>
## `stbte_get_dimensions`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `max_x` | `int *` | Параметр исходного C-объявления. |
| `max_y` | `int *` | Параметр исходного C-объявления. |

```c
extern void stbte_get_dimensions ( stbte_tilemap * tm , int * max_x , int * max_y )
```

/////////////

сохранить/загрузить

format файла редактора не существует. Вам придется сохранять и загружать данные самостоятельно с помощью следующих function. Вы также можете использовать эти function для получения данных для непосредственной генерации уровней в игровом format. (Но сначала обязательно сохраните! Вы также можете периодически выполнять автоматическое сохранение во временный файл и т. д. и т. п.)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_get_dimensions(tm := input_tm; max_x := input_max_x; max_y := input_max_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:440](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L440) · [stb_tilemap_editor.h:451](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L451)


<a id="method-capi_af3317934b98a7f6"></a>
## `stbte_get_link`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `destx` | `int *` | Параметр исходного C-объявления. |
| `desty` | `int *` | Параметр исходного C-объявления. |

```c
extern void stbte_get_link ( stbte_tilemap * tm , int x , int y , int * destx , int * desty )
```

получить array свойств, связанный с плиткой по координатам x,y. это array чисел с плавающей запятой длиной STBTE_MAX_PROPERTIES; вам нужно интерпретировать слоты в соответствии с выбранной вами семантикой

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_get_link(tm := input_tm; x := input_x; y := input_y; destx := input_destx; desty := input_desty)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:459](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L459) · [stb_tilemap_editor.h:463](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L463)


<a id="method-capi_4a0d48d8520c0ff9"></a>
## `stbte_get_properties`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |

```c
extern float * stbte_get_properties ( stbte_tilemap * tm , int x , int y )
```

возвращает array коротких фрагментов длиной 'map_layers'. каждое короткое замыкание представляет собой одно из значений tile_id из define_tile или STBTE_EMPTY.

**Native result:** `float *`.

**Форма вызова:**

```lm2
image\stb\stbte_get_properties(tm := input_tm; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:455](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L455) · [stb_tilemap_editor.h:458](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L458)


<a id="method-capi_2c4cadb7c10b5f9c"></a>
## `stbte_get_tile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |

```c
extern short * stbte_get_tile ( stbte_tilemap * tm , int x , int y )
```

получить размеры уровня, так как пользователь может их менять

**Native result:** `short *`.

**Форма вызова:**

```lm2
image\stb\stbte_get_tile(tm := input_tm; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:452](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L452) · [stb_tilemap_editor.h:454](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L454)


<a id="method-capi_5fc3b37f804d5b6f"></a>
## `stbte_mouse_button`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `right` | `int` | Параметр исходного C-объявления. |
| `down` | `int` | Параметр исходного C-объявления. |
| `shifted` | `int` | Параметр исходного C-объявления. |
| `scrollkey` | `int` | Параметр исходного C-объявления. |

```c
extern void stbte_mouse_button ( stbte_tilemap * tm , int x , int y , int right , int down , int shifted , int scrollkey )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_mouse_button(tm := input_tm; x := input_x; y := input_y; right := input_right; down := input_down; shifted := input_shifted; scrollkey := input_scrollkey)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:411](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L411)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d8c6aeb7b46cccf"></a>
## `stbte_mouse_move`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `shifted` | `int` | Параметр исходного C-объявления. |
| `scrollkey` | `int` | Параметр исходного C-объявления. |

```c
extern void stbte_mouse_move ( stbte_tilemap * tm , int x , int y , int shifted , int scrollkey )
```

в противном случае подключите их явно:

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_mouse_move(tm := input_tm; x := input_x; y := input_y; shifted := input_shifted; scrollkey := input_scrollkey)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:409](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L409) · [stb_tilemap_editor.h:410](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L410)


<a id="method-capi_f6f9ee0790aaa186"></a>
## `stbte_mouse_sdl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `sdl_event` | `const void *` | Параметр исходного C-объявления. |
| `xscale` | `float` | Параметр исходного C-объявления. |
| `yscale` | `float` | Параметр исходного C-объявления. |
| `xoffset` | `int` | Параметр исходного C-объявления. |
| `yoffset` | `int` | Параметр исходного C-объявления. |

```c
extern void stbte_mouse_sdl ( stbte_tilemap * tm , const void * sdl_event , float xscale , float yscale , int xoffset , int yoffset )
```

/////////

пользовательский ввод

если вы используете SDL, вызовите следующую function для SDL_MOUSEMOTION, SDL_MOUSEBUTTONDOWN, SDL_MOUSEBUTTONUP, SDL_MOUSEWHEEL;
. Преобразование позволяет масштабировать координаты мыши SDL до координат stb_tilemap_editor.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_mouse_sdl(tm := input_tm; sdl_event := input_sdl_event; xscale := input_xscale; yscale := input_yscale; xoffset := input_xoffset; yoffset := input_yoffset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:400](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L400) · [stb_tilemap_editor.h:407](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L407)


<a id="method-capi_6d06964fb6fff5d4"></a>
## `stbte_mouse_wheel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `vscroll` | `int` | Параметр исходного C-объявления. |

```c
extern void stbte_mouse_wheel ( stbte_tilemap * tm , int x , int y , int vscroll )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_mouse_wheel(tm := input_tm; x := input_x; y := input_y; vscroll := input_vscroll)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:412](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L412)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9588c99fd0c14ae8"></a>
## `stbte_set_background_tile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `id` | `short` | Параметр исходного C-объявления. |

```c
extern void stbte_set_background_tile ( stbte_tilemap * tm , short id )
```

установить ссылку, идущую от x,y к destx,desty. чтобы принудительно отключить ссылку, используйте destx=desty=-1

/////

необязательно

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_set_background_tile(tm := input_tm; id := input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:481](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L481) · [stb_tilemap_editor.h:489](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L489)


<a id="method-capi_ec07c5eec417aa7c"></a>
## `stbte_set_dimensions`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `max_x` | `int` | Параметр исходного C-объявления. |
| `max_y` | `int` | Параметр исходного C-объявления. |

```c
extern void stbte_set_dimensions ( stbte_tilemap * tm , int max_x , int max_y )
```

возвращает array шорт map_layers. каждое короткое замыкание представляет собой одно из значений tile_id из define_tile или STBTE_EMPTY.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_set_dimensions(tm := input_tm; max_x := input_max_x; max_y := input_max_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:1200](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L1200) · [stb_tilemap_editor.h:466](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L466)


<a id="method-capi_4df59943f9f126f7"></a>
## `stbte_set_display`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x0` | `int` | Параметр исходного C-объявления. |
| `y0` | `int` | Параметр исходного C-объявления. |
| `x1` | `int` | Параметр исходного C-объявления. |
| `y1` | `int` | Параметр исходного C-объявления. |

```c
extern void stbte_set_display ( int x0 , int y0 , int x1 , int y1 )
```

вызовите это несколько раз для каждого тайла, чтобы установить определения тайла в редактируемую карту тайлов tm : карта тайлов, созданная stbte_create_map id : уникальный идентификатор для каждого тайла, 0 <= id < 32768 Layermask : bitmask, на каких слоях разрешена плитка: 1 = слой 0, 255 = Слои 0..7 (Обратите внимание, что на экране редактор нумерует слои от 1, а не от 0) слой 0 — самый дальний назад, слой 1 — прямо перед слоем 0 и т. д. Категория: к какой категории относится эта плитка сгруппированы в

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_set_display(x0 := input_x0; y0 := input_y0; x1 := input_x1; y1 := input_y1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:379](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L379) · [stb_tilemap_editor.h:387](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L387)


<a id="method-capi_d7c89bc5cab91b33"></a>
## `stbte_set_layername`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `layer` | `int` | Параметр исходного C-объявления. |
| `layername` | `const char *` | Параметр исходного C-объявления. |

```c
extern void stbte_set_layername ( stbte_tilemap * tm , int layer , const char * layername )
```

вызовите это, чтобы установить интервал между фрагментами карты и интервал между фрагментами палитры. если вы измените масштаб отображения, вызовите его еще раз (например, вы можете реализовать масштабирование карты самостоятельно)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_set_layername(tm := input_tm; layer := input_layer; layername := input_layername)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:498](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L498) · [stb_tilemap_editor.h:501](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L501)


<a id="method-capi_1191b307ec9adde5"></a>
## `stbte_set_link`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `destx` | `int` | Параметр исходного C-объявления. |
| `desty` | `int` | Параметр исходного C-объявления. |

```c
extern void stbte_set_link ( stbte_tilemap * tm , int x , int y , int destx , int desty )
```

установите значение n-го слота плитки в координатах x,y

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_set_link(tm := input_tm; x := input_x; y := input_y; destx := input_destx; desty := input_desty)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:478](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L478) · [stb_tilemap_editor.h:480](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L480)


<a id="method-capi_e09398c2769cea36"></a>
## `stbte_set_property`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `val` | `float` | Параметр исходного C-объявления. |

```c
extern void stbte_set_property ( stbte_tilemap * tm , int x , int y , int n , float val )
```

плитка — это ваш tile_id из define_tile или STBTE_EMPTY

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_set_property(tm := input_tm; x := input_x; y := input_y; n := input_n; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:475](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L475) · [stb_tilemap_editor.h:477](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L477)


<a id="method-capi_eeac7db476c9d225"></a>
## `stbte_set_sidewidths`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `left` | `int` | Параметр исходного C-объявления. |
| `right` | `int` | Параметр исходного C-объявления. |

```c
extern void stbte_set_sidewidths ( int left , int right )
```

выбирает плитку для заполнения нижнего слоя и используется для очистки нижних плиток; должен быть таким же ID, что и

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_set_sidewidths(left := input_left; right := input_right)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:490](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L490) · [stb_tilemap_editor.h:493](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L493)


<a id="method-capi_05f69fb1070ac321"></a>
## `stbte_set_spacing`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `spacing_x` | `int` | Параметр исходного C-объявления. |
| `spacing_y` | `int` | Параметр исходного C-объявления. |
| `palette_spacing_x` | `int` | Параметр исходного C-объявления. |
| `palette_spacing_y` | `int` | Параметр исходного C-объявления. |

```c
extern void stbte_set_spacing ( stbte_tilemap * tm , int spacing_x , int spacing_y , int palette_spacing_x , int palette_spacing_y )
```

вызовите это один раз, чтобы установить ширину левой и правой стороны. не вызывайте его снова, поскольку пользователь может его изменить

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_set_spacing(tm := input_tm; spacing_x := input_spacing_x; spacing_y := input_spacing_y; palette_spacing_x := input_palette_spacing_x; palette_spacing_y := input_palette_spacing_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:494](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L494) · [stb_tilemap_editor.h:497](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L497)


<a id="method-capi_8b7857ec52df51c1"></a>
## `stbte_set_tile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `layer` | `int` | Параметр исходного C-объявления. |
| `tile` | `signed short` | Параметр исходного C-объявления. |

```c
extern void stbte_set_tile ( stbte_tilemap * tm , int x , int y , int layer , signed short tile )
```

очищает карту, включая регион за пределами определенного региона, поэтому, если пользователь развернет карту, он не увидит там мусора

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_set_tile(tm := input_tm; x := input_x; y := input_y; layer := input_layer; tile := input_tile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:471](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L471) · [stb_tilemap_editor.h:474](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L474)


<a id="method-capi_a6f92922be9c6daf"></a>
## `stbte_tick`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `stbte_tilemap *` | Параметр исходного C-объявления. |
| `time_in_seconds_since_last_frame` | `float` | Параметр исходного C-объявления. |

```c
extern void stbte_tick ( stbte_tilemap * tm , float time_in_seconds_since_last_frame )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\stb\stbte_tick(tm := input_tm; time_in_seconds_since_last_frame := input_time_in_seconds_since_last_frame)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_tilemap_editor.h:398](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L398)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31c1b15144c8f4fd"></a>
## `stbtt_BakeFontBitmap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const unsigned char *` | Параметр исходного C-объявления. |
| `offset` | `int` | Параметр исходного C-объявления. |
| `pixel_height` | `float` | Параметр исходного C-объявления. |
| `pixels` | `unsigned char *` | Параметр исходного C-объявления. |
| `pw` | `int` | Параметр исходного C-объявления. |
| `ph` | `int` | Параметр исходного C-объявления. |
| `first_char` | `int` | Параметр исходного C-объявления. |
| `num_chars` | `int` | Параметр исходного C-объявления. |
| `chardata` | `stbtt_bakedchar *` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_BakeFontBitmap ( const unsigned char * data , int offset , float pixel_height , unsigned char * pixels , int pw , int ph , int first_char , int num_chars , stbtt_bakedchar * chardata )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_BakeFontBitmap(data := input_data; offset := input_offset; pixel_height := input_pixel_height; pixels := input_pixels; pw := input_pw; ph := input_ph; first_char := input_first_char; num_chars := input_num_chars; chardata := input_chardata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:537](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L537)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ba1ec8be22fdecc7"></a>
## `stbtt_CompareUTF8toUTF16_bigendian`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s1` | `const char *` | Параметр исходного C-объявления. |
| `len1` | `int` | Параметр исходного C-объявления. |
| `s2` | `const char *` | Параметр исходного C-объявления. |
| `len2` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_CompareUTF8toUTF16_bigendian ( const char * s1 , int len1 , const char * s2 , int len2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_CompareUTF8toUTF16_bigendian(s1 := input_s1; len1 := input_len1; s2 := input_s2; len2 := input_len2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:1049](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1049)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ce163514c6fa80a"></a>
## `stbtt_FindGlyphIndex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `unicode_codepoint` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_FindGlyphIndex ( const stbtt_fontinfo * info , int unicode_codepoint )
```

Учитывая offset в файле, определяющем шрифт, эта function создает необходимую кэшированную информацию для остальной части системы. Вы должны выделить stbtt_fontinfo самостоятельно, а stbtt_InitFont заполнит его. Вам не нужно делать ничего особенного, чтобы освободить его, поскольку содержимое представляет собой чистые данные без каких-либо дополнительных structure данных. Возвращает 0 в случае сбоя.

///////////////////////////////////////////////////////////////////////////

CHARACTER TO GLYPH-INDEX CONVERSION

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_FindGlyphIndex(info := input_info; unicode_codepoint := input_unicode_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:738](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L738) · [stb_truetype.h:749](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L749)


<a id="method-capi_1d388d4ec20cd9ff"></a>
## `stbtt_FindMatchingFont`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fontdata` | `const unsigned char *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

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

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_FindMatchingFont(fontdata := input_fontdata; name := input_name; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:967](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L967) · [stb_truetype.h:1038](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1038)


<a id="method-capi_34837e5b78113425"></a>
## `stbtt_FindSVGDoc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `gl` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF unsigned char * stbtt_FindSVGDoc ( const stbtt_fontinfo * info , int gl )
```

освобождает данные, выделенные выше

**Native result:** `unsigned char *`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_FindSVGDoc(info := input_info; gl := input_gl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:875](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L875) · [stb_truetype.h:877](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L877)


<a id="method-capi_54f6f7d976b3da29"></a>
## `stbtt_FreeBitmap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bitmap` | `unsigned char *` | Параметр исходного C-объявления. |
| `userdata` | `void *` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_FreeBitmap ( unsigned char * bitmap , void * userdata )
```

заполняет svg данными SVG персонажа. возвращает размер данных или 0, если SVG не найден.

///////////////////////////////////////////////////////////////////////////

BITMAP RENDERING

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_FreeBitmap(bitmap := input_bitmap; userdata := input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:880](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L880) · [stb_truetype.h:888](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L888)


<a id="method-capi_b83cb527a23b4f75"></a>
## `stbtt_FreeSDF`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bitmap` | `unsigned char *` | Параметр исходного C-объявления. |
| `userdata` | `void *` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_FreeSDF ( unsigned char * bitmap , void * userdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_FreeSDF(bitmap := input_bitmap; userdata := input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:962](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L962)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1664a7c19edeba7"></a>
## `stbtt_FreeShape`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `vertices` | `stbtt_vertex *` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_FreeShape ( const stbtt_fontinfo * info , stbtt_vertex * vertices )
```

возвращает количество vertex и заполняет *vertices pointer на них, они выражены в координатах "unscaled"

Форма представляет собой серию контуров. Каждый из них начинается с STBTT_moveto, затем состоит из серии смешанных сегментов STBTT_lineto и STBTT_curveto. Lineto рисует линию от предыдущей конечной точки до ее x,y; кривая to рисует квадратичную кривую Безье от предыдущей конечной точки до ее x,y, используя cx,cy в качестве контрольной точки Безье.

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_FreeShape(info := input_info; vertices := input_vertices)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:864](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L864) · [stb_truetype.h:874](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L874)


<a id="method-capi_76c8c0417902bfe2"></a>
## `stbtt_GetBakedQuad`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `chardata` | `const stbtt_bakedchar *` | Параметр исходного C-объявления. |
| `pw` | `int` | Параметр исходного C-объявления. |
| `ph` | `int` | Параметр исходного C-объявления. |
| `char_index` | `int` | Параметр исходного C-объявления. |
| `xpos` | `float *` | Параметр исходного C-объявления. |
| `ypos` | `float *` | Параметр исходного C-объявления. |
| `q` | `stbtt_aligned_quad *` | Параметр исходного C-объявления. |
| `opengl_fillrule` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_GetBakedQuad ( const stbtt_bakedchar * chardata , int pw , int ph , int char_index , float * xpos , float * ypos , stbtt_aligned_quad * q , int opengl_fillrule )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetBakedQuad(chardata := input_chardata; pw := input_pw; ph := input_ph; char_index := input_char_index; xpos := input_xpos; ypos := input_ypos; q := input_q; opengl_fillrule := input_opengl_fillrule)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:553](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L553)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b2fcb8f5df8f3f61"></a>
## `stbtt_GetCodepointBitmap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `scale_x` | `float` | Параметр исходного C-объявления. |
| `scale_y` | `float` | Параметр исходного C-объявления. |
| `codepoint` | `int` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |
| `xoff` | `int *` | Параметр исходного C-объявления. |
| `yoff` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF unsigned char * stbtt_GetCodepointBitmap ( const stbtt_fontinfo * info , float scale_x , float scale_y , int codepoint , int * width , int * height , int * xoff , int * yoff )
```

освобождает растровое изображение, расположенное ниже

**Native result:** `unsigned char *`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetCodepointBitmap(info := input_info; scale_x := input_scale_x; scale_y := input_scale_y; codepoint := input_codepoint; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:889](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L889) · [stb_truetype.h:891](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L891)


<a id="method-capi_0fa04ae3cf9e49ac"></a>
## `stbtt_GetCodepointBitmapBox`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `codepoint` | `int` | Параметр исходного C-объявления. |
| `scale_x` | `float` | Параметр исходного C-объявления. |
| `scale_y` | `float` | Параметр исходного C-объявления. |
| `ix0` | `int *` | Параметр исходного C-объявления. |
| `iy0` | `int *` | Параметр исходного C-объявления. |
| `ix1` | `int *` | Параметр исходного C-объявления. |
| `iy1` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_GetCodepointBitmapBox ( const stbtt_fontinfo * font , int codepoint , float scale_x , float scale_y , int * ix0 , int * iy0 , int * ix1 , int * iy1 )
```

то же, что stbtt_MakeCodepointBitmapSubpixel, но выполняется предварительная фильтрация (см. stbtt_PackSetOversampling)

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetCodepointBitmapBox(font := input_font; codepoint := input_codepoint; scale_x := input_scale_x; scale_y := input_scale_y; ix0 := input_ix0; iy0 := input_iy0; ix1 := input_ix1; iy1 := input_iy1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:915](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L915) · [stb_truetype.h:918](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L918)


<a id="method-capi_abc6931c06e702cc"></a>
## `stbtt_GetCodepointBitmapBoxSubpixel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `codepoint` | `int` | Параметр исходного C-объявления. |
| `scale_x` | `float` | Параметр исходного C-объявления. |
| `scale_y` | `float` | Параметр исходного C-объявления. |
| `shift_x` | `float` | Параметр исходного C-объявления. |
| `shift_y` | `float` | Параметр исходного C-объявления. |
| `ix0` | `int *` | Параметр исходного C-объявления. |
| `iy0` | `int *` | Параметр исходного C-объявления. |
| `ix1` | `int *` | Параметр исходного C-объявления. |
| `iy1` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_GetCodepointBitmapBoxSubpixel ( const stbtt_fontinfo * font , int codepoint , float scale_x , float scale_y , float shift_x , float shift_y , int * ix0 , int * iy0 , int * ix1 , int * iy1 )
```

получить bbox растрового изображения, центрированный вокруг начала координат глифа; поэтому ширина растрового изображения равна ix1-ix0, высота — iy1-iy0, а место для размещения растрового изображения в левом верхнем углу — (leftSideBearing*scale,iy0). (Обратите внимание, что растровое изображение использует y-увеличение вниз, а фигура использует y-увеличение вверх, поэтому CodepointBitmapBox и CodepointBox инвертируются.)

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetCodepointBitmapBoxSubpixel(font := input_font; codepoint := input_codepoint; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; ix0 := input_ix0; iy0 := input_iy0; ix1 := input_ix1; iy1 := input_iy1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:919](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L919) · [stb_truetype.h:925](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L925)


<a id="method-capi_45c81b55e7b4835b"></a>
## `stbtt_GetCodepointBitmapSubpixel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `scale_x` | `float` | Параметр исходного C-объявления. |
| `scale_y` | `float` | Параметр исходного C-объявления. |
| `shift_x` | `float` | Параметр исходного C-объявления. |
| `shift_y` | `float` | Параметр исходного C-объявления. |
| `codepoint` | `int` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |
| `xoff` | `int *` | Параметр исходного C-объявления. |
| `yoff` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF unsigned char * stbtt_GetCodepointBitmapSubpixel ( const stbtt_fontinfo * info , float scale_x , float scale_y , float shift_x , float shift_y , int codepoint , int * width , int * height , int * xoff , int * yoff )
```

выделяет достаточно большое одноканальное растровое изображение с разрешением 8 бит на пиксель и отображает в нем указанный символ/глиф в указанном масштабе со сглаживанием. 0 — без покрытия (прозрачный), 255 — полностью закрытый (непрозрачный). *width и *height заполняются шириной и высотой растрового изображения, которые хранятся слева направо и сверху вниз.

xoff/yoff — это offset в пикселях от начала координат глифа до верхнего левого угла растрового изображения.

**Native result:** `unsigned char *`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetCodepointBitmapSubpixel(info := input_info; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; codepoint := input_codepoint; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:892](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L892) · [stb_truetype.h:900](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L900)


<a id="method-capi_9aac3fcb8f60a71b"></a>
## `stbtt_GetCodepointBox`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `codepoint` | `int` | Параметр исходного C-объявления. |
| `x0` | `int *` | Параметр исходного C-объявления. |
| `y0` | `int *` | Параметр исходного C-объявления. |
| `x1` | `int *` | Параметр исходного C-объявления. |
| `y1` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_GetCodepointBox ( const stbtt_fontinfo * info , int codepoint , int * x0 , int * y0 , int * x1 , int * y1 )
```

дополнительная сумма для добавления к значению 'advance' между ch1 и ch2

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetCodepointBox(info := input_info; codepoint := input_codepoint; x0 := input_x0; y0 := input_y0; x1 := input_x1; y1 := input_y1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:810](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L810) · [stb_truetype.h:812](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L812)


<a id="method-capi_a9204f079e2ed5f9"></a>
## `stbtt_GetCodepointHMetrics`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `codepoint` | `int` | Параметр исходного C-объявления. |
| `advanceWidth` | `int *` | Параметр исходного C-объявления. |
| `leftSideBearing` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_GetCodepointHMetrics ( const stbtt_fontinfo * info , int codepoint , int * advanceWidth , int * leftSideBearing )
```

положение и толщина подчеркивания, как определено в таблице "post".

Возвращает 1 в случае успеха (таблица присутствует), 0 в случае неудачи.

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetCodepointHMetrics(info := input_info; codepoint := input_codepoint; advanceWidth := input_advanceWidth; leftSideBearing := input_leftSideBearing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:800](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L800) · [stb_truetype.h:804](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L804)


<a id="method-capi_113d407437c1314f"></a>
## `stbtt_GetCodepointKernAdvance`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `ch1` | `int` | Параметр исходного C-объявления. |
| `ch2` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_GetCodepointKernAdvance ( const stbtt_fontinfo * info , int ch1 , int ch2 )
```

leftSideBearing — это offset от текущего горизонтального положения до левого края символа. advanceWidth — это offset от текущего горизонтального положения до следующего горизонтального положения. Они выражаются в немасштабированных координатах.

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetCodepointKernAdvance(info := input_info; ch1 := input_ch1; ch2 := input_ch2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:805](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L805) · [stb_truetype.h:809](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L809)


<a id="method-capi_c81c40eb31d4d962"></a>
## `stbtt_GetCodepointSDF`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `scale` | `float` | Параметр исходного C-объявления. |
| `codepoint` | `int` | Параметр исходного C-объявления. |
| `padding` | `int` | Параметр исходного C-объявления. |
| `onedge_value` | `unsigned char` | Параметр исходного C-объявления. |
| `pixel_dist_scale` | `float` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |
| `xoff` | `int *` | Параметр исходного C-объявления. |
| `yoff` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF unsigned char * stbtt_GetCodepointSDF ( const stbtt_fontinfo * info , float scale , int codepoint , int padding , unsigned char onedge_value , float pixel_dist_scale , int * width , int * height , int * xoff , int * yoff )
```

**Native result:** `unsigned char *`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetCodepointSDF(info := input_info; scale := input_scale; codepoint := input_codepoint; padding := input_padding; onedge_value := input_onedge_value; pixel_dist_scale := input_pixel_dist_scale; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:966](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L966)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3307e57ef7bbf927"></a>
## `stbtt_GetCodepointSVG`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `unicode_codepoint` | `int` | Параметр исходного C-объявления. |
| `svg` | `const char * *` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_GetCodepointSVG ( const stbtt_fontinfo * info , int unicode_codepoint , const char * * svg )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetCodepointSVG(info := input_info; unicode_codepoint := input_unicode_codepoint; svg := input_svg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:878](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L878)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a6724ce88b93923"></a>
## `stbtt_GetCodepointShape`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `unicode_codepoint` | `int` | Параметр исходного C-объявления. |
| `vertices` | `stbtt_vertex * *` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_GetCodepointShape ( const stbtt_fontinfo * info , int unicode_codepoint , stbtt_vertex * * vertices )
```

возвращает ненулевое значение, если для этого глифа ничего не нарисовано

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetCodepointShape(info := input_info; unicode_codepoint := input_unicode_codepoint; vertices := input_vertices)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:860](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L860) · [stb_truetype.h:862](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L862)


<a id="method-capi_0f3421ec8b0096aa"></a>
## `stbtt_GetFontBoundingBox`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `x0` | `int *` | Параметр исходного C-объявления. |
| `y0` | `int *` | Параметр исходного C-объявления. |
| `x1` | `int *` | Параметр исходного C-объявления. |
| `y1` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_GetFontBoundingBox ( const stbtt_fontinfo * info , int * x0 , int * y0 , int * x1 , int * y1 )
```

аналогичен GetFontVMetrics, но возвращает значения "typographic" из таблицы OS/2  (специфично для файлов MS/Windows TTF).

Возвращает 1 в случае успеха (таблица присутствует), 0 в случае неудачи.

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetFontBoundingBox(info := input_info; x0 := input_x0; y0 := input_y0; x1 := input_x1; y1 := input_y1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:791](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L791) · [stb_truetype.h:796](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L796)


<a id="method-capi_3e5fd449fa1ed91d"></a>
## `stbtt_GetFontHMetrics`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `vertTypoAscender` | `int *` | Параметр исходного C-объявления. |
| `vertTypoDescender` | `int *` | Параметр исходного C-объявления. |
| `vertTypoLineGap` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_GetFontHMetrics ( const stbtt_fontinfo * info , int * vertTypoAscender , int * vertTypoDescender , int * vertTypoLineGap )
```

восхождение — это координата над базовой линией, на которую простирается шрифт; спуск — это координата ниже базовой линии, на которую расширяется шрифт (т. е. обычно она отрицательна) lineGap — это расстояние между спуском одной строки и подъемом следующей строки... поэтому вам следует увеличить вертикальное положение на "*ascent - *descent + *lineGap", они выражены в немасштабированных координатах, поэтому вы должны умножить на коэффициент масштабирования для данного размера

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetFontHMetrics(info := input_info; vertTypoAscender := input_vertTypoAscender; vertTypoDescender := input_vertTypoDescender; vertTypoLineGap := input_vertTypoLineGap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:780](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L780) · [stb_truetype.h:787](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L787)


<a id="method-capi_b7d3d3b0e0ccc2fa"></a>
## `stbtt_GetFontNameDefault`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `output_buffer` | `char *` | Параметр исходного C-объявления. |
| `output_buffer_len` | `size_t` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_GetFontNameDefault ( const stbtt_fontinfo * font , char * output_buffer , size_t output_buffer_len )
```

возвращает string (которая может быть byte double с обратным порядком byte, например, для Юникода) и помещает длину в byte в *length.

некоторые значения идентификаторов приведены ниже; подробнее см. спецификацию truetype:
https://developer.apple.com/fonts/TrueType-Reference-Manual/RM06/Chap6name.html
http://www.microsoft.com/typography/otspec/name.htm

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetFontNameDefault(font := input_font; output_buffer := input_output_buffer; output_buffer_len := input_output_buffer_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:1054](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1054) · [stb_truetype.h:1061](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1061)


<a id="method-capi_a7978dd191a94fd7"></a>
## `stbtt_GetFontNameString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `length` | `int *` | Параметр исходного C-объявления. |
| `platformID` | `int` | Параметр исходного C-объявления. |
| `encodingID` | `int` | Параметр исходного C-объявления. |
| `languageID` | `int` | Параметр исходного C-объявления. |
| `nameID` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF const char * stbtt_GetFontNameString ( const stbtt_fontinfo * font , int * length , int platformID , int encodingID , int languageID , int nameID )
```

возвращает 1/0 , идентична ли первая string, интерпретируемая как utf8, второй string, интерпретируемой как utf16 с прямым порядком байтов... полезно для string из следующей функции

**Native result:** `const char *`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetFontNameString(font := input_font; length := input_length; platformID := input_platformID; encodingID := input_encodingID; languageID := input_languageID; nameID := input_nameID)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:1050](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1050) · [stb_truetype.h:1053](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1053)


<a id="method-capi_a63cb12e8e481b00"></a>
## `stbtt_GetFontOffsetForIndex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const unsigned char *` | Параметр исходного C-объявления. |
| `index` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_GetFontOffsetForIndex ( const unsigned char * data , int index )
```

Эта function определит количество шрифтов в файле шрифтов. Файлы коллекции TrueType (.ttc) могут содержать несколько шрифтов, а файлы шрифтов TrueType (.ttf) содержат только один шрифт. Количество шрифтов можно использовать для индексации с помощью предыдущей function, где index находится в диапазоне от нуля до одного меньше, чем общее количество шрифтов. В случае возникновения ошибки возвращается -1.

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetFontOffsetForIndex(data := input_data; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:702](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L702) · [stb_truetype.h:708](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L708)


<a id="method-capi_a8c582c985c251ae"></a>
## `stbtt_GetFontUnderlineMetrics`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `position` | `int *` | Параметр исходного C-объявления. |
| `thickness` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_GetFontUnderlineMetrics ( const stbtt_fontinfo * info , int * position , int * thickness )
```

ограничивающая рамка вокруг всех возможных символов

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetFontUnderlineMetrics(info := input_info; position := input_position; thickness := input_thickness)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:797](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L797) · [stb_truetype.h:799](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L799)


<a id="method-capi_b0a4056c7052fe65"></a>
## `stbtt_GetFontVMetrics`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `ascent` | `int *` | Параметр исходного C-объявления. |
| `descent` | `int *` | Параметр исходного C-объявления. |
| `lineGap` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_GetFontVMetrics ( const stbtt_fontinfo * info , int * ascent , int * descent , int * lineGap )
```

вычисляет коэффициент масштабирования для создания шрифта, размер EM которого сопоставлен с высотой 'pixels'. Вероятно, это то, что вычисляют традиционные API, но я не уверен.

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetFontVMetrics(info := input_info; ascent := input_ascent; descent := input_descent; lineGap := input_lineGap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:775](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L775) · [stb_truetype.h:779](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L779)


<a id="method-capi_013af1b2b2453109"></a>
## `stbtt_GetFontVMetricsOS2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `typoAscent` | `int *` | Параметр исходного C-объявления. |
| `typoDescent` | `int *` | Параметр исходного C-объявления. |
| `typoLineGap` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_GetFontVMetricsOS2 ( const stbtt_fontinfo * info , int * typoAscent , int * typoDescent , int * typoLineGap )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetFontVMetricsOS2(info := input_info; typoAscent := input_typoAscent; typoDescent := input_typoDescent; typoLineGap := input_typoLineGap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:790](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L790)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa89d79d6f8641eb"></a>
## `stbtt_GetGlyphBitmap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `scale_x` | `float` | Параметр исходного C-объявления. |
| `scale_y` | `float` | Параметр исходного C-объявления. |
| `glyph` | `int` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |
| `xoff` | `int *` | Параметр исходного C-объявления. |
| `yoff` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF unsigned char * stbtt_GetGlyphBitmap ( const stbtt_fontinfo * info , float scale_x , float scale_y , int glyph , int * width , int * height , int * xoff , int * yoff )
```

то же, что stbtt_GetCodepointBitmapBox, но для персонажа можно указать субпиксельный сдвиг

Следующие function эквивалентны вышеуказанным function, но работают с index глифов вместо кодовых точек Unicode (для эффективности)

**Native result:** `unsigned char *`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetGlyphBitmap(info := input_info; scale_x := input_scale_x; scale_y := input_scale_y; glyph := input_glyph; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:926](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L926) · [stb_truetype.h:931](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L931)


<a id="method-capi_83c3387019b897ff"></a>
## `stbtt_GetGlyphBitmapBox`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `glyph` | `int` | Параметр исходного C-объявления. |
| `scale_x` | `float` | Параметр исходного C-объявления. |
| `scale_y` | `float` | Параметр исходного C-объявления. |
| `ix0` | `int *` | Параметр исходного C-объявления. |
| `iy0` | `int *` | Параметр исходного C-объявления. |
| `ix1` | `int *` | Параметр исходного C-объявления. |
| `iy1` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_GetGlyphBitmapBox ( const stbtt_fontinfo * font , int glyph , float scale_x , float scale_y , int * ix0 , int * iy0 , int * ix1 , int * iy1 )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetGlyphBitmapBox(font := input_font; glyph := input_glyph; scale_x := input_scale_x; scale_y := input_scale_y; ix0 := input_ix0; iy0 := input_iy0; ix1 := input_ix1; iy1 := input_iy1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:936](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L936)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b33d68b6dea4f41"></a>
## `stbtt_GetGlyphBitmapBoxSubpixel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `glyph` | `int` | Параметр исходного C-объявления. |
| `scale_x` | `float` | Параметр исходного C-объявления. |
| `scale_y` | `float` | Параметр исходного C-объявления. |
| `shift_x` | `float` | Параметр исходного C-объявления. |
| `shift_y` | `float` | Параметр исходного C-объявления. |
| `ix0` | `int *` | Параметр исходного C-объявления. |
| `iy0` | `int *` | Параметр исходного C-объявления. |
| `ix1` | `int *` | Параметр исходного C-объявления. |
| `iy1` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_GetGlyphBitmapBoxSubpixel ( const stbtt_fontinfo * font , int glyph , float scale_x , float scale_y , float shift_x , float shift_y , int * ix0 , int * iy0 , int * ix1 , int * iy1 )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetGlyphBitmapBoxSubpixel(font := input_font; glyph := input_glyph; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; ix0 := input_ix0; iy0 := input_iy0; ix1 := input_ix1; iy1 := input_iy1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:937](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L937)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e477a172496d271"></a>
## `stbtt_GetGlyphBitmapSubpixel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `scale_x` | `float` | Параметр исходного C-объявления. |
| `scale_y` | `float` | Параметр исходного C-объявления. |
| `shift_x` | `float` | Параметр исходного C-объявления. |
| `shift_y` | `float` | Параметр исходного C-объявления. |
| `glyph` | `int` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |
| `xoff` | `int *` | Параметр исходного C-объявления. |
| `yoff` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF unsigned char * stbtt_GetGlyphBitmapSubpixel ( const stbtt_fontinfo * info , float scale_x , float scale_y , float shift_x , float shift_y , int glyph , int * width , int * height , int * xoff , int * yoff )
```

**Native result:** `unsigned char *`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetGlyphBitmapSubpixel(info := input_info; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; glyph := input_glyph; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:932](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L932)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_92af9fea25f18ebb"></a>
## `stbtt_GetGlyphBox`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `glyph_index` | `int` | Параметр исходного C-объявления. |
| `x0` | `int *` | Параметр исходного C-объявления. |
| `y0` | `int *` | Параметр исходного C-объявления. |
| `x1` | `int *` | Параметр исходного C-объявления. |
| `y1` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_GetGlyphBox ( const stbtt_fontinfo * info , int glyph_index , int * x0 , int * y0 , int * x1 , int * y1 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetGlyphBox(info := input_info; glyph_index := input_glyph_index; x0 := input_x0; y0 := input_y0; x1 := input_x1; y1 := input_y1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:818](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L818)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_489d9036355a66ef"></a>
## `stbtt_GetGlyphHMetrics`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `glyph_index` | `int` | Параметр исходного C-объявления. |
| `advanceWidth` | `int *` | Параметр исходного C-объявления. |
| `leftSideBearing` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_GetGlyphHMetrics ( const stbtt_fontinfo * info , int glyph_index , int * advanceWidth , int * leftSideBearing )
```

Получает ограничивающую рамку видимой части глифа в немасштабированных координатах.

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetGlyphHMetrics(info := input_info; glyph_index := input_glyph_index; advanceWidth := input_advanceWidth; leftSideBearing := input_leftSideBearing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:813](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L813) · [stb_truetype.h:815](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L815)


<a id="method-capi_c72f68e197285ca7"></a>
## `stbtt_GetGlyphKernAdvance`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `glyph1` | `int` | Параметр исходного C-объявления. |
| `glyph2` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_GetGlyphKernAdvance ( const stbtt_fontinfo * info , int glyph1 , int glyph2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetGlyphKernAdvance(info := input_info; glyph1 := input_glyph1; glyph2 := input_glyph2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:817](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L817)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46c1e3194b691975"></a>
## `stbtt_GetGlyphSDF`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `scale` | `float` | Параметр исходного C-объявления. |
| `glyph` | `int` | Параметр исходного C-объявления. |
| `padding` | `int` | Параметр исходного C-объявления. |
| `onedge_value` | `unsigned char` | Параметр исходного C-объявления. |
| `pixel_dist_scale` | `float` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |
| `xoff` | `int *` | Параметр исходного C-объявления. |
| `yoff` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF unsigned char * stbtt_GetGlyphSDF ( const stbtt_fontinfo * info , float scale , int glyph , int padding , unsigned char onedge_value , float pixel_dist_scale , int * width , int * height , int * xoff , int * yoff )
```

освобождает растровое изображение SDF, расположенное ниже

**Native result:** `unsigned char *`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetGlyphSDF(info := input_info; scale := input_scale; glyph := input_glyph; padding := input_padding; onedge_value := input_onedge_value; pixel_dist_scale := input_pixel_dist_scale; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:963](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L963) · [stb_truetype.h:965](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L965)


<a id="method-capi_796693376c813002"></a>
## `stbtt_GetGlyphSVG`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `gl` | `int` | Параметр исходного C-объявления. |
| `svg` | `const char * *` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_GetGlyphSVG ( const stbtt_fontinfo * info , int gl , const char * * svg )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetGlyphSVG(info := input_info; gl := input_gl; svg := input_svg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:879](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L879)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a81821d53cfb931"></a>
## `stbtt_GetGlyphShape`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `glyph_index` | `int` | Параметр исходного C-объявления. |
| `vertices` | `stbtt_vertex * *` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_GetGlyphShape ( const stbtt_fontinfo * info , int glyph_index , stbtt_vertex * * vertices )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetGlyphShape(info := input_info; glyph_index := input_glyph_index; vertices := input_vertices)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:863](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L863)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_461d6ab56b748f98"></a>
## `stbtt_GetGlyphVMetrics`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `glyph_index` | `int` | Параметр исходного C-объявления. |
| `advanceHeight` | `int *` | Параметр исходного C-объявления. |
| `topSideBearing` | `int *` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_GetGlyphVMetrics ( const stbtt_fontinfo * info , int glyph_index , int * advanceHeight , int * topSideBearing )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetGlyphVMetrics(info := input_info; glyph_index := input_glyph_index; advanceHeight := input_advanceHeight; topSideBearing := input_topSideBearing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:816](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L816)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_005b33f77b8b2ad4"></a>
## `stbtt_GetKerningTable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `table` | `stbtt_kerningentry *` | Параметр исходного C-объявления. |
| `table_length` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_GetKerningTable ( const stbtt_fontinfo * info , stbtt_kerningentry * table , int table_length )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetKerningTable(info := input_info; table := input_table; table_length := input_table_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:829](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L829)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_188da48024c3241a"></a>
## `stbtt_GetKerningTableLength`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_GetKerningTableLength ( const stbtt_fontinfo * info )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetKerningTableLength(info := input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:828](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L828)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b0769f198608214"></a>
## `stbtt_GetNumberOfFonts`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_GetNumberOfFonts ( const unsigned char * data )
```

///////////////////////////////////////////////////////////////////////////

FONT LOADING

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetNumberOfFonts(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:695](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L695) · [stb_truetype.h:701](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L701)


<a id="method-capi_08a4515e10f25499"></a>
## `stbtt_GetPackedQuad`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `chardata` | `const stbtt_packedchar *` | Параметр исходного C-объявления. |
| `pw` | `int` | Параметр исходного C-объявления. |
| `ph` | `int` | Параметр исходного C-объявления. |
| `char_index` | `int` | Параметр исходного C-объявления. |
| `xpos` | `float *` | Параметр исходного C-объявления. |
| `ypos` | `float *` | Параметр исходного C-объявления. |
| `q` | `stbtt_aligned_quad *` | Параметр исходного C-объявления. |
| `align_to_integer` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_GetPackedQuad ( const stbtt_packedchar * chardata , int pw , int ph , int char_index , float * xpos , float * ypos , stbtt_aligned_quad * q , int align_to_integer )
```

Если пропустить != 0, это указывает stb_truetype пропустить любые кодовые точки, для которых нет соответствующего глифа. Если Skip=0, что является значением по умолчанию, то кодовые точки без глифа получают глиф "missing character" шрифта, который по соглашению обычно представляет собой пустое поле.

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetPackedQuad(chardata := input_chardata; pw := input_pw; ph := input_ph; char_index := input_char_index; xpos := input_xpos; ypos := input_ypos; q := input_q; align_to_integer := input_align_to_integer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:656](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L656) · [stb_truetype.h:661](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L661)


<a id="method-capi_e8233bff2977512d"></a>
## `stbtt_GetScaledFontVMetrics`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fontdata` | `const unsigned char *` | Параметр исходного C-объявления. |
| `index` | `int` | Параметр исходного C-объявления. |
| `size` | `float` | Параметр исходного C-объявления. |
| `ascent` | `float *` | Параметр исходного C-объявления. |
| `descent` | `float *` | Параметр исходного C-объявления. |
| `lineGap` | `float *` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_GetScaledFontVMetrics ( const unsigned char * fontdata , int index , float size , float * ascent , float * descent , float * lineGap )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_GetScaledFontVMetrics(fontdata := input_fontdata; index := input_index; size := input_size; ascent := input_ascent; descent := input_descent; lineGap := input_lineGap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:568](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L568)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_064eb1312e950004"></a>
## `stbtt_InitFont`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `data` | `const unsigned char *` | Параметр исходного C-объявления. |
| `offset` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_InitFont ( stbtt_fontinfo * info , const unsigned char * data , int offset )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_InitFont(info := input_info; data := input_data; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:737](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L737)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_734526c0ee35157a"></a>
## `stbtt_IsGlyphEmpty`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `glyph_index` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_IsGlyphEmpty ( const stbtt_fontinfo * info , int glyph_index )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_IsGlyphEmpty(info := input_info; glyph_index := input_glyph_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:859](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L859)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63faa20bd83e533c"></a>
## `stbtt_MakeCodepointBitmap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `output` | `unsigned char *` | Параметр исходного C-объявления. |
| `out_w` | `int` | Параметр исходного C-объявления. |
| `out_h` | `int` | Параметр исходного C-объявления. |
| `out_stride` | `int` | Параметр исходного C-объявления. |
| `scale_x` | `float` | Параметр исходного C-объявления. |
| `scale_y` | `float` | Параметр исходного C-объявления. |
| `codepoint` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_MakeCodepointBitmap ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , int codepoint )
```

то же, что stbtt_GetCodepointBitmap, но для персонажа можно указать субпиксельный сдвиг

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_MakeCodepointBitmap(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; codepoint := input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:901](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L901) · [stb_truetype.h:904](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L904)


<a id="method-capi_680ed38b98edbeed"></a>
## `stbtt_MakeCodepointBitmapSubpixel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `output` | `unsigned char *` | Параметр исходного C-объявления. |
| `out_w` | `int` | Параметр исходного C-объявления. |
| `out_h` | `int` | Параметр исходного C-объявления. |
| `out_stride` | `int` | Параметр исходного C-объявления. |
| `scale_x` | `float` | Параметр исходного C-объявления. |
| `scale_y` | `float` | Параметр исходного C-объявления. |
| `shift_x` | `float` | Параметр исходного C-объявления. |
| `shift_y` | `float` | Параметр исходного C-объявления. |
| `codepoint` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_MakeCodepointBitmapSubpixel ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , float shift_x , float shift_y , int codepoint )
```

то же самое, что stbtt_GetCodepointBitmap, но вы передаете в storage растровое изображение в виде 'output', с интервалом между строками 'out_stride' byte. растровое изображение обрезается до out_w/out_h bytes. Вызовите stbtt_GetCodepointBitmapBox, чтобы сначала получить информацию о ширине, высоте и расположении.

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_MakeCodepointBitmapSubpixel(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; codepoint := input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:905](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L905) · [stb_truetype.h:910](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L910)


<a id="method-capi_a0a81f19afa31936"></a>
## `stbtt_MakeCodepointBitmapSubpixelPrefilter`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `output` | `unsigned char *` | Параметр исходного C-объявления. |
| `out_w` | `int` | Параметр исходного C-объявления. |
| `out_h` | `int` | Параметр исходного C-объявления. |
| `out_stride` | `int` | Параметр исходного C-объявления. |
| `scale_x` | `float` | Параметр исходного C-объявления. |
| `scale_y` | `float` | Параметр исходного C-объявления. |
| `shift_x` | `float` | Параметр исходного C-объявления. |
| `shift_y` | `float` | Параметр исходного C-объявления. |
| `oversample_x` | `int` | Параметр исходного C-объявления. |
| `oversample_y` | `int` | Параметр исходного C-объявления. |
| `sub_x` | `float *` | Параметр исходного C-объявления. |
| `sub_y` | `float *` | Параметр исходного C-объявления. |
| `codepoint` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_MakeCodepointBitmapSubpixelPrefilter ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , float shift_x , float shift_y , int oversample_x , int oversample_y , float * sub_x , float * sub_y , int codepoint )
```

то же, что stbtt_MakeCodepointBitmap, но для персонажа можно указать субпиксельный сдвиг

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_MakeCodepointBitmapSubpixelPrefilter(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; oversample_x := input_oversample_x; oversample_y := input_oversample_y; sub_x := input_sub_x; sub_y := input_sub_y; codepoint := input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:911](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L911) · [stb_truetype.h:914](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L914)


<a id="method-capi_031a6f26cb84b557"></a>
## `stbtt_MakeGlyphBitmap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `output` | `unsigned char *` | Параметр исходного C-объявления. |
| `out_w` | `int` | Параметр исходного C-объявления. |
| `out_h` | `int` | Параметр исходного C-объявления. |
| `out_stride` | `int` | Параметр исходного C-объявления. |
| `scale_x` | `float` | Параметр исходного C-объявления. |
| `scale_y` | `float` | Параметр исходного C-объявления. |
| `glyph` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_MakeGlyphBitmap ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , int glyph )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_MakeGlyphBitmap(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; glyph := input_glyph)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:933](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L933)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a52be9f9ed95f5f4"></a>
## `stbtt_MakeGlyphBitmapSubpixel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `output` | `unsigned char *` | Параметр исходного C-объявления. |
| `out_w` | `int` | Параметр исходного C-объявления. |
| `out_h` | `int` | Параметр исходного C-объявления. |
| `out_stride` | `int` | Параметр исходного C-объявления. |
| `scale_x` | `float` | Параметр исходного C-объявления. |
| `scale_y` | `float` | Параметр исходного C-объявления. |
| `shift_x` | `float` | Параметр исходного C-объявления. |
| `shift_y` | `float` | Параметр исходного C-объявления. |
| `glyph` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_MakeGlyphBitmapSubpixel ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , float shift_x , float shift_y , int glyph )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_MakeGlyphBitmapSubpixel(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; glyph := input_glyph)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:934](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L934)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c082555542385f1f"></a>
## `stbtt_MakeGlyphBitmapSubpixelPrefilter`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `output` | `unsigned char *` | Параметр исходного C-объявления. |
| `out_w` | `int` | Параметр исходного C-объявления. |
| `out_h` | `int` | Параметр исходного C-объявления. |
| `out_stride` | `int` | Параметр исходного C-объявления. |
| `scale_x` | `float` | Параметр исходного C-объявления. |
| `scale_y` | `float` | Параметр исходного C-объявления. |
| `shift_x` | `float` | Параметр исходного C-объявления. |
| `shift_y` | `float` | Параметр исходного C-объявления. |
| `oversample_x` | `int` | Параметр исходного C-объявления. |
| `oversample_y` | `int` | Параметр исходного C-объявления. |
| `sub_x` | `float *` | Параметр исходного C-объявления. |
| `sub_y` | `float *` | Параметр исходного C-объявления. |
| `glyph` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_MakeGlyphBitmapSubpixelPrefilter ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , float shift_x , float shift_y , int oversample_x , int oversample_y , float * sub_x , float * sub_y , int glyph )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_MakeGlyphBitmapSubpixelPrefilter(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; oversample_x := input_oversample_x; oversample_y := input_oversample_y; sub_x := input_sub_x; sub_y := input_sub_y; glyph := input_glyph)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:935](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L935)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe01a7618666fb74"></a>
## `stbtt_PackBegin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Параметр исходного C-объявления. |
| `pixels` | `unsigned char *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `stride_in_bytes` | `int` | Параметр исходного C-объявления. |
| `padding` | `int` | Параметр исходного C-объявления. |
| `alloc_context` | `void *` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_PackBegin ( stbtt_pack_context * spc , unsigned char * pixels , int width , int height , int stride_in_bytes , int padding , void * alloc_context )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_PackBegin(spc := input_spc; pixels := input_pixels; width := input_width; height := input_height; stride_in_bytes := input_stride_in_bytes; padding := input_padding; alloc_context := input_alloc_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:592](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L592)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f5a045ed7289a027"></a>
## `stbtt_PackEnd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_PackEnd ( stbtt_pack_context * spc )
```

Инициализирует context упаковки, хранящийся в переданном stbtt_pack_context. Будущие вызовы, использующие этот context, будут упаковывать символы в переданное здесь растровое изображение: растровое изображение канала 1, имеющее ширину * высоту. stride_in_bytes — это расстояние от одной строки до другой (или 0, что означает, что они плотно прилегают друг к другу). "padding" — это величина заполнения между каждым символом (обычно вам нужен '1' для растровых изображений, которые вы будете использовать в качестве texture с билинейной фильтрацией).

Возвращает 0 в случае неудачи и 1 в случае успеха.

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_PackEnd(spc := input_spc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:593](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L593) · [stb_truetype.h:603](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L603)


<a id="method-capi_c040ced8deb7e132"></a>
## `stbtt_PackFontRange`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Параметр исходного C-объявления. |
| `fontdata` | `const unsigned char *` | Параметр исходного C-объявления. |
| `font_index` | `int` | Параметр исходного C-объявления. |
| `font_size` | `float` | Параметр исходного C-объявления. |
| `first_unicode_char_in_range` | `int` | Параметр исходного C-объявления. |
| `num_chars_in_range` | `int` | Параметр исходного C-объявления. |
| `chardata_for_range` | `stbtt_packedchar *` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_PackFontRange ( stbtt_pack_context * spc , const unsigned char * fontdata , int font_index , float font_size , int first_unicode_char_in_range , int num_chars_in_range , stbtt_packedchar * chardata_for_range )
```

Очищает context упаковки и освобождает всю memory.

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_PackFontRange(spc := input_spc; fontdata := input_fontdata; font_index := input_font_index; font_size := input_font_size; first_unicode_char_in_range := input_first_unicode_char_in_range; num_chars_in_range := input_num_chars_in_range; chardata_for_range := input_chardata_for_range)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:604](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L604) · [stb_truetype.h:608](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L608)


<a id="method-capi_953f8a6f064acbd9"></a>
## `stbtt_PackFontRanges`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Параметр исходного C-объявления. |
| `fontdata` | `const unsigned char *` | Параметр исходного C-объявления. |
| `font_index` | `int` | Параметр исходного C-объявления. |
| `ranges` | `stbtt_pack_range *` | Параметр исходного C-объявления. |
| `num_ranges` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_PackFontRanges ( stbtt_pack_context * spc , const unsigned char * fontdata , int font_index , stbtt_pack_range * ranges , int num_ranges )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_PackFontRanges(spc := input_spc; fontdata := input_fontdata; font_index := input_font_index; ranges := input_ranges; num_ranges := input_num_ranges)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:633](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L633)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f1aabfbcccd96c88"></a>
## `stbtt_PackFontRangesGatherRects`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Параметр исходного C-объявления. |
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `ranges` | `stbtt_pack_range *` | Параметр исходного C-объявления. |
| `num_ranges` | `int` | Параметр исходного C-объявления. |
| `rects` | `stbrp_rect *` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_PackFontRangesGatherRects ( stbtt_pack_context * spc , const stbtt_fontinfo * info , stbtt_pack_range * ranges , int num_ranges , stbrp_rect * rects )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_PackFontRangesGatherRects(spc := input_spc; info := input_info; ranges := input_ranges; num_ranges := input_num_ranges; rects := input_rects)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:667](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L667)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8280e185506b6a15"></a>
## `stbtt_PackFontRangesPackRects`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Параметр исходного C-объявления. |
| `rects` | `stbrp_rect *` | Параметр исходного C-объявления. |
| `num_rects` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_PackFontRangesPackRects ( stbtt_pack_context * spc , stbrp_rect * rects , int num_rects )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_PackFontRangesPackRects(spc := input_spc; rects := input_rects; num_rects := input_num_rects)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:668](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L668)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e594ce634eeed8a3"></a>
## `stbtt_PackFontRangesRenderIntoRects`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Параметр исходного C-объявления. |
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `ranges` | `stbtt_pack_range *` | Параметр исходного C-объявления. |
| `num_ranges` | `int` | Параметр исходного C-объявления. |
| `rects` | `stbrp_rect *` | Параметр исходного C-объявления. |

```c
STBTT_DEF int stbtt_PackFontRangesRenderIntoRects ( stbtt_pack_context * spc , const stbtt_fontinfo * info , stbtt_pack_range * ranges , int num_ranges , stbrp_rect * rects )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_PackFontRangesRenderIntoRects(spc := input_spc; info := input_info; ranges := input_ranges; num_ranges := input_num_ranges; rects := input_rects)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:669](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L669)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf3483946d7657a4"></a>
## `stbtt_PackSetOversampling`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Параметр исходного C-объявления. |
| `h_oversample` | `unsigned int` | Параметр исходного C-объявления. |
| `v_oversample` | `unsigned int` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_PackSetOversampling ( stbtt_pack_context * spc , unsigned int h_oversample , unsigned int v_oversample )
```

Создает растровые изображения символов из нескольких диапазонов символов, хранящихся в диапазонах. Обычно это создает более упакованное растровое изображение, чем несколько вызовов stbtt_PackFontRange. Обратите внимание, что вы можете вызывать это несколько раз в пределах одного PackBegin/PackEnd.

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_PackSetOversampling(spc := input_spc; h_oversample := input_h_oversample; v_oversample := input_v_oversample)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:634](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L634) · [stb_truetype.h:639](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L639)


<a id="method-capi_ee76426260126798"></a>
## `stbtt_PackSetSkipMissingCodepoints`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Параметр исходного C-объявления. |
| `skip` | `int` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_PackSetSkipMissingCodepoints ( stbtt_pack_context * spc , int skip )
```

Передискретизация шрифта повышает качество за счет более качественного позиционирования субпикселей и особенно ценна при меньших размерах текста.

Эта function устанавливает величину передискретизации для всех последующих вызовов stbtt_PackFontRange(s) или stbtt_PackFontRangesGatherRects для данного context пакета. Значение по умолчанию (без передискретизации) достигается с помощью h_oversample=1
 и v_oversample=1. . Общее количество необходимых пикселей h_oversample*v_oversample  больше, чем значение по умолчанию; например, передискретизация 2x2 требует в 4 раза больше памяти, чем 1x1. Для достижения наилучших результатов визуализируйте texture с передискретизацией с помощью билинейной фильтрации. Посмотрите файл readme в stb/tests/oversample для получения информации о шрифтах с избыточной выборкой.

Для использования с PackFontRangesGather и т. д. необходимо установить его перед вызовом PackFontRangesGatherRects.

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_PackSetSkipMissingCodepoints(spc := input_spc; skip := input_skip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:640](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L640) · [stb_truetype.h:655](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L655)


<a id="method-capi_fb7dd1bb3b3e8b53"></a>
## `stbtt_Rasterize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `stbtt__bitmap *` | Параметр исходного C-объявления. |
| `flatness_in_pixels` | `float` | Параметр исходного C-объявления. |
| `vertices` | `stbtt_vertex *` | Параметр исходного C-объявления. |
| `num_verts` | `int` | Параметр исходного C-объявления. |
| `scale_x` | `float` | Параметр исходного C-объявления. |
| `scale_y` | `float` | Параметр исходного C-объявления. |
| `shift_x` | `float` | Параметр исходного C-объявления. |
| `shift_y` | `float` | Параметр исходного C-объявления. |
| `x_off` | `int` | Параметр исходного C-объявления. |
| `y_off` | `int` | Параметр исходного C-объявления. |
| `invert` | `int` | Параметр исходного C-объявления. |
| `userdata` | `void *` | Параметр исходного C-объявления. |

```c
STBTT_DEF void stbtt_Rasterize ( stbtt__bitmap * result , float flatness_in_pixels , stbtt_vertex * vertices , int num_verts , float scale_x , float scale_y , float shift_x , float shift_y , int x_off , int y_off , int invert , void * userdata )
```

растрировать фигуру с помощью квадратичного Безье в растровое изображение

**Native result:** `void`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_Rasterize(result := input_result; flatness_in_pixels := input_flatness_in_pixels; vertices := input_vertices; num_verts := input_num_verts; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; x_off := input_x_off; y_off := input_y_off; invert := input_invert; userdata := input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:947](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L947) · [stb_truetype.h:948](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L948)


<a id="method-capi_24bd89dac92d4325"></a>
## `stbtt_ScaleForMappingEmToPixels`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `pixels` | `float` | Параметр исходного C-объявления. |

```c
STBTT_DEF float stbtt_ScaleForMappingEmToPixels ( const stbtt_fontinfo * info , float pixels )
```

вычисляет коэффициент масштабирования для создания шрифта шириной 'pixels'. Ширина измеряется как расстояние от левого подшипника до правого подшипника.

**Native result:** `float`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_ScaleForMappingEmToPixels(info := input_info; pixels := input_pixels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:771](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L771) · [stb_truetype.h:774](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L774)


<a id="method-capi_949ec7b55761d7bc"></a>
## `stbtt_ScaleForPixelHeight`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `pixels` | `float` | Параметр исходного C-объявления. |

```c
STBTT_DEF float stbtt_ScaleForPixelHeight ( const stbtt_fontinfo * info , float pixels )
```

Если вы собираетесь выполнить несколько операций над одним и тем же символом и хотите ускорить процесс, вызовите эту function с символом, который собираетесь обрабатывать, а затем используйте function на основе глифов вместо function на основе кодовых точек. Возвращает 0, если код символа не определен в шрифте.

///////////////////////////////////////////////////////////////////////////

CHARACTER PROPERTIES

**Native result:** `float`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_ScaleForPixelHeight(info := input_info; pixels := input_pixels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:750](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L750) · [stb_truetype.h:762](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L762)


<a id="method-capi_424663d9156b1df2"></a>
## `stbtt_ScaleForPixelWidth`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Параметр исходного C-объявления. |
| `pixels` | `float` | Параметр исходного C-объявления. |

```c
STBTT_DEF float stbtt_ScaleForPixelWidth ( const stbtt_fontinfo * info , float pixels )
```

вычисляет коэффициент масштабирования для создания шрифта, высота "height" которого равна 'pixels'. Высота измеряется как расстояние от самого высокого верха до самого нижнего спускового устройства; другими словами, это эквивалентно вызову stbtt_GetFontVMetrics и вычислению: масштаб = пикселей / (подъем - спуск), поэтому, если вы предпочитаете измерять высоту только по подъему, используйте аналогичный расчет.

**Native result:** `float`.

**Форма вызова:**

```lm2
text\font\stb\stbtt_ScaleForPixelWidth(info := input_info; pixels := input_pixels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_truetype.h:763](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L763) · [stb_truetype.h:770](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L770)


<a id="method-capi_cb83e165e06122e7"></a>
## `stbvox_get_bounds`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Параметр исходного C-объявления. |
| `bounds` | `float [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
STBVXDEC void stbvox_get_bounds ( stbvox_mesh_maker * mm , float bounds [ 2 ] [ 3 ] )
```

Устанавливает глобальные координаты для этого фрагмента, например, (0,0,0) относительные координаты будут в (x,y,z) в глобальных координатах.

**Native result:** `STBVXDEC void`.

**Форма вызова:**

```lm2
image\stb\stbvox_get_bounds(mm := input_mm; bounds := input_bounds)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_voxel_render.h:481](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L481) · [stb_voxel_render.h:484](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L484)


<a id="method-capi_c23a3aa620f90f15"></a>
## `stbvox_get_buffer_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Параметр исходного C-объявления. |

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

**Native result:** `STBVXDEC int`.

**Форма вызова:**

```lm2
image\stb\stbvox_get_buffer_count(mm := input_mm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_voxel_render.h:364](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L364) · [stb_voxel_render.h:388](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L388)


<a id="method-capi_cad5b81aac518059"></a>
## `stbvox_get_buffer_size_per_quad`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Параметр исходного C-объявления. |
| `slot` | `int` | Параметр исходного C-объявления. |

```c
STBVXDEC int stbvox_get_buffer_size_per_quad ( stbvox_mesh_maker * mm , int slot )
```

Возвращает количество buffer, необходимых для каждой сетки, как описано выше.

**Native result:** `STBVXDEC int`.

**Форма вызова:**

```lm2
image\stb\stbvox_get_buffer_size_per_quad(mm := input_mm; slot := input_slot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_voxel_render.h:389](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L389) · [stb_voxel_render.h:391](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L391)


<a id="method-capi_9323da8a4d91dc5f"></a>
## `stbvox_get_fragment_shader`

### Аргументы

Без аргументов.

```c
STBVXDEC char * stbvox_get_fragment_shader ( void )
```

Возвращает вершинный shader (в настоящее время только для GLSL).

**Native result:** `STBVXDEC char *`.

**Форма вызова:**

```lm2
image\stb\stbvox_get_fragment_shader()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [stb_voxel_render.h:517](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L517) · [stb_voxel_render.h:519](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L519)


<a id="method-capi_6e1739c7604a1c10"></a>
## `stbvox_get_fragment_shader_alpha_only`

### Аргументы

Без аргументов.

```c
STBVXDEC char * stbvox_get_fragment_shader_alpha_only ( void )
```

Возвращает фрагментный shader (в настоящее время только для GLSL). Вы можете переопределить расчеты освещения и запотевания, добавив данные в конец этих расчетов; дополнительную информацию см. в документации #define.

**Native result:** `STBVXDEC char *`.

**Форма вызова:**

```lm2
image\stb\stbvox_get_fragment_shader_alpha_only()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [stb_voxel_render.h:520](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L520) · [stb_voxel_render.h:525](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L525)


<a id="method-capi_47a5add2bf4f4318"></a>
## `stbvox_get_input_description`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Параметр исходного C-объявления. |

```c
STBVXDEC stbvox_input_description * stbvox_get_input_description ( stbvox_mesh_maker * mm )
```

Выбирает, в какую сетку будет выводить сетка (см. предыдущую function), если на входе не указан селектор для каждого воксела. (Сомневаюсь, что это полезно, но на всякий случай это здесь.)

**Native result:** `STBVXDEC stbvox_input_description *`.

**Форма вызова:**

```lm2
image\stb\stbvox_get_input_description(mm := input_mm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_voxel_render.h:398](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L398) · [stb_voxel_render.h:402](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L402)


<a id="method-capi_894c56fd76f583d9"></a>
## `stbvox_get_quad_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Параметр исходного C-объявления. |
| `mesh` | `int` | Параметр исходного C-объявления. |

```c
STBVXDEC int stbvox_get_quad_count ( stbvox_mesh_maker * mm , int mesh )
```

Вызовите эту function, чтобы создать данные сетки для текущего настроенного набора входных данных. Это добавляется к текущему настроенному output buffer сетки. В случае успеха возвращает 1. Если в buffer недостаточно места, он выводит столько, сколько может, и возвращает 0; вам необходимо переключить output buffer (либо вызвав stbvox_set_buffer для установки новых buffer, либо скопировав данные и вызвав stbvox_reset_buffers), а затем снова вызвать эту function, не меняя никаких входных parameter.

Обратите внимание, что эта function добавляет; вы можете вызывать его несколько раз, чтобы построить единую сетку. Например, Caveview использует фрагменты размером 32x32x255, но строит для него сетку, обрабатывая 32x32x16 за раз (это быстрее, поскольку повторно использует одни и те же input buffer 34x34x18 вместо input buffer 34x34x257).

Как только вы закончите создание сетки в заданном buffer, рассмотрите следующие function:

**Native result:** `STBVXDEC int`.

**Форма вызова:**

```lm2
image\stb\stbvox_get_quad_count(mm := input_mm; mesh := input_mesh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_voxel_render.h:447](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L447) · [stb_voxel_render.h:464](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L464)


<a id="method-capi_33173954bd4faaad"></a>
## `stbvox_get_transform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Параметр исходного C-объявления. |
| `transform` | `float [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
STBVXDEC void stbvox_get_transform ( stbvox_mesh_maker * mm , float transform [ 3 ] [ 3 ] )
```

Возвращает границы сетки в глобальных координатах. Используйте это, например. усеченная пирамида, отбраковывающая сетку. @BUG: здесь просто используются значения из stbvox_set_input_range(), поэтому, если вы строите путем добавления нескольких значений, это будет неправильно, и вам нужно установить stbvox_set_input_range() в полный размер. Однако когда-нибудь это переключится на отслеживание фактических границ *меша*.

**Native result:** `STBVXDEC void`.

**Форма вызова:**

```lm2
image\stb\stbvox_get_transform(mm := input_mm; transform := input_transform)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_voxel_render.h:485](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L485) · [stb_voxel_render.h:492](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L492)


<a id="method-capi_4e6ed1e86da81520"></a>
## `stbvox_get_uniform_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `info` | `stbvox_uniform_info *` | Параметр исходного C-объявления. |
| `uniform` | `int` | Параметр исходного C-объявления. |

```c
STBVXDEC int stbvox_get_uniform_info ( stbvox_uniform_info * info , int uniform )
```

**Native result:** `STBVXDEC int`.

**Форма вызова:**

```lm2
image\stb\stbvox_get_uniform_info(info := input_info; uniform := input_uniform)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_voxel_render.h:532](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L532)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f74867018c1588ee"></a>
## `stbvox_get_vertex_shader`

### Аргументы

Без аргументов.

```c
STBVXDEC char * stbvox_get_vertex_shader ( void )
```

Вызовите эту function, если вы закончили работу с текущим output buffer, но хотите использовать его повторно (например, вы закончили добавление с помощью stbvox_make_mesh и скопировали данные в графический API, поэтому можете повторно использовать buffer).

///////////////////////////////////////////////////////////////////////////

RENDERING

**Native result:** `STBVXDEC char *`.

**Форма вызова:**

```lm2
image\stb\stbvox_get_vertex_shader()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [stb_voxel_render.h:506](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L506) · [stb_voxel_render.h:516](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L516)


<a id="method-capi_96928e739589ca31"></a>
## `stbvox_init_mesh_maker`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Параметр исходного C-объявления. |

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

**Native result:** `STBVXDEC void`.

**Форма вызова:**

```lm2
image\stb\stbvox_init_mesh_maker(mm := input_mm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_voxel_render.h:247](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L247) · [stb_voxel_render.h:358](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L358)


<a id="method-capi_48c07bffc0480c33"></a>
## `stbvox_make_mesh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Параметр исходного C-объявления. |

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

**Native result:** `STBVXDEC int`.

**Форма вызова:**

```lm2
image\stb\stbvox_make_mesh(mm := input_mm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_voxel_render.h:416](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L416) · [stb_voxel_render.h:446](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L446)


<a id="method-capi_352cb68408eab05c"></a>
## `stbvox_reset_buffers`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Параметр исходного C-объявления. |

```c
STBVXDEC void stbvox_reset_buffers ( stbvox_mesh_maker * mm )
```

Возвращает данные 'transform' для форм shader. Ваша задача — установить это значение в shader перед рисованием сетки. Это единственная униформа, которую необходимо менять для каждой сетки. Обратите внимание, что это не матрица 3x3, а скорее масштаб для декодирования чисел с фиксированной запятой как чисел с плавающей запятой, преобразования относительно глобального пространства и специального перевода для генерации координат texture, который позволяет избежать проблем с точностью с плавающей запятой. @ TODO: в настоящее время мы добавляем глобальный перевод к vertex, а не умножаем на вид модели, но это означает, что если местоположение камеры и vertex находятся далеко от начала координат, мы теряем точность. Чтобы избежать этого, необходимо создать специальное представление модели с вычетом перевода (или его части).

**Native result:** `STBVXDEC void`.

**Форма вызова:**

```lm2
image\stb\stbvox_reset_buffers(mm := input_mm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_voxel_render.h:493](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L493) · [stb_voxel_render.h:505](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L505)


<a id="method-capi_1ff5891f545ded51"></a>
## `stbvox_set_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Параметр исходного C-объявления. |
| `mesh` | `int` | Параметр исходного C-объявления. |
| `slot` | `int` | Параметр исходного C-объявления. |
| `buffer` | `void *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
STBVXDEC void stbvox_set_buffer ( stbvox_mesh_maker * mm , int mesh , int slot , void * buffer , size_t len )
```

Вызовите эту function, чтобы инициализировать контекстную structure создателя сетки, используемую для построения сеток. У вас должен быть один context для каждого thread, создающего сетки.

**Native result:** `STBVXDEC void`.

**Форма вызова:**

```lm2
image\stb\stbvox_set_buffer(mm := input_mm; mesh := input_mesh; slot := input_slot; buffer := input_buffer; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_voxel_render.h:359](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L359) · [stb_voxel_render.h:363](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L363)


<a id="method-capi_e807f3f0c7e7629b"></a>
## `stbvox_set_default_mesh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Параметр исходного C-объявления. |
| `mesh` | `int` | Параметр исходного C-объявления. |

```c
STBVXDEC void stbvox_set_default_mesh ( stbvox_mesh_maker * mm , int mesh )
```

Возвращает, какая часть заданного buffer будет использована для каждого квадрата. Это позволяет вам выбирать правильные относительные размеры для каждого buffer, хотя значения фиксированы в зависимости от конфигурации, выбранной вами во время компиляции, а подробности описаны в stbvox_set_buffer.

**Native result:** `STBVXDEC void`.

**Форма вызова:**

```lm2
image\stb\stbvox_set_default_mesh(mm := input_mm; mesh := input_mesh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_voxel_render.h:392](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L392) · [stb_voxel_render.h:397](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L397)


<a id="method-capi_8bb6498540afc200"></a>
## `stbvox_set_input_range`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Параметр исходного C-объявления. |
| `x0` | `int` | Параметр исходного C-объявления. |
| `y0` | `int` | Параметр исходного C-объявления. |
| `z0` | `int` | Параметр исходного C-объявления. |
| `x1` | `int` | Параметр исходного C-объявления. |
| `y1` | `int` | Параметр исходного C-объявления. |
| `z1` | `int` | Параметр исходного C-объявления. |

```c
STBVXDEC void stbvox_set_input_range ( stbvox_mesh_maker * mm , int x0 , int y0 , int z0 , int x1 , int y1 , int z1 )
```

Это устанавливает stride между последовательными элементами 3D-array в stbvox_input_description. Значения Z всегда сохраняются последовательно. (Предпочтительная система координат для stbvox — X вправо, Y вперед, Z вверх.)

**Native result:** `STBVXDEC void`.

**Форма вызова:**

```lm2
image\stb\stbvox_set_input_range(mm := input_mm; x0 := input_x0; y0 := input_y0; z0 := input_z0; x1 := input_x1; y1 := input_y1; z1 := input_z1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_voxel_render.h:411](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L411) · [stb_voxel_render.h:415](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L415)


<a id="method-capi_5f1ff31e3abe52cd"></a>
## `stbvox_set_input_stride`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Параметр исходного C-объявления. |
| `x_stride_in_elements` | `int` | Параметр исходного C-объявления. |
| `y_stride_in_elements` | `int` | Параметр исходного C-объявления. |

```c
STBVXDEC void stbvox_set_input_stride ( stbvox_mesh_maker * mm , int x_stride_in_elements , int y_stride_in_elements )
```

Этот вызов function возвращает pointer на часть stbvox_input_description stbvox_mesh_maker (которую в противном случае следует рассматривать как непрозрачную). Вы обнуляете эту structure, затем заполняете соответствующие pointer на данные, описывающие ваш воксельный object/мир.

Дополнительную документацию смотрите в описании stbvox_input_description ниже.

**Native result:** `STBVXDEC void`.

**Форма вызова:**

```lm2
image\stb\stbvox_set_input_stride(mm := input_mm; x_stride_in_elements := input_x_stride_in_elements; y_stride_in_elements := input_y_stride_in_elements)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_voxel_render.h:403](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L403) · [stb_voxel_render.h:410](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L410)


<a id="method-capi_7a680001d3816fa5"></a>
## `stbvox_set_mesh_coordinates`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `z` | `int` | Параметр исходного C-объявления. |

```c
STBVXDEC void stbvox_set_mesh_coordinates ( stbvox_mesh_maker * mm , int x , int y , int z )
```

Возвращает количество квадратов в сетке, сгенерированной в данный момент, в мм. Это сумма всех последовательных запусков stbvox_make_mesh, добавляющихся в один и тот же buffer. 'mesh' различает несколько пользовательских сеток, доступных через 'selector' или stbvox_set_default_mesh.

Обычно вы используете эту function, когда закончили построение сетки и хотите записать, как ее рисовать.

Обратите внимание, что index buffer нет; данные, хранящиеся в buffer, должны отображаться в виде четырехугольников (например, с помощью GL_QUAD); Если ваш API не поддерживает четырехугольники, вы можете создать один index buffer, достаточно большой, чтобы отрисовать самый большой vertex buffer, и повторно использовать его для каждого рендеринга.
(Обратите внимание, что если вы используете битовые index 32, вы будете использовать 24 byte пропускной способности на квадрат, что больше, чем byte 20 для данных сетки vertex/граней.)

**Native result:** `STBVXDEC void`.

**Форма вызова:**

```lm2
image\stb\stbvox_set_mesh_coordinates(mm := input_mm; x := input_x; y := input_y; z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_voxel_render.h:465](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L465) · [stb_voxel_render.h:480](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L480)


<a id="method-capi_106a58ff7d7712fd"></a>
## `strkey`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
char * strkey ( int n )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
image\stb\strkey(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stb_ds.h:1672](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L1672)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
