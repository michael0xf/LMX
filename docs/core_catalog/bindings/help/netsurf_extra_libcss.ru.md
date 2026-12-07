# netsurf_extra:libcss — справка по методам

Закреплённая версия исходников: `0.9.2`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_315cb96c839b6e83"></a>
## `css_add_fixed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `const css_fixed` | Параметр исходного C-объявления. |
| `y` | `const css_fixed` | Параметр исходного C-объявления. |

```c
static inline css_fixed css_add_fixed ( const css_fixed x , const css_fixed y )
```

**Native result:** `css_fixed`.

**Форма вызова:**

```lm2
document\css\libcss\css_add_fixed(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fpmath.h:29](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9b9ba8bac8023fa"></a>
## `css_computed_align_content`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_align_content ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_align_content(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:496](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L496)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8fde3542ff7b2c5"></a>
## `css_computed_align_items`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_align_items ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_align_items(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:499](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L499)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6be7d348fd6cbec"></a>
## `css_computed_align_self`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_align_self ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_align_self(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:502](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L502)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff8701bf1d5f9499"></a>
## `css_computed_background_attachment`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_background_attachment ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_background_attachment(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:262](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L262)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f8197c9547d4fe0"></a>
## `css_computed_background_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `color` | `css_color *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_background_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_background_color(style := input_style; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:238](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L238)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d46a1f8f2615577"></a>
## `css_computed_background_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `url` | `lwc_string * *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_background_image ( const css_computed_style * style , lwc_string * * url )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_background_image(style := input_style; url := input_url)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:179](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L179)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c042d9d479727f9"></a>
## `css_computed_background_position`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `hlength` | `css_fixed *` | Параметр исходного C-объявления. |
| `hunit` | `css_unit *` | Параметр исходного C-объявления. |
| `vlength` | `css_fixed *` | Параметр исходного C-объявления. |
| `vunit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_background_position ( const css_computed_style * style , css_fixed * hlength , css_unit * hunit , css_fixed * vlength , css_unit * vunit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_background_position(style := input_style; hlength := input_hlength; hunit := input_hunit; vlength := input_vlength; vunit := input_vunit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:380](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L380)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6f14260b77dd80e3"></a>
## `css_computed_background_repeat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_background_repeat ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_background_repeat(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:327](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L327)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b268fa4c85a36298"></a>
## `css_computed_border_bottom_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `color` | `css_color *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_border_bottom_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_border_bottom_color(style := input_style; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:219](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L219)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff7c95481ed2e994"></a>
## `css_computed_border_bottom_style`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_border_bottom_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_border_bottom_style(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:449](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L449)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3d86e28379dbba51"></a>
## `css_computed_border_bottom_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_border_bottom_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_border_bottom_width(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:171](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L171)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f1ab169b2c491612"></a>
## `css_computed_border_collapse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_border_collapse ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_border_collapse(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:265](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L265)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bd9814eeea6c655a"></a>
## `css_computed_border_left_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `color` | `css_color *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_border_left_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_border_left_color(style := input_style; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:223](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L223)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c4b48a30bf906b8"></a>
## `css_computed_border_left_style`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_border_left_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_border_left_style(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:452](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L452)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7686248e1008f84b"></a>
## `css_computed_border_left_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_border_left_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_border_left_width(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:175](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L175)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3de720b500d46295"></a>
## `css_computed_border_right_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `color` | `css_color *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_border_right_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_border_right_color(style := input_style; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:215](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L215)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e5a624529e0d35da"></a>
## `css_computed_border_right_style`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_border_right_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_border_right_style(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:446](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L446)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_87179eb7351cd6b1"></a>
## `css_computed_border_right_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_border_right_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_border_right_width(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:167](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L167)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8614575738748f5b"></a>
## `css_computed_border_spacing`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `hlength` | `css_fixed *` | Параметр исходного C-объявления. |
| `hunit` | `css_unit *` | Параметр исходного C-объявления. |
| `vlength` | `css_fixed *` | Параметр исходного C-объявления. |
| `vunit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_border_spacing ( const css_computed_style * style , css_fixed * hlength , css_unit * hunit , css_fixed * vlength , css_unit * vunit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_border_spacing(style := input_style; hlength := input_hlength; hunit := input_hunit; vlength := input_vlength; vunit := input_vunit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:126](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_907c27bafcd5e22a"></a>
## `css_computed_border_top_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `color` | `css_color *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_border_top_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_border_top_color(style := input_style; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:211](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L211)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb978c63ada390a3"></a>
## `css_computed_border_top_style`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_border_top_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_border_top_style(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:443](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L443)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d9c0a2fd9a8f56e2"></a>
## `css_computed_border_top_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_border_top_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_border_top_width(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:163](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L163)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b8122c60dbd7531"></a>
## `css_computed_bottom`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_bottom(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:203](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L203)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ba6ba5a12f344b9"></a>
## `css_computed_box_sizing`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_box_sizing ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_box_sizing(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:227](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L227)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_939a37f458ac393b"></a>
## `css_computed_break_after`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_break_after ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_break_after(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:385](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L385)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e3a8cdddc8394cea"></a>
## `css_computed_break_before`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_break_before ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_break_before(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:388](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L388)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b7198fe807ac25b6"></a>
## `css_computed_break_inside`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_break_inside ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_break_inside(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:391](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L391)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2626f68cec4561a0"></a>
## `css_computed_caption_side`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_caption_side ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_caption_side(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:268](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L268)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bcdcad5b71b006f5"></a>
## `css_computed_clear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_clear ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_clear(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:330](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L330)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_45910c35c48ad55a"></a>
## `css_computed_clip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `rect` | `css_computed_clip_rect *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_clip ( const css_computed_style * style , css_computed_clip_rect * rect )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_clip(style := input_style; rect := input_rect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:147](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_077db7f2875e6d82"></a>
## `css_computed_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `color` | `css_color *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_color(style := input_style; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:183](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L183)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_555951df40efa7cf"></a>
## `css_computed_column_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `column_count` | `int32_t *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_column_count ( const css_computed_style * style , int32_t * column_count )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_column_count(style := input_style; column_count := input_column_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:394](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L394)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7925b92ceb40ab97"></a>
## `css_computed_column_fill`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_column_fill ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_column_fill(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:398](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L398)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39044cf8c064c97d"></a>
## `css_computed_column_gap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_column_gap ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_column_gap(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:401](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L401)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_37b6a1339cb0672d"></a>
## `css_computed_column_rule_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `color` | `css_color *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_column_rule_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_column_rule_color(style := input_style; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:405](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L405)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf069582bf9726bf"></a>
## `css_computed_column_rule_style`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_column_rule_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_column_rule_style(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:409](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L409)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51bbe120cad17832"></a>
## `css_computed_column_rule_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_column_rule_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_column_rule_width(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:412](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L412)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_929e9fa2233bf63e"></a>
## `css_computed_column_span`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_column_span ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_column_span(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:416](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L416)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bd4f832aa4197d4c"></a>
## `css_computed_column_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_column_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_column_width(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:419](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L419)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a11fe91bde69df2b"></a>
## `css_computed_content`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `content` | `const css_computed_content_item * *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_content ( const css_computed_style * style , const css_computed_content_item * * content )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_content(style := input_style; content := input_content)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:151](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3949bd2169abdc6a"></a>
## `css_computed_counter_increment`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `counters` | `const css_computed_counter * *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_counter_increment ( const css_computed_style * style , const css_computed_counter * * counters )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_counter_increment(style := input_style; counters := input_counters)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:135](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e473c445e6b32615"></a>
## `css_computed_counter_reset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `counters` | `const css_computed_counter * *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_counter_reset ( const css_computed_style * style , const css_computed_counter * * counters )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_counter_reset(style := input_style; counters := input_counters)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:139](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1555b9cfa5e0d0bc"></a>
## `css_computed_cursor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `urls` | `lwc_string * * *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_cursor ( const css_computed_style * style , lwc_string * * * urls )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_cursor(style := input_style; urls := input_urls)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:143](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L143)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0c2dc39f3745dc3"></a>
## `css_computed_direction`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_direction ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_direction(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:271](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L271)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2e12e301a92e3fd"></a>
## `css_computed_display`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `root` | `bool` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_display ( const css_computed_style * style , bool root )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_display(style := input_style; root := input_root)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:427](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L427)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d28df76be62e36d"></a>
## `css_computed_display_static`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_display_static ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_display_static(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:430](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L430)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4efa8165fab9328"></a>
## `css_computed_empty_cells`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_empty_cells ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_empty_cells(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:307](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L307)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_706627dc2811a6e4"></a>
## `css_computed_fill_opacity`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `fill_opacity` | `css_fixed *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_fill_opacity ( const css_computed_style * style , css_fixed * fill_opacity )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_fill_opacity(style := input_style; fill_opacity := input_fill_opacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:362](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L362)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a51c432d9732be4"></a>
## `css_computed_flex_basis`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_flex_basis ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_flex_basis(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:505](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L505)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec9c11a060b2f9f7"></a>
## `css_computed_flex_direction`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_flex_direction ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_flex_direction(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:510](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L510)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6b451636e7a028d7"></a>
## `css_computed_flex_grow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `number` | `css_fixed *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_flex_grow ( const css_computed_style * style , css_fixed * number )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_flex_grow(style := input_style; number := input_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:513](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L513)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d88d157253acfde2"></a>
## `css_computed_flex_shrink`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `number` | `css_fixed *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_flex_shrink ( const css_computed_style * style , css_fixed * number )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_flex_shrink(style := input_style; number := input_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:517](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L517)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_180e044cf9db5661"></a>
## `css_computed_flex_wrap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_flex_wrap ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_flex_wrap(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:521](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L521)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f2045241c1ad7c0"></a>
## `css_computed_float`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_float ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_float(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:310](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L310)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8fbe70a866e2a503"></a>
## `css_computed_font_family`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `names` | `lwc_string * * *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_font_family ( const css_computed_style * style , lwc_string * * * names )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_font_family(style := input_style; names := input_names)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:439](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L439)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e0ecc82770deb999"></a>
## `css_computed_font_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_font_size ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_font_size(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:159](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L159)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d5f03bac5f2ed943"></a>
## `css_computed_font_style`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_font_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_font_style(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:316](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L316)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ed42d0741c6d2334"></a>
## `css_computed_font_variant`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_font_variant ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_font_variant(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:433](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L433)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cfd99f8008d17782"></a>
## `css_computed_font_weight`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_font_weight ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_font_weight(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:455](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L455)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e25444f6455746ef"></a>
## `css_computed_format_list_style`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | [in] Вычисленный стиль, используемый для форматирования. |
| `value` | `int` | [in] Значение для форматирования. |
| `buffer` | `char *` | [out] buffer для получения форматированного результата. |
| `buffer_length` | `size_t` | [in] Длина buffer |
| `format_length` | `size_t *` | [out] Полная длина форматированного результата, которая может превышать buffer_length, и в этом случае данные buffer не будут полными. |

```c
css_error css_computed_format_list_style ( const css_computed_style * style , int value , char * buffer , size_t buffer_length , size_t * format_length )
```

Форматирование значения в текстовую string, управляемую стилем списка.

экспортированный интерфейс, определенный в select.h

**Результат:** CSS_OK об успехе и buffer и format_length обновлены.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_format_list_style(style := input_style; value := input_value; buffer := input_buffer; buffer_length := input_buffer_length; format_length := input_format_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [format_list_style.c:1191](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/format_list_style.c#L1191) · [computed.h:92](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L92) · [computed.h:104](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L104)


<a id="method-capi_2d601333ca5cdb21"></a>
## `css_computed_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_height(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:230](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L230)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b34dc0eb3875bba6"></a>
## `css_computed_justify_content`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_justify_content ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_justify_content(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:524](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L524)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e15381201183947"></a>
## `css_computed_left`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_left(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:207](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L207)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_978188605ba42988"></a>
## `css_computed_letter_spacing`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_letter_spacing ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**************************************************************************** Средства доступа к свойствам * *************************************************************************

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_letter_spacing(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.c:334](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L334) · [computed.h:111](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L111) · [computed.h:115](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L115)


<a id="method-capi_d4c1d50bbda43084"></a>
## `css_computed_line_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_line_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_line_height(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:234](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L234)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b19aecef074f4ec"></a>
## `css_computed_list_style_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `url` | `lwc_string * *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_list_style_image ( const css_computed_style * style , lwc_string * * url )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_list_style_image(style := input_style; url := input_url)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:187](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L187)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3feeb693ea11d685"></a>
## `css_computed_list_style_position`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_list_style_position ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_list_style_position(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:473](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L473)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5acda1e1e09c6338"></a>
## `css_computed_list_style_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_list_style_type ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_list_style_type(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:458](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L458)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d850f76876251c6f"></a>
## `css_computed_margin_bottom`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_margin_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_margin_bottom(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:254](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L254)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11bf1fa480f71350"></a>
## `css_computed_margin_left`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_margin_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_margin_left(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:258](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L258)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_427ee470c36d7a2b"></a>
## `css_computed_margin_right`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_margin_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_margin_right(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:250](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L250)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d80a55932e4195f6"></a>
## `css_computed_margin_top`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_margin_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_margin_top(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:246](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L246)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_251e5b2d31c3aa2d"></a>
## `css_computed_max_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_max_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_max_height(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:274](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L274)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21467ef9da445572"></a>
## `css_computed_max_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_max_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_max_width(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:278](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L278)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_86b67ba2c7176de2"></a>
## `css_computed_min_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_min_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_min_height(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:319](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L319)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56d680a3572bfb45"></a>
## `css_computed_min_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_min_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_min_width(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:323](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L323)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73b45efb3af53c48"></a>
## `css_computed_opacity`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `opacity` | `css_fixed *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_opacity ( const css_computed_style * style , css_fixed * opacity )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_opacity(style := input_style; opacity := input_opacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:358](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L358)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2149a281cbf7803f"></a>
## `css_computed_order`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `order` | `int32_t *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_order ( const css_computed_style * style , int32_t * order )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_order(style := input_style; order := input_order)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:527](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L527)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d524ffb05f9a8af6"></a>
## `css_computed_orphans`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `orphans` | `int32_t *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_orphans ( const css_computed_style * style , int32_t * orphans )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_orphans(style := input_style; orphans := input_orphans)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:488](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L488)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03bd466568cbad08"></a>
## `css_computed_outline_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `color` | `css_color *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_outline_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_outline_color(style := input_style; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:119](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4337afff33c482a"></a>
## `css_computed_outline_style`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_outline_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_outline_style(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:461](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L461)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51fa364151477df3"></a>
## `css_computed_outline_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_outline_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_outline_width(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:122](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14a1395eb7095fc1"></a>
## `css_computed_overflow_x`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_overflow_x ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_overflow_x(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:349](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L349)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d00ac3da1001fdf"></a>
## `css_computed_overflow_y`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_overflow_y ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_overflow_y(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:352](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L352)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea28883186608fb6"></a>
## `css_computed_padding_bottom`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_padding_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_padding_bottom(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:341](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L341)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_157eff0bf3c8a666"></a>
## `css_computed_padding_left`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_padding_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_padding_left(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:345](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L345)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a47d359787ba5b78"></a>
## `css_computed_padding_right`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_padding_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_padding_right(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:337](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L337)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5b0c98a5cfe15718"></a>
## `css_computed_padding_top`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_padding_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_padding_top(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:333](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L333)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e373f21ebf9cd16c"></a>
## `css_computed_page_break_after`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_page_break_after ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_page_break_after(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:479](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L479)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_daecb92acb9cc04b"></a>
## `css_computed_page_break_before`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_page_break_before ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_page_break_before(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:482](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L482)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_85d1ac9ba3169d73"></a>
## `css_computed_page_break_inside`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_page_break_inside ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_page_break_inside(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:485](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L485)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3608aea2c7af298e"></a>
## `css_computed_position`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_position ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_position(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:355](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L355)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_168e069844c55cc9"></a>
## `css_computed_quotes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `quotes` | `lwc_string * * *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_quotes ( const css_computed_style * style , lwc_string * * * quotes )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_quotes(style := input_style; quotes := input_quotes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:191](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L191)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d0092a1c6adbca3"></a>
## `css_computed_right`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_right(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:199](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L199)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_77daa26727cc4206"></a>
## `css_computed_row_gap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_row_gap ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_row_gap(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:423](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L423)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_132ec53bd8cd6762"></a>
## `css_computed_stroke_opacity`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `stroke_opacity` | `css_fixed *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_stroke_opacity ( const css_computed_style * style , css_fixed * stroke_opacity )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_stroke_opacity(style := input_style; stroke_opacity := input_stroke_opacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:366](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L366)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ea89517dc21e917"></a>
## `css_computed_style_compose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parent` | `const css_computed_style * restrict` | Родительский стиль |
| `child` | `const css_computed_style * restrict` | Детский стиль |
| `unit_ctx` | `const css_unit_ctx *` | Параметр исходного C-объявления. |
| `result` | `css_computed_style * * restrict` | Обновлено, чтобы указать на новый составной стиль. Право собственности передано клиенту. |

```c
css_error css_computed_style_compose ( const css_computed_style * restrict parent , const css_computed_style * restrict child , const css_unit_ctx * unit_ctx , css_computed_style * * restrict result )
```

Составьте два вычисляемых стиля

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

pre: `parent` — полностью составленный стиль (поэтому не имеет наследственных свойств)

**Форма вызова:**

```lm2
document\css\libcss\css_computed_style_compose(parent := input_parent; child := input_child; unit_ctx := input_unit_ctx; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.c:283](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L283) · [computed.h:82](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L82)


<a id="method-capi_e1188fc0ff751cdc"></a>
## `css_computed_style_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `css_computed_style *` | Стиль, который нужно уничтожить |

```c
css_error css_computed_style_destroy ( css_computed_style * style )
```

Уничтожить вычисленный стиль

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_style_destroy(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.c:101](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L101) · [computed.h:80](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L80)


<a id="method-capi_441e9ecffe40cfe9"></a>
## `css_computed_table_layout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_table_layout ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_table_layout(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:464](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L464)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89fa87ae5ebce5b1"></a>
## `css_computed_text_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_text_align ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_text_align(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:476](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L476)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b6397b6cfb44710"></a>
## `css_computed_text_decoration`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_text_decoration ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_text_decoration(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:436](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L436)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_16ed1c995a3faf6f"></a>
## `css_computed_text_indent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_text_indent ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_text_indent(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:373](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L373)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5b10913bf6b5f5a0"></a>
## `css_computed_text_transform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_text_transform ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_text_transform(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:370](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L370)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_853c7b6b9ea19a1f"></a>
## `css_computed_top`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_top(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:195](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L195)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cccaefa3af2bbf9c"></a>
## `css_computed_unicode_bidi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_unicode_bidi ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_unicode_bidi(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:467](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L467)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc009cefda557394"></a>
## `css_computed_vertical_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_vertical_align ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_vertical_align(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:155](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L155)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98aec801991de0e3"></a>
## `css_computed_visibility`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_visibility ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_visibility(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:470](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L470)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc15e74a25dbe04c"></a>
## `css_computed_white_space`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_white_space ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_white_space(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:377](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L377)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_637bcd8095608069"></a>
## `css_computed_widows`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `widows` | `int32_t *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_widows ( const css_computed_style * style , int32_t * widows )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_widows(style := input_style; widows := input_widows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:492](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L492)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_596a5dc5062839e0"></a>
## `css_computed_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_width(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:304](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L304)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e0caeb8b00940f70"></a>
## `css_computed_width_px`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | [in] Компьютерный стиль. |
| `unit_ctx` | `const css_unit_ctx *` | [in] context преобразования единиц измерения. |
| `available_px` | `int` | [in] Доступная ширина в пикселях. |
| `px_out` | `int *` | [out] Возвращает ширину в пикселях тогда и только тогда, когда вызов возвращает CSS_WIDTH_SET. |

```c
uint8_t css_computed_width_px ( const css_computed_style * style , const css_unit_ctx * unit_ctx , int available_px , int * px_out )
```

Получите значение свойства ширины в пикселях устройства.

**Результат:** CSS_WIDTH_SET или CSS_WIDTH_AUTO.

Примечание. Если для available_px установлено отрицательное число (недопустимое), то, если для вычисления потребуется действительная доступная ширина, оно вернет CSS_WIDTH_AUTO.

Это преобразует выражения `calc()` в используемые значения.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_width_px(style := input_style; unit_ctx := input_unit_ctx; available_px := input_available_px; px_out := input_px_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:282](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L282) · [computed.h:298](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L298)


<a id="method-capi_45aac5a3de0e3522"></a>
## `css_computed_word_spacing`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `length` | `css_fixed *` | Параметр исходного C-объявления. |
| `unit` | `css_unit *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_word_spacing ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_word_spacing(style := input_style; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:131](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2075d58ced58983f"></a>
## `css_computed_writing_mode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_writing_mode ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_writing_mode(style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:313](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L313)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_baf343d3301bd45c"></a>
## `css_computed_z_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | Параметр исходного C-объявления. |
| `z_index` | `int32_t *` | Параметр исходного C-объявления. |

```c
uint8_t css_computed_z_index ( const css_computed_style * style , int32_t * z_index )
```

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
document\css\libcss\css_computed_z_index(style := input_style; z_index := input_z_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:242](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L242)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_baa366239306685c"></a>
## `css_divide_fixed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `const css_fixed` | Параметр исходного C-объявления. |
| `y` | `const css_fixed` | Параметр исходного C-объявления. |

```c
static inline css_fixed css_divide_fixed ( const css_fixed x , const css_fixed y )
```

**Native result:** `css_fixed`.

**Форма вызова:**

```lm2
document\css\libcss\css_divide_fixed(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fpmath.h:55](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2565fef9f27072d1"></a>
## `css_error_to_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `error` | `css_error` | error code для преобразования |

```c
const char * css_error_to_string ( css_error error )
```

Преобразование значения ошибки libcss в string

Преобразование error code LibCSS в string

**Результат:** pointer на строковое представление ошибки или NULL, если неизвестно.

**Форма вызова:**

```lm2
document\css\libcss\css_error_to_string(error := input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [errors.c:12](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/utils/errors.c#L12) · [errors.h:32](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/errors.h#L32) · [errors.h:33](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/errors.h#L33)


<a id="method-capi_eb8f485296e358af"></a>
## `css_float_to_fixed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const float` | Параметр исходного C-объявления. |

```c
static inline css_fixed css_float_to_fixed ( const float a )
```

**Native result:** `css_fixed`.

**Форма вызова:**

```lm2
document\css\libcss\css_float_to_fixed(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fpmath.h:94](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fd7a9b136d1567cb"></a>
## `css_font_face_count_srcs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font_face` | `const css_font_face *` | Шрифт-лицо |
| `count` | `uint32_t *` | pointer на местоположение для получения результата |

```c
css_error css_font_face_count_srcs ( const css_font_face * font_face , uint32_t * count )
```

Получите количество потенциальных местоположений источников для шрифта.

**Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

**Форма вызова:**

```lm2
document\css\libcss\css_font_face_count_srcs(font_face := input_font_face; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [font_face.c:144](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L144) · [font_face.h:60](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L60)


<a id="method-capi_724490157bf9407c"></a>
## `css_font_face_font_style`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font_face` | `const css_font_face *` | Параметр исходного C-объявления. |

```c
uint8_t css_font_face_font_style ( const css_font_face * font_face )
```

Получите стиль шрифта для шрифта-face.

**Результат:** Стиль, как css_font_style_e

**Форма вызова:**

```lm2
document\css\libcss\css_font_face_font_style(font_face := input_font_face)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [font_face.c:122](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L122) · [font_face.h:72](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L72)


<a id="method-capi_da5eb3a56742f09f"></a>
## `css_font_face_font_weight`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font_face` | `const css_font_face *` | Параметр исходного C-объявления. |

```c
uint8_t css_font_face_font_weight ( const css_font_face * font_face )
```

Получите вес шрифта для шрифта-face.

**Результат:** Стиль, как css_font_weight_e

**Форма вызова:**

```lm2
document\css\libcss\css_font_face_font_weight(font_face := input_font_face)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [font_face.c:133](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L133) · [font_face.h:73](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L73)


<a id="method-capi_1371fe5a009f8cf8"></a>
## `css_font_face_get_font_family`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font_face` | `const css_font_face *` | Шрифт-лицо |
| `font_family` | `lwc_string * *` | Параметр исходного C-объявления. |

```c
css_error css_font_face_get_font_family ( const css_font_face * font_face , lwc_string * * font_family )
```

Получить имя семейства шрифтов шрифта

**Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

**Форма вызова:**

```lm2
document\css\libcss\css_font_face_get_font_family(font_face := input_font_face; font_family := input_font_family)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [font_face.c:103](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L103) · [font_face.h:56](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L56)


<a id="method-capi_fc871ceb124df683"></a>
## `css_font_face_get_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font_face` | `const css_font_face *` | Шрифт-лицо |
| `index` | `uint32_t` | index разыскиваемого источника. |
| `src` | `const css_font_face_src * *` | Параметр исходного C-объявления. |

```c
css_error css_font_face_get_src ( const css_font_face * font_face , uint32_t index , const css_font_face_src * * src )
```

Получить определенное местоположение источника из шрифта

**Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

**Форма вызова:**

```lm2
document\css\libcss\css_font_face_get_src(font_face := input_font_face; index := input_index; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [font_face.c:162](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L162) · [font_face.h:62](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L62)


<a id="method-capi_3972ad1227ba508b"></a>
## `css_font_face_src_format`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const css_font_face_src *` | Источник шрифта |

```c
css_font_face_format css_font_face_src_format ( const css_font_face_src * src )
```

Получите format шрифта для источника Font-face.

**Результат:** format, если он указан

**Форма вызова:**

```lm2
document\css\libcss\css_font_face_src_format(src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [font_face.c:217](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L217) · [font_face.h:70](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L70)


<a id="method-capi_a9810ee4e1dd79d5"></a>
## `css_font_face_src_get_location`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const css_font_face_src *` | Параметр исходного C-объявления. |
| `location` | `lwc_string * *` | Параметр исходного C-объявления. |

```c
css_error css_font_face_src_get_location ( const css_font_face_src * src , lwc_string * * location )
```

Получите местоположение источника шрифта-face.

**Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

Примечание. type местоположения (локальный или URL) можно получить из css_font_face_src_location_type, а format шрифта (если указан) из css_font_face_src_format.

**Форма вызова:**

```lm2
document\css\libcss\css_font_face_src_get_location(src := input_src; location := input_location)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [font_face.c:182](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L182) · [font_face.h:65](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L65)


<a id="method-capi_b31beab700c08902"></a>
## `css_font_face_src_location_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const css_font_face_src *` | Источник шрифта |

```c
css_font_face_location_type css_font_face_src_location_type ( const css_font_face_src * src )
```

Получите type местоположения для источника шрифта-face.

**Результат:** type местоположения

**Форма вызова:**

```lm2
document\css\libcss\css_font_face_src_location_type(src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [font_face.c:205](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L205) · [font_face.h:68](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L68)


<a id="method-capi_d727ee68b3b0352c"></a>
## `css_int_to_fixed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const int` | Параметр исходного C-объявления. |

```c
static inline css_fixed css_int_to_fixed ( const int a )
```

**Native result:** `css_fixed`.

**Форма вызова:**

```lm2
document\css\libcss\css_int_to_fixed(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fpmath.h:81](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L81)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a90a59527bc0641"></a>
## `css_libcss_node_data_handler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handler` | `css_select_handler *` | Обработчик выбора vtable |
| `action` | `css_node_data_action` | type действия узла. |
| `pw` | `void *` | Данные клиента |
| `node` | `void *` | Узел DOM для получения данных |
| `clone_node` | `void *` | Клонировать узел, или NULL |
| `libcss_node_data` | `void *` | Данные узла (не NULL) |

```c
css_error css_libcss_node_data_handler ( css_select_handler * handler , css_node_data_action action , void * pw , void * node , void * clone_node , void * libcss_node_data )
```

Обработка libcss_node_data при изменении/удалении DOM.

При удалении узла DOM, если он имеет libcss_node_data, вызовите действие CSS_NODE_DELETED, чтобы гарантировать отсутствие утечки libcss_node_data.
Не вызывает обработчик->set_libcss_node_data.

При изменении узла DOM, если узел имеет libcss_node_data, вызовите с помощью CSS_NODE_MODIFIED.  Это приведет к вызову handler->set_libcss_node_data для узла.

При изменении предков узла DOM, если узел имеет libcss_node_data, вызовите с помощью CSS_NODE_ANCESTORS_MODIFIED.  Это приведет к вызову handler->set_libcss_node_data для узла.

Если узел DOM с libcss_node_data клонирован, а его предки также являются клонами, вызовите CSS_NODE_CLONED.  Это приведет к вызову handler->set_libcss_node_data для узла клонирования.

Экспортированная function задокументирована в общедоступном заголовке select.h.

**Результат:** CSS_OK в случае успеха или соответствующая ошибка в противном случае.

**Форма вызова:**

```lm2
document\css\libcss\css_libcss_node_data_handler(handler := input_handler; action := input_action; pw := input_pw; node := input_node; clone_node := input_clone_node; libcss_node_data := input_libcss_node_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:183](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L183) · [select.h:171](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L171) · [select.h:198](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L198)


<a id="method-capi_e27868817aafe0c4"></a>
## `css_multiply_fixed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `const css_fixed` | Параметр исходного C-объявления. |
| `y` | `const css_fixed` | Параметр исходного C-объявления. |

```c
static inline css_fixed css_multiply_fixed ( const css_fixed x , const css_fixed y )
```

**Native result:** `css_fixed`.

**Форма вызова:**

```lm2
document\css\libcss\css_multiply_fixed(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fpmath.h:68](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a6202453d30e45bb"></a>
## `css_round_fixed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value` | `css_fixed` | [in] Значение, которое необходимо округлить. |

```c
static inline css_fixed css_round_fixed ( css_fixed value )
```

Округлите значение css_fixed до ближайшего целого числа.

Значения в пределах 0.5 от F_MAX округляются в меньшую сторону, чтобы избежать переполнения.

**Результат:** Значение округляется до целого числа.

**Форма вызова:**

```lm2
document\css\libcss\css_round_fixed(value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fpmath.h:157](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L157) · [fpmath.h:165](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L165)


<a id="method-capi_dc9481c01608de7d"></a>
## `css_select_ctx_append_sheet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `css_select_ctx *` | context для добавления |
| `sheet` | `const css_stylesheet *` | Лист для добавления |
| `origin` | `css_origin` | Происхождение листа |
| `media` | `const char *` | Медиа-string для таблицы стилей |

```c
css_error css_select_ctx_append_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet , css_origin origin , const char * media )
```

Добавить таблицу стилей в context выбора

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_select_ctx_append_sheet(ctx := input_ctx; sheet := input_sheet; origin := input_origin; media := input_media)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:300](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L300) · [select.h:205](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L205)


<a id="method-capi_e44b4587256a2cb8"></a>
## `css_select_ctx_count_sheets`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `css_select_ctx *` | context для рассмотрения |
| `count` | `uint32_t *` | pointer на место для получения количества листов |

```c
css_error css_select_ctx_count_sheets ( css_select_ctx * ctx , uint32_t * count )
```

Подсчитайте количество листов верхнего уровня в context выбора

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_select_ctx_count_sheets(ctx := input_ctx; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:421](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L421) · [select.h:214](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L214)


<a id="method-capi_515eca50da17d0ac"></a>
## `css_select_ctx_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `css_select_ctx * *` | pointer на местоположение для получения созданного context |

```c
css_error css_select_ctx_create ( css_select_ctx * * result )
```

Создайте context выбора

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_select_ctx_create(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:234](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L234) · [select.h:202](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L202)


<a id="method-capi_162b0915aa5af4bf"></a>
## `css_select_ctx_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `css_select_ctx *` | context, который нужно уничтожить |

```c
css_error css_select_ctx_destroy ( css_select_ctx * ctx )
```

Уничтожить context выбора

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_select_ctx_destroy(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:270](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L270) · [select.h:203](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L203)


<a id="method-capi_68e8cb54a596970c"></a>
## `css_select_ctx_get_sheet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `css_select_ctx *` | context для поиска |
| `index` | `uint32_t` | index в context для просмотра |
| `sheet` | `const css_stylesheet * *` | pointer на место получения листа |

```c
css_error css_select_ctx_get_sheet ( css_select_ctx * ctx , uint32_t index , const css_stylesheet * * sheet )
```

Получить лист из context выбора

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_select_ctx_get_sheet(ctx := input_ctx; index := input_index; sheet := input_sheet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:438](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L438) · [select.h:215](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L215)


<a id="method-capi_af5f0b8f85d20410"></a>
## `css_select_ctx_insert_sheet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `css_select_ctx *` | context для вставки |
| `sheet` | `const css_stylesheet *` | Лист для вставки |
| `index` | `uint32_t` | index в context для вставки листа |
| `origin` | `css_origin` | Происхождение листа |
| `media` | `const char *` | Медиа-string для таблицы стилей |

```c
css_error css_select_ctx_insert_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet , uint32_t index , css_origin origin , const char * media )
```

Вставка таблицы стилей в context выбора

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_select_ctx_insert_sheet(ctx := input_ctx; sheet := input_sheet; index := input_index; origin := input_origin; media := input_media)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:320](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L320) · [select.h:208](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L208)


<a id="method-capi_273e3251e86975fa"></a>
## `css_select_ctx_remove_sheet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `css_select_ctx *` | context, из которого нужно удалить |
| `sheet` | `const css_stylesheet *` | Лист для удаления |

```c
css_error css_select_ctx_remove_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet )
```

Удаление листа из context выбора

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_select_ctx_remove_sheet(ctx := input_ctx; sheet := input_sheet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:387](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L387) · [select.h:211](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L211)


<a id="method-capi_df18c02f84a02de1"></a>
## `css_select_default_style`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `css_select_ctx *` | context выбора (используется, чтобы избежать повторного создания значения по умолчанию) |
| `handler` | `css_select_handler *` | Таблица диспетчеризации function-обработчиков |
| `pw` | `void *` | Персональные данные, специфичные для клиента, для function обработчика |
| `style` | `css_computed_style * *` | pointer на местоположение для получения стиля по умолчанию |

```c
css_error css_select_default_style ( css_select_ctx * ctx , css_select_handler * handler , void * pw , css_computed_style * * style )
```

Получите стиль по умолчанию, например. для анонимного блока подразумеваемого элемента

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_select_default_style(ctx := input_ctx; handler := input_handler; pw := input_pw; style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:498](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L498) · [select.h:218](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L218)


<a id="method-capi_4d55caf1b0213847"></a>
## `css_select_font_faces`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `css_select_ctx *` | context выбора |
| `media` | `const css_media *` | Действующая в настоящее время медиа-спецификация |
| `unit_ctx` | `const css_unit_ctx *` | Текущий context преобразования единиц. |
| `font_family` | `lwc_string *` | Семейство шрифтов для поиска |
| `result` | `css_select_font_faces_results * *` | pointer на местоположение для получения результата |

```c
css_error css_select_font_faces ( css_select_ctx * ctx , const css_media * media , const css_unit_ctx * unit_ctx , lwc_string * font_family , css_select_font_faces_results * * result )
```

Поиск context выбора для определенных гарнитур шрифтов

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_select_font_faces(ctx := input_ctx; media := input_media; unit_ctx := input_unit_ctx; font_family := input_font_family; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:1557](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1557) · [select.h:228](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L228)


<a id="method-capi_a40eaf1db7860b35"></a>
## `css_select_font_faces_results_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `results` | `css_select_font_faces_results *` | Набор результатов для уничтожения |

```c
css_error css_select_font_faces_results_destroy ( css_select_font_faces_results * results )
```

Уничтожить набор результатов шрифта

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_select_font_faces_results_destroy(results := input_results)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:1670](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1670) · [select.h:233](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L233)


<a id="method-capi_8d24c22db59b6570"></a>
## `css_select_results_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `results` | `css_select_results *` | Набор результатов для уничтожения |

```c
css_error css_select_results_destroy ( css_select_results * results )
```

Уничтожить набор результатов выбора

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_select_results_destroy(results := input_results)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:1534](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1534) · [select.h:226](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L226)


<a id="method-capi_0675c075dbb701ff"></a>
## `css_select_style`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `css_select_ctx *` | context выбора для использования |
| `node` | `void *` | Узел для выбора стиля |
| `unit_ctx` | `const css_unit_ctx *` | context для преобразования единиц длины. |
| `media` | `const css_media *` | Текущая активная спецификация носителя |
| `inline_style` | `const css_stylesheet *` | Соответствующий встроенный стиль для узла или NULL. |
| `handler` | `css_select_handler *` | Таблица диспетчеризации function-обработчиков |
| `pw` | `void *` | Персональные данные, специфичные для клиента, для function обработчика |
| `result` | `css_select_results * *` | pointer на местоположение для получения набора результатов |

```c
css_error css_select_style ( css_select_ctx * ctx , void * node , const css_unit_ctx * unit_ctx , const css_media * media , const css_stylesheet * inline_style , css_select_handler * handler , void * pw , css_select_results * * result )
```

Выберите стиль для данного узла

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

При вычислении стиля не делается никаких ссылок на стиль родительского узла. Таким образом, полученный вычисленный стиль не готов к немедленному использованию, поскольку некоторые свойства могут быть помечены как унаследованные.
Используйте css_computed_style_compose(), чтобы получить полностью вычисленный стиль.

Этот двухэтапный подход к вычислению стиля позволяет клиенту сохранять частично вычисленный стиль и эффективно обновлять полностью вычисленный стиль узла при изменении макета.

**Форма вызова:**

```lm2
document\css\libcss\css_select_style(ctx := input_ctx; node := input_node; unit_ctx := input_unit_ctx; media := input_media; inline_style := input_inline_style; handler := input_handler; pw := input_pw; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:1233](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1233) · [select.h:221](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L221)


<a id="method-capi_c524fac499dafeeb"></a>
## `css_stylesheet_append_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sheet` | `css_stylesheet *` | Таблица стилей, в которую добавляются данные |
| `data` | `const uint8_t *` | pointer на данные для добавления |
| `len` | `size_t` | Длина добавляемых данных в byte |

```c
css_error css_stylesheet_append_data ( css_stylesheet * sheet , const uint8_t * data , size_t len )
```

Добавить исходные данные в таблицу стилей

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_stylesheet_append_data(sheet := input_sheet; data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:306](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L306) · [stylesheet.h:142](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L142)


<a id="method-capi_8d68065ab8641ff8"></a>
## `css_stylesheet_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `params` | `const css_stylesheet_params *` | parameter таблицы стилей |
| `stylesheet` | `css_stylesheet * *` | pointer на место для получения таблицы стилей |

```c
css_error css_stylesheet_create ( const css_stylesheet_params * params , css_stylesheet * * stylesheet )
```

Создать таблицу стилей

**Результат:** CSS_OK при успехе, CSS_BADPARM при неверных parameter, CSS_NOMEM при нехватке memory

**Форма вызова:**

```lm2
document\css\libcss\css_stylesheet_create(params := input_params; stylesheet := input_stylesheet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:119](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L119) · [stylesheet.h:138](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L138)


<a id="method-capi_2b5b28013e80c753"></a>
## `css_stylesheet_data_done`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sheet` | `css_stylesheet *` | Таблица стилей, о которой идет речь |

```c
css_error css_stylesheet_data_done ( css_stylesheet * sheet )
```

Пометить, что были просмотрены последние данные таблицы стилей

**Результат:** CSS_OK в случае успеха, CSS_IMPORTS_PENDING, если ожидается импорт, в противном случае соответствующая ошибка

**Форма вызова:**

```lm2
document\css\libcss\css_stylesheet_data_done(sheet := input_sheet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:326](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L326) · [stylesheet.h:144](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L144)


<a id="method-capi_ea5c46202801267a"></a>
## `css_stylesheet_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sheet` | `css_stylesheet *` | Таблица стилей, которую нужно уничтожить |

```c
css_error css_stylesheet_destroy ( css_stylesheet * sheet )
```

Уничтожить таблицу стилей

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_stylesheet_destroy(sheet := input_sheet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:249](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L249) · [stylesheet.h:140](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L140)


<a id="method-capi_5dd3193ae10b4656"></a>
## `css_stylesheet_get_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sheet` | `css_stylesheet *` | Таблица стилей, которую следует учитывать |
| `disabled` | `bool *` | pointer на местоположение для получения отключенного состояния |

```c
css_error css_stylesheet_get_disabled ( css_stylesheet * sheet , bool * disabled )
```

Получить отключенный статус таблицы стилей

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_stylesheet_get_disabled(sheet := input_sheet; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:550](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L550) · [stylesheet.h:158](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L158)


<a id="method-capi_9715894bede9ee21"></a>
## `css_stylesheet_get_language_level`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sheet` | `css_stylesheet *` | Таблица стилей для получения уровня языка |
| `level` | `css_language_level *` | pointer местоположения для получения уровня языка |

```c
css_error css_stylesheet_get_language_level ( css_stylesheet * sheet , css_language_level * level )
```

Получить уровень языка таблицы стилей

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_stylesheet_get_language_level(sheet := input_sheet; level := input_level)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:463](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L463) · [stylesheet.h:151](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L151)


<a id="method-capi_48c7077751189a02"></a>
## `css_stylesheet_get_title`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sheet` | `css_stylesheet *` | Таблица стилей, из которой нужно получить заголовок |
| `title` | `const char * *` | pointer на местоположение, чтобы получить pointer на заголовок |

```c
css_error css_stylesheet_get_title ( css_stylesheet * sheet , const char * * title )
```

Получить заголовок, связанный с таблицей стилей

**Результат:** CSS_Ok в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_stylesheet_get_title(sheet := input_sheet; title := input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:498](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L498) · [stylesheet.h:154](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L154)


<a id="method-capi_dcd5aaa34bbe30e6"></a>
## `css_stylesheet_get_url`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sheet` | `css_stylesheet *` | Таблица стилей для получения URL из |
| `url` | `const char * *` | pointer на местоположение для получения pointer на URL |

```c
css_error css_stylesheet_get_url ( css_stylesheet * sheet , const char * * url )
```

Получите URL, связанный с таблицей стилей.

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_stylesheet_get_url(sheet := input_sheet; url := input_url)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:481](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L481) · [stylesheet.h:153](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L153)


<a id="method-capi_bfa6e43f326a21d8"></a>
## `css_stylesheet_next_pending_import`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parent` | `css_stylesheet *` | Родительская таблица стилей |
| `url` | `lwc_string * *` | pointer на object, который будет заполнен деталями URL импортированной таблицы стилей (возможно, относительной). |

```c
css_error css_stylesheet_next_pending_import ( css_stylesheet * parent , lwc_string * * url )
```

Получить следующий ожидающий импорт для родительской таблицы стилей.

**Результат:** CSS_OK в случае успеха, CSS_INVALID, если не осталось ожидающих импорта

Клиент должен разрешить абсолютный URL импортированной таблицы стилей, используя родительский URL в качестве основы. Затем он должен получить импортированную таблицу стилей и полностью проанализировать ее, включая выборку любых таблиц стилей, которые он может импортировать. Полученный лист затем необходимо зарегистрировать у родителя с помощью css_stylesheet_register_import().

Затем клиент должен снова вызвать эту function, чтобы определить, есть ли дальнейшие импорты для родительской таблицы стилей, и, если да, обработать их, как описано выше.

Если клиент не может получить импортированную таблицу стилей, он должен зарегистрировать на ее месте пустую таблицу стилей с родительским элементом.

**Форма вызова:**

```lm2
document\css\libcss\css_stylesheet_next_pending_import(parent := input_parent; url := input_url)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:378](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L378) · [stylesheet.h:146](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L146)


<a id="method-capi_e9f2366b60474298"></a>
## `css_stylesheet_quirks_allowed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sheet` | `css_stylesheet *` | Таблица стилей, которую следует учитывать |
| `allowed` | `bool *` | Параметр исходного C-объявления. |

```c
css_error css_stylesheet_quirks_allowed ( css_stylesheet * sheet , bool * allowed )
```

Определите, разрешен ли необычный синтаксический анализ в таблице стилей.

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_stylesheet_quirks_allowed(sheet := input_sheet; allowed := input_allowed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:515](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L515) · [stylesheet.h:155](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L155)


<a id="method-capi_2b5c74fa3e4286fb"></a>
## `css_stylesheet_register_import`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parent` | `css_stylesheet *` | Родительская таблица стилей |
| `child` | `css_stylesheet *` | Импортированный лист |

```c
css_error css_stylesheet_register_import ( css_stylesheet * parent , css_stylesheet * child )
```

Зарегистрируйте импортированную таблицу стилей с ее родителем

**Результат:** CSS_OK в случае успеха, CSS_INVALID, если нет незавершенных импортов, в противном случае соответствующая ошибка.

Право собственности на импортированную таблицу стилей сохраняется за клиентом.

**Форма вызова:**

```lm2
document\css\libcss\css_stylesheet_register_import(parent := input_parent; child := input_child)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:426](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L426) · [stylesheet.h:148](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L148)


<a id="method-capi_9c46cefc8d04c715"></a>
## `css_stylesheet_set_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sheet` | `css_stylesheet *` | Таблица стилей, которую нужно изменить |
| `disabled` | `bool` | Новое отключенное состояние |

```c
css_error css_stylesheet_set_disabled ( css_stylesheet * sheet , bool disabled )
```

Установить отключенное состояние таблицы стилей

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_stylesheet_set_disabled(sheet := input_sheet; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:567](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L567) · [stylesheet.h:159](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L159)


<a id="method-capi_722bc72dad943bde"></a>
## `css_stylesheet_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sheet` | `css_stylesheet *` | Лист для рассмотрения |
| `size` | `size_t *` | pointer на местоположение для получения количества byte |

```c
css_error css_stylesheet_size ( css_stylesheet * sheet , size_t * size )
```

Определить резидентный размер таблицы стилей в memory

**Результат:** CSS_OK об успехе.

Примечание. Возвращаемый размер не будет включать размер встроенных string или импортированных таблиц стилей.

**Форма вызова:**

```lm2
document\css\libcss\css_stylesheet_size(sheet := input_sheet; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:586](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L586) · [stylesheet.h:161](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L161)


<a id="method-capi_8643f22bc690e4db"></a>
## `css_stylesheet_used_quirks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sheet` | `css_stylesheet *` | Таблица стилей, которую следует учитывать |
| `quirks` | `bool *` | pointer на местоположение, чтобы получить необычность |

```c
css_error css_stylesheet_used_quirks ( css_stylesheet * sheet , bool * quirks )
```

Определите, использовался ли необычный синтаксический анализ в таблице стилей.

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\css\libcss\css_stylesheet_used_quirks(sheet := input_sheet; quirks := input_quirks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:533](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L533) · [stylesheet.h:156](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L156)


<a id="method-capi_85192469cad7a517"></a>
## `css_subtract_fixed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `const css_fixed` | Параметр исходного C-объявления. |
| `y` | `const css_fixed` | Параметр исходного C-объявления. |

```c
static inline css_fixed css_subtract_fixed ( const css_fixed x , const css_fixed y )
```

**Native result:** `css_fixed`.

**Форма вызова:**

```lm2
document\css\libcss\css_subtract_fixed(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fpmath.h:42](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d0b443b616874540"></a>
## `css_unit_css2device_px`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `css_pixels` | `const css_fixed` | [in] Длина в CSS-пикселях. |
| `device_dpi` | `const css_fixed` | [in] Устройство точек на дюйм. |

```c
static inline css_fixed css_unit_css2device_px ( const css_fixed css_pixels , const css_fixed device_dpi )
```

Преобразование пикселей CSS в физические пиксели.

**Результат:** Длина в пикселях устройства.

**Форма вызова:**

```lm2
document\css\libcss\css_unit_css2device_px(css_pixels := input_css_pixels; device_dpi := input_device_dpi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unit.h:78](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L78) · [unit.h:85](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L85)


<a id="method-capi_c3a1d57d79f9b47b"></a>
## `css_unit_device2css_px`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `device_pixels` | `const css_fixed` | [in] Длина в физических пикселях. |
| `device_dpi` | `const css_fixed` | [in] Устройство точек на дюйм. |

```c
static inline css_fixed css_unit_device2css_px ( const css_fixed device_pixels , const css_fixed device_dpi )
```

Преобразуйте пиксели устройства в пиксели CSS.

**Результат:** Длина в CSS-пикселях.

**Форма вызова:**

```lm2
document\css\libcss\css_unit_device2css_px(device_pixels := input_device_pixels; device_dpi := input_device_dpi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unit.h:92](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L92) · [unit.h:99](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L99)


<a id="method-capi_f95ceeafdd355ee3"></a>
## `css_unit_font_size_len2pt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | [in] Стиль для выполнения преобразования или NULL. |
| `ctx` | `const css_unit_ctx *` | [in] context преобразования единиц длины. |
| `length` | `const css_fixed` | [in] Длина для преобразования. |
| `unit` | `const css_unit` | [in] Текущая единица длины. |

```c
css_fixed css_unit_font_size_len2pt ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )
```

Преобразуйте длину в точки (pt).

Экспортированная function, описанная в libcss/unit.h.

**Результат:** Длина в пунктах.

**Форма вызова:**

```lm2
document\css\libcss\css_unit_font_size_len2pt(style := input_style; ctx := input_ctx; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unit.c:118](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L118) · [unit.h:106](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L106) · [unit.h:115](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L115)


<a id="method-capi_e74ac8ef874528e5"></a>
## `css_unit_len2css_px`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | [in] Стиль для выполнения преобразования или NULL. |
| `ctx` | `const css_unit_ctx *` | [in] context преобразования единиц длины. |
| `length` | `const css_fixed` | [in] Длина для преобразования. |
| `unit` | `const css_unit` | [in] Текущая единица длины. |

```c
css_fixed css_unit_len2css_px ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )
```

Преобразуйте длину в пиксели CSS.

Экспортированная function, описанная в libcss/unit.h.

**Результат:** Длина в пикселях CSS.

**Форма вызова:**

```lm2
document\css\libcss\css_unit_len2css_px(style := input_style; ctx := input_ctx; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unit.c:337](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L337) · [unit.h:121](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L121) · [unit.h:130](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L130)


<a id="method-capi_56f39ee9b76e6ffc"></a>
## `css_unit_len2device_px`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `style` | `const css_computed_style *` | [in] Стиль для выполнения преобразования или NULL. |
| `ctx` | `const css_unit_ctx *` | [in] context преобразования единиц длины. |
| `length` | `const css_fixed` | [in] Длина для преобразования. |
| `unit` | `const css_unit` | [in] Текущая единица длины. |

```c
css_fixed css_unit_len2device_px ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )
```

Преобразуйте длину в пиксели устройства.

Экспортированная function, описанная в libcss/unit.h.

**Результат:** Длина в пикселях устройства.

**Форма вызова:**

```lm2
document\css\libcss\css_unit_len2device_px(style := input_style; ctx := input_ctx; length := input_length; unit := input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unit.c:357](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L357) · [unit.h:136](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L136) · [unit.h:145](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L145)
