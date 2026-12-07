# netsurf_extra:libcss — справка по методам

Закреплённая версия исходников: `0.9.2`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_315cb96c839b6e83"></a>
## `css_add_fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_netsurf_extra_libcss_readonly_css_fixed_292fdf4677` | — |
| `y` | `c.lmx_netsurf_extra_libcss_readonly_css_fixed_292fdf4677` | — |

```c
static inline css_fixed css_add_fixed ( const css_fixed x , const css_fixed y )
```

**Native result:** `css_fixed`.

**Форма вызова [`css_add_fixed`](../document.lm2#L22858):**

```lm2
document\css\libcss\css_add_fixed(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fpmath.h:29](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9b9ba8bac8023fa"></a>
## `css_computed_align_content`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_align_content ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_align_content`](../document.lm2#L22595):**

```lm2
document\css\libcss\css_computed_align_content(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:496](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L496)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8fde3542ff7b2c5"></a>
## `css_computed_align_items`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_align_items ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_align_items`](../document.lm2#L22600):**

```lm2
document\css\libcss\css_computed_align_items(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:499](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L499)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6be7d348fd6cbec"></a>
## `css_computed_align_self`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_align_self ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_align_self`](../document.lm2#L22605):**

```lm2
document\css\libcss\css_computed_align_self(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:502](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L502)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff8701bf1d5f9499"></a>
## `css_computed_background_attachment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_background_attachment ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_background_attachment`](../document.lm2#L22610):**

```lm2
document\css\libcss\css_computed_background_attachment(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:262](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L262)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f8197c9547d4fe0"></a>
## `css_computed_background_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `color` | `@c.css_color` | — |

```c
uint8_t css_computed_background_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_background_color`](../document.lm2#L23407):**

```lm2
document\css\libcss\css_computed_background_color(input_style input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:238](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L238)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d46a1f8f2615577"></a>
## `css_computed_background_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `url` | `@@c.lwc_string` | — |

```c
uint8_t css_computed_background_image ( const css_computed_style * style , lwc_string * * url )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_background_image`](../document.lm2#L23248):**

```lm2
document\css\libcss\css_computed_background_image(input_style input_url)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:179](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L179)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c042d9d479727f9"></a>
## `css_computed_background_position`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `hlength` | `@c.css_fixed` | — |
| `hunit` | `@c.css_unit` | — |
| `vlength` | `@c.css_fixed` | — |
| `vunit` | `@c.css_unit` | — |

```c
uint8_t css_computed_background_position ( const css_computed_style * style , css_fixed * hlength , css_unit * hunit , css_fixed * vlength , css_unit * vunit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_background_position`](../document.lm2#L23284):**

```lm2
document\css\libcss\css_computed_background_position(input_style input_hlength input_hunit input_vlength input_vunit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:380](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L380)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6f14260b77dd80e3"></a>
## `css_computed_background_repeat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_background_repeat ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_background_repeat`](../document.lm2#L22615):**

```lm2
document\css\libcss\css_computed_background_repeat(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:327](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L327)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b268fa4c85a36298"></a>
## `css_computed_border_bottom_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `color` | `@c.css_color` | — |

```c
uint8_t css_computed_border_bottom_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_border_bottom_color`](../document.lm2#L23413):**

```lm2
document\css\libcss\css_computed_border_bottom_color(input_style input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:219](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L219)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff7c95481ed2e994"></a>
## `css_computed_border_bottom_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_border_bottom_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_border_bottom_style`](../document.lm2#L22620):**

```lm2
document\css\libcss\css_computed_border_bottom_style(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:449](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L449)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3d86e28379dbba51"></a>
## `css_computed_border_bottom_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_border_bottom_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_border_bottom_width`](../document.lm2#L23003):**

```lm2
document\css\libcss\css_computed_border_bottom_width(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:171](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L171)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f1ab169b2c491612"></a>
## `css_computed_border_collapse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_border_collapse ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_border_collapse`](../document.lm2#L22625):**

```lm2
document\css\libcss\css_computed_border_collapse(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:265](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L265)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bd9814eeea6c655a"></a>
## `css_computed_border_left_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `color` | `@c.css_color` | — |

```c
uint8_t css_computed_border_left_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_border_left_color`](../document.lm2#L23419):**

```lm2
document\css\libcss\css_computed_border_left_color(input_style input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:223](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L223)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c4b48a30bf906b8"></a>
## `css_computed_border_left_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_border_left_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_border_left_style`](../document.lm2#L22630):**

```lm2
document\css\libcss\css_computed_border_left_style(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:452](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L452)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7686248e1008f84b"></a>
## `css_computed_border_left_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_border_left_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_border_left_width`](../document.lm2#L23010):**

```lm2
document\css\libcss\css_computed_border_left_width(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:175](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L175)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3de720b500d46295"></a>
## `css_computed_border_right_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `color` | `@c.css_color` | — |

```c
uint8_t css_computed_border_right_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_border_right_color`](../document.lm2#L23425):**

```lm2
document\css\libcss\css_computed_border_right_color(input_style input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:215](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L215)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e5a624529e0d35da"></a>
## `css_computed_border_right_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_border_right_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_border_right_style`](../document.lm2#L22635):**

```lm2
document\css\libcss\css_computed_border_right_style(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:446](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L446)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_87179eb7351cd6b1"></a>
## `css_computed_border_right_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_border_right_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_border_right_width`](../document.lm2#L23017):**

```lm2
document\css\libcss\css_computed_border_right_width(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:167](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L167)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8614575738748f5b"></a>
## `css_computed_border_spacing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `hlength` | `@c.css_fixed` | — |
| `hunit` | `@c.css_unit` | — |
| `vlength` | `@c.css_fixed` | — |
| `vunit` | `@c.css_unit` | — |

```c
uint8_t css_computed_border_spacing ( const css_computed_style * style , css_fixed * hlength , css_unit * hunit , css_fixed * vlength , css_unit * vunit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_border_spacing`](../document.lm2#L23293):**

```lm2
document\css\libcss\css_computed_border_spacing(input_style input_hlength input_hunit input_vlength input_vunit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:126](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_907c27bafcd5e22a"></a>
## `css_computed_border_top_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `color` | `@c.css_color` | — |

```c
uint8_t css_computed_border_top_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_border_top_color`](../document.lm2#L23431):**

```lm2
document\css\libcss\css_computed_border_top_color(input_style input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:211](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L211)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb978c63ada390a3"></a>
## `css_computed_border_top_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_border_top_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_border_top_style`](../document.lm2#L22640):**

```lm2
document\css\libcss\css_computed_border_top_style(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:443](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L443)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d9c0a2fd9a8f56e2"></a>
## `css_computed_border_top_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_border_top_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_border_top_width`](../document.lm2#L23024):**

```lm2
document\css\libcss\css_computed_border_top_width(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:163](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L163)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b8122c60dbd7531"></a>
## `css_computed_bottom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_bottom`](../document.lm2#L23031):**

```lm2
document\css\libcss\css_computed_bottom(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:203](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L203)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ba6ba5a12f344b9"></a>
## `css_computed_box_sizing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_box_sizing ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_box_sizing`](../document.lm2#L22645):**

```lm2
document\css\libcss\css_computed_box_sizing(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:227](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L227)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_939a37f458ac393b"></a>
## `css_computed_break_after`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_break_after ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_break_after`](../document.lm2#L22650):**

```lm2
document\css\libcss\css_computed_break_after(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:385](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L385)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e3a8cdddc8394cea"></a>
## `css_computed_break_before`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_break_before ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_break_before`](../document.lm2#L22655):**

```lm2
document\css\libcss\css_computed_break_before(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:388](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L388)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b7198fe807ac25b6"></a>
## `css_computed_break_inside`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_break_inside ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_break_inside`](../document.lm2#L22660):**

```lm2
document\css\libcss\css_computed_break_inside(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:391](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L391)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2626f68cec4561a0"></a>
## `css_computed_caption_side`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_caption_side ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_caption_side`](../document.lm2#L22665):**

```lm2
document\css\libcss\css_computed_caption_side(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:268](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L268)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bcdcad5b71b006f5"></a>
## `css_computed_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_clear ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_clear`](../document.lm2#L22670):**

```lm2
document\css\libcss\css_computed_clear(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:330](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L330)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_45910c35c48ad55a"></a>
## `css_computed_clip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `rect` | `@c.css_computed_clip_rect` | — |

```c
uint8_t css_computed_clip ( const css_computed_style * style , css_computed_clip_rect * rect )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_clip`](../document.lm2#L22950):**

```lm2
document\css\libcss\css_computed_clip(input_style input_rect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:147](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_077db7f2875e6d82"></a>
## `css_computed_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `color` | `@c.css_color` | — |

```c
uint8_t css_computed_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_color`](../document.lm2#L23437):**

```lm2
document\css\libcss\css_computed_color(input_style input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:183](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L183)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_555951df40efa7cf"></a>
## `css_computed_column_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `column_count` | `@c.int32_t` | — |

```c
uint8_t css_computed_column_count ( const css_computed_style * style , int32_t * column_count )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_column_count`](../document.lm2#L23512):**

```lm2
document\css\libcss\css_computed_column_count(input_style input_column_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:394](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L394)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7925b92ceb40ab97"></a>
## `css_computed_column_fill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_column_fill ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_column_fill`](../document.lm2#L22675):**

```lm2
document\css\libcss\css_computed_column_fill(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:398](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L398)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39044cf8c064c97d"></a>
## `css_computed_column_gap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_column_gap ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_column_gap`](../document.lm2#L23038):**

```lm2
document\css\libcss\css_computed_column_gap(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:401](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L401)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_37b6a1339cb0672d"></a>
## `css_computed_column_rule_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `color` | `@c.css_color` | — |

```c
uint8_t css_computed_column_rule_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_column_rule_color`](../document.lm2#L23443):**

```lm2
document\css\libcss\css_computed_column_rule_color(input_style input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:405](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L405)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf069582bf9726bf"></a>
## `css_computed_column_rule_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_column_rule_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_column_rule_style`](../document.lm2#L22680):**

```lm2
document\css\libcss\css_computed_column_rule_style(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:409](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L409)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51bbe120cad17832"></a>
## `css_computed_column_rule_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_column_rule_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_column_rule_width`](../document.lm2#L23045):**

```lm2
document\css\libcss\css_computed_column_rule_width(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:412](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L412)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_929e9fa2233bf63e"></a>
## `css_computed_column_span`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_column_span ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_column_span`](../document.lm2#L22685):**

```lm2
document\css\libcss\css_computed_column_span(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:416](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L416)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bd4f832aa4197d4c"></a>
## `css_computed_column_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_column_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_column_width`](../document.lm2#L23052):**

```lm2
document\css\libcss\css_computed_column_width(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:419](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L419)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a11fe91bde69df2b"></a>
## `css_computed_content`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `content` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_content_item_283f6986a2` | — |

```c
uint8_t css_computed_content ( const css_computed_style * style , const css_computed_content_item * * content )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_content`](../document.lm2#L23266):**

```lm2
document\css\libcss\css_computed_content(input_style input_content)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:151](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3949bd2169abdc6a"></a>
## `css_computed_counter_increment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `counters` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_counter_5332d66f85` | — |

```c
uint8_t css_computed_counter_increment ( const css_computed_style * style , const css_computed_counter * * counters )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_counter_increment`](../document.lm2#L23305):**

```lm2
document\css\libcss\css_computed_counter_increment(input_style input_counters)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:135](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e473c445e6b32615"></a>
## `css_computed_counter_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `counters` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_counter_5332d66f85` | — |

```c
uint8_t css_computed_counter_reset ( const css_computed_style * style , const css_computed_counter * * counters )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_counter_reset`](../document.lm2#L23311):**

```lm2
document\css\libcss\css_computed_counter_reset(input_style input_counters)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:139](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1555b9cfa5e0d0bc"></a>
## `css_computed_cursor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `urls` | `@@@c.lwc_string` | — |

```c
uint8_t css_computed_cursor ( const css_computed_style * style , lwc_string * * * urls )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_cursor`](../document.lm2#L23345):**

```lm2
document\css\libcss\css_computed_cursor(input_style input_urls)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:143](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L143)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0c2dc39f3745dc3"></a>
## `css_computed_direction`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_direction ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_direction`](../document.lm2#L22690):**

```lm2
document\css\libcss\css_computed_direction(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:271](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L271)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2e12e301a92e3fd"></a>
## `css_computed_display`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `root` | `c.bool` | — |

```c
uint8_t css_computed_display ( const css_computed_style * style , bool root )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_display`](../document.lm2#L23395):**

```lm2
document\css\libcss\css_computed_display(input_style input_root)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:427](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L427)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d28df76be62e36d"></a>
## `css_computed_display_static`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_display_static ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_display_static`](../document.lm2#L22695):**

```lm2
document\css\libcss\css_computed_display_static(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:430](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L430)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4efa8165fab9328"></a>
## `css_computed_empty_cells`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_empty_cells ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_empty_cells`](../document.lm2#L22700):**

```lm2
document\css\libcss\css_computed_empty_cells(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:307](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L307)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_706627dc2811a6e4"></a>
## `css_computed_fill_opacity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `fill_opacity` | `@c.css_fixed` | — |

```c
uint8_t css_computed_fill_opacity ( const css_computed_style * style , css_fixed * fill_opacity )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_fill_opacity`](../document.lm2#L23461):**

```lm2
document\css\libcss\css_computed_fill_opacity(input_style input_fill_opacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:362](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L362)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a51c432d9732be4"></a>
## `css_computed_flex_basis`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_flex_basis ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_flex_basis`](../document.lm2#L23059):**

```lm2
document\css\libcss\css_computed_flex_basis(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:505](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L505)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec9c11a060b2f9f7"></a>
## `css_computed_flex_direction`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_flex_direction ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_flex_direction`](../document.lm2#L22705):**

```lm2
document\css\libcss\css_computed_flex_direction(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:510](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L510)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6b451636e7a028d7"></a>
## `css_computed_flex_grow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `number` | `@c.css_fixed` | — |

```c
uint8_t css_computed_flex_grow ( const css_computed_style * style , css_fixed * number )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_flex_grow`](../document.lm2#L23472):**

```lm2
document\css\libcss\css_computed_flex_grow(input_style input_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:513](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L513)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d88d157253acfde2"></a>
## `css_computed_flex_shrink`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `number` | `@c.css_fixed` | — |

```c
uint8_t css_computed_flex_shrink ( const css_computed_style * style , css_fixed * number )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_flex_shrink`](../document.lm2#L23478):**

```lm2
document\css\libcss\css_computed_flex_shrink(input_style input_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:517](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L517)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_180e044cf9db5661"></a>
## `css_computed_flex_wrap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_flex_wrap ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_flex_wrap`](../document.lm2#L22710):**

```lm2
document\css\libcss\css_computed_flex_wrap(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:521](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L521)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f2045241c1ad7c0"></a>
## `css_computed_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_float ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_float`](../document.lm2#L22715):**

```lm2
document\css\libcss\css_computed_float(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:310](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L310)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8fbe70a866e2a503"></a>
## `css_computed_font_family`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `names` | `@@@c.lwc_string` | — |

```c
uint8_t css_computed_font_family ( const css_computed_style * style , lwc_string * * * names )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_font_family`](../document.lm2#L23323):**

```lm2
document\css\libcss\css_computed_font_family(input_style input_names)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:439](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L439)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e0ecc82770deb999"></a>
## `css_computed_font_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_font_size ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_font_size`](../document.lm2#L23066):**

```lm2
document\css\libcss\css_computed_font_size(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:159](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L159)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d5f03bac5f2ed943"></a>
## `css_computed_font_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_font_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_font_style`](../document.lm2#L22720):**

```lm2
document\css\libcss\css_computed_font_style(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:316](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L316)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ed42d0741c6d2334"></a>
## `css_computed_font_variant`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_font_variant ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_font_variant`](../document.lm2#L22725):**

```lm2
document\css\libcss\css_computed_font_variant(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:433](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L433)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cfd99f8008d17782"></a>
## `css_computed_font_weight`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_font_weight ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_font_weight`](../document.lm2#L22730):**

```lm2
document\css\libcss\css_computed_font_weight(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:455](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L455)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e25444f6455746ef"></a>
## `css_computed_format_list_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | [in] Вычисленный стиль, используемый для форматирования. |
| `value` | `int` | [in] Значение для форматирования. |
| `buffer` | `@char` | [out] buffer для получения форматированного результата. |
| `buffer_length` | `size_t` | [in] Длина buffer |
| `format_length` | `@size_t` | [out] Полная длина форматированного результата, которая может превышать buffer_length, и в этом случае данные buffer не будут полными. |

```c
css_error css_computed_format_list_style ( const css_computed_style * style , int value , char * buffer , size_t buffer_length , size_t * format_length )
```

Форматирование значения в текстовую string, управляемую стилем списка.

экспортированный интерфейс, определенный в select.h

**Результат:** CSS_OK об успехе и buffer и format_length обновлены.

**Форма вызова [`css_computed_format_list_style`](../document.lm2#L22989):**

```lm2
document\css\libcss\css_computed_format_list_style(input_style input_value input_buffer input_buffer_length input_format_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [format_list_style.c:1191](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/format_list_style.c#L1191) · [computed.h:92](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L92) · [computed.h:104](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L104)


<a id="method-capi_2d601333ca5cdb21"></a>
## `css_computed_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_height`](../document.lm2#L23073):**

```lm2
document\css\libcss\css_computed_height(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:230](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L230)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b34dc0eb3875bba6"></a>
## `css_computed_justify_content`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_justify_content ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_justify_content`](../document.lm2#L22735):**

```lm2
document\css\libcss\css_computed_justify_content(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:524](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L524)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e15381201183947"></a>
## `css_computed_left`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_left`](../document.lm2#L23080):**

```lm2
document\css\libcss\css_computed_left(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:207](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L207)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_978188605ba42988"></a>
## `css_computed_letter_spacing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_letter_spacing ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**************************************************************************** Средства доступа к свойствам * *************************************************************************

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_letter_spacing`](../document.lm2#L23089):**

```lm2
document\css\libcss\css_computed_letter_spacing(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.c:334](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L334) · [computed.h:111](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L111) · [computed.h:115](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L115)


<a id="method-capi_d4c1d50bbda43084"></a>
## `css_computed_line_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_line_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_line_height`](../document.lm2#L23096):**

```lm2
document\css\libcss\css_computed_line_height(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:234](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L234)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b19aecef074f4ec"></a>
## `css_computed_list_style_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `url` | `@@c.lwc_string` | — |

```c
uint8_t css_computed_list_style_image ( const css_computed_style * style , lwc_string * * url )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_list_style_image`](../document.lm2#L23254):**

```lm2
document\css\libcss\css_computed_list_style_image(input_style input_url)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:187](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L187)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3feeb693ea11d685"></a>
## `css_computed_list_style_position`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_list_style_position ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_list_style_position`](../document.lm2#L22740):**

```lm2
document\css\libcss\css_computed_list_style_position(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:473](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L473)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5acda1e1e09c6338"></a>
## `css_computed_list_style_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_list_style_type ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_list_style_type`](../document.lm2#L22745):**

```lm2
document\css\libcss\css_computed_list_style_type(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:458](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L458)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d850f76876251c6f"></a>
## `css_computed_margin_bottom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_margin_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_margin_bottom`](../document.lm2#L23103):**

```lm2
document\css\libcss\css_computed_margin_bottom(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:254](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L254)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11bf1fa480f71350"></a>
## `css_computed_margin_left`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_margin_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_margin_left`](../document.lm2#L23110):**

```lm2
document\css\libcss\css_computed_margin_left(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:258](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L258)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_427ee470c36d7a2b"></a>
## `css_computed_margin_right`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_margin_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_margin_right`](../document.lm2#L23117):**

```lm2
document\css\libcss\css_computed_margin_right(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:250](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L250)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d80a55932e4195f6"></a>
## `css_computed_margin_top`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_margin_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_margin_top`](../document.lm2#L23124):**

```lm2
document\css\libcss\css_computed_margin_top(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:246](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L246)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_251e5b2d31c3aa2d"></a>
## `css_computed_max_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_max_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_max_height`](../document.lm2#L23131):**

```lm2
document\css\libcss\css_computed_max_height(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:274](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L274)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21467ef9da445572"></a>
## `css_computed_max_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_max_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_max_width`](../document.lm2#L23138):**

```lm2
document\css\libcss\css_computed_max_width(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:278](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L278)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_86b67ba2c7176de2"></a>
## `css_computed_min_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_min_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_min_height`](../document.lm2#L23145):**

```lm2
document\css\libcss\css_computed_min_height(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:319](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L319)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56d680a3572bfb45"></a>
## `css_computed_min_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_min_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_min_width`](../document.lm2#L23152):**

```lm2
document\css\libcss\css_computed_min_width(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:323](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L323)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73b45efb3af53c48"></a>
## `css_computed_opacity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `opacity` | `@c.css_fixed` | — |

```c
uint8_t css_computed_opacity ( const css_computed_style * style , css_fixed * opacity )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_opacity`](../document.lm2#L23489):**

```lm2
document\css\libcss\css_computed_opacity(input_style input_opacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:358](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L358)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2149a281cbf7803f"></a>
## `css_computed_order`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `order` | `@c.int32_t` | — |

```c
uint8_t css_computed_order ( const css_computed_style * style , int32_t * order )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_order`](../document.lm2#L23523):**

```lm2
document\css\libcss\css_computed_order(input_style input_order)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:527](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L527)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d524ffb05f9a8af6"></a>
## `css_computed_orphans`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `orphans` | `@c.int32_t` | — |

```c
uint8_t css_computed_orphans ( const css_computed_style * style , int32_t * orphans )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_orphans`](../document.lm2#L23534):**

```lm2
document\css\libcss\css_computed_orphans(input_style input_orphans)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:488](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L488)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03bd466568cbad08"></a>
## `css_computed_outline_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `color` | `@c.css_color` | — |

```c
uint8_t css_computed_outline_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_outline_color`](../document.lm2#L23449):**

```lm2
document\css\libcss\css_computed_outline_color(input_style input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:119](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4337afff33c482a"></a>
## `css_computed_outline_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_outline_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_outline_style`](../document.lm2#L22750):**

```lm2
document\css\libcss\css_computed_outline_style(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:461](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L461)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51fa364151477df3"></a>
## `css_computed_outline_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_outline_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_outline_width`](../document.lm2#L23159):**

```lm2
document\css\libcss\css_computed_outline_width(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:122](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14a1395eb7095fc1"></a>
## `css_computed_overflow_x`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_overflow_x ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_overflow_x`](../document.lm2#L22755):**

```lm2
document\css\libcss\css_computed_overflow_x(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:349](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L349)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d00ac3da1001fdf"></a>
## `css_computed_overflow_y`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_overflow_y ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_overflow_y`](../document.lm2#L22760):**

```lm2
document\css\libcss\css_computed_overflow_y(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:352](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L352)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea28883186608fb6"></a>
## `css_computed_padding_bottom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_padding_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_padding_bottom`](../document.lm2#L23166):**

```lm2
document\css\libcss\css_computed_padding_bottom(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:341](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L341)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_157eff0bf3c8a666"></a>
## `css_computed_padding_left`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_padding_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_padding_left`](../document.lm2#L23173):**

```lm2
document\css\libcss\css_computed_padding_left(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:345](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L345)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a47d359787ba5b78"></a>
## `css_computed_padding_right`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_padding_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_padding_right`](../document.lm2#L23180):**

```lm2
document\css\libcss\css_computed_padding_right(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:337](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L337)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5b0c98a5cfe15718"></a>
## `css_computed_padding_top`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_padding_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_padding_top`](../document.lm2#L23187):**

```lm2
document\css\libcss\css_computed_padding_top(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:333](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L333)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e373f21ebf9cd16c"></a>
## `css_computed_page_break_after`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_page_break_after ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_page_break_after`](../document.lm2#L22765):**

```lm2
document\css\libcss\css_computed_page_break_after(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:479](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L479)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_daecb92acb9cc04b"></a>
## `css_computed_page_break_before`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_page_break_before ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_page_break_before`](../document.lm2#L22770):**

```lm2
document\css\libcss\css_computed_page_break_before(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:482](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L482)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_85d1ac9ba3169d73"></a>
## `css_computed_page_break_inside`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_page_break_inside ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_page_break_inside`](../document.lm2#L22775):**

```lm2
document\css\libcss\css_computed_page_break_inside(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:485](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L485)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3608aea2c7af298e"></a>
## `css_computed_position`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_position ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_position`](../document.lm2#L22780):**

```lm2
document\css\libcss\css_computed_position(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:355](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L355)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_168e069844c55cc9"></a>
## `css_computed_quotes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `quotes` | `@@@c.lwc_string` | — |

```c
uint8_t css_computed_quotes ( const css_computed_style * style , lwc_string * * * quotes )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_quotes`](../document.lm2#L23334):**

```lm2
document\css\libcss\css_computed_quotes(input_style input_quotes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:191](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L191)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d0092a1c6adbca3"></a>
## `css_computed_right`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_right`](../document.lm2#L23194):**

```lm2
document\css\libcss\css_computed_right(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:199](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L199)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_77daa26727cc4206"></a>
## `css_computed_row_gap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_row_gap ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_row_gap`](../document.lm2#L23201):**

```lm2
document\css\libcss\css_computed_row_gap(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:423](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L423)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_132ec53bd8cd6762"></a>
## `css_computed_stroke_opacity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `stroke_opacity` | `@c.css_fixed` | — |

```c
uint8_t css_computed_stroke_opacity ( const css_computed_style * style , css_fixed * stroke_opacity )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_stroke_opacity`](../document.lm2#L23500):**

```lm2
document\css\libcss\css_computed_stroke_opacity(input_style input_stroke_opacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:366](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L366)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ea89517dc21e917"></a>
## `css_computed_style_compose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parent` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_restrict_79c859de7b` | Родительский стиль |
| `child` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_restrict_79c859de7b` | Детский стиль |
| `unit_ctx` | `c.lmx_netsurf_extra_libcss_readonly_css_unit_ctx_d88adbf53f` | — |
| `result` | `c.lmx_netsurf_extra_libcss_css_computed_style_restrict_5c84c69a5c` | Обновлено, чтобы указать на новый составной стиль. Право собственности передано клиенту. |

```c
css_error css_computed_style_compose ( const css_computed_style * restrict parent , const css_computed_style * restrict child , const css_unit_ctx * unit_ctx , css_computed_style * * restrict result )
```

Составьте два вычисляемых стиля

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

pre: `parent` — полностью составленный стиль (поэтому не имеет наследственных свойств)

**Форма вызова [`css_computed_style_compose`](../document.lm2#L23574):**

```lm2
document\css\libcss\css_computed_style_compose(input_parent input_child input_unit_ctx input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.c:283](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L283) · [computed.h:82](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L82)


<a id="method-capi_e1188fc0ff751cdc"></a>
## `css_computed_style_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `@c.css_computed_style` | Стиль, который нужно уничтожить |

```c
css_error css_computed_style_destroy ( css_computed_style * style )
```

Уничтожить вычисленный стиль

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_computed_style_destroy`](../document.lm2#L23976):**

```lm2
document\css\libcss\css_computed_style_destroy(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.c:101](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L101) · [computed.h:80](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L80)


<a id="method-capi_441e9ecffe40cfe9"></a>
## `css_computed_table_layout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_table_layout ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_table_layout`](../document.lm2#L22785):**

```lm2
document\css\libcss\css_computed_table_layout(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:464](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L464)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89fa87ae5ebce5b1"></a>
## `css_computed_text_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_text_align ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_text_align`](../document.lm2#L22790):**

```lm2
document\css\libcss\css_computed_text_align(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:476](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L476)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b6397b6cfb44710"></a>
## `css_computed_text_decoration`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_text_decoration ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_text_decoration`](../document.lm2#L22795):**

```lm2
document\css\libcss\css_computed_text_decoration(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:436](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L436)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_16ed1c995a3faf6f"></a>
## `css_computed_text_indent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_text_indent ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_text_indent`](../document.lm2#L23208):**

```lm2
document\css\libcss\css_computed_text_indent(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:373](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L373)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5b10913bf6b5f5a0"></a>
## `css_computed_text_transform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_text_transform ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_text_transform`](../document.lm2#L22800):**

```lm2
document\css\libcss\css_computed_text_transform(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:370](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L370)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_853c7b6b9ea19a1f"></a>
## `css_computed_top`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_top`](../document.lm2#L23215):**

```lm2
document\css\libcss\css_computed_top(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:195](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L195)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cccaefa3af2bbf9c"></a>
## `css_computed_unicode_bidi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_unicode_bidi ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_unicode_bidi`](../document.lm2#L22805):**

```lm2
document\css\libcss\css_computed_unicode_bidi(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:467](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L467)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc009cefda557394"></a>
## `css_computed_vertical_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_vertical_align ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_vertical_align`](../document.lm2#L23222):**

```lm2
document\css\libcss\css_computed_vertical_align(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:155](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L155)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98aec801991de0e3"></a>
## `css_computed_visibility`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_visibility ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_visibility`](../document.lm2#L22810):**

```lm2
document\css\libcss\css_computed_visibility(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:470](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L470)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc15e74a25dbe04c"></a>
## `css_computed_white_space`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_white_space ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_white_space`](../document.lm2#L22815):**

```lm2
document\css\libcss\css_computed_white_space(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:377](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L377)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_637bcd8095608069"></a>
## `css_computed_widows`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `widows` | `@c.int32_t` | — |

```c
uint8_t css_computed_widows ( const css_computed_style * style , int32_t * widows )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_widows`](../document.lm2#L23545):**

```lm2
document\css\libcss\css_computed_widows(input_style input_widows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:492](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L492)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_596a5dc5062839e0"></a>
## `css_computed_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_width`](../document.lm2#L23229):**

```lm2
document\css\libcss\css_computed_width(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:304](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L304)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e0caeb8b00940f70"></a>
## `css_computed_width_px`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | [in] Компьютерный стиль. |
| `unit_ctx` | `c.lmx_netsurf_extra_libcss_readonly_css_unit_ctx_d88adbf53f` | [in] context преобразования единиц измерения. |
| `available_px` | `int` | [in] Доступная ширина в пикселях. |
| `px_out` | `@int` | [out] Возвращает ширину в пикселях тогда и только тогда, когда вызов возвращает CSS_WIDTH_SET. |

```c
uint8_t css_computed_width_px ( const css_computed_style * style , const css_unit_ctx * unit_ctx , int available_px , int * px_out )
```

Получите значение свойства ширины в пикселях устройства.

**Результат:** CSS_WIDTH_SET или CSS_WIDTH_AUTO.

Примечание. Если для available_px установлено отрицательное число (недопустимое), то, если для вычисления потребуется действительная доступная ширина, оно вернет CSS_WIDTH_AUTO.

Это преобразует выражения `calc()` в используемые значения.

**Форма вызова [`css_computed_width_px`](../document.lm2#L22968):**

```lm2
document\css\libcss\css_computed_width_px(input_style input_unit_ctx input_available_px input_px_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:282](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L282) · [computed.h:298](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L298)


<a id="method-capi_45aac5a3de0e3522"></a>
## `css_computed_word_spacing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `length` | `@c.css_fixed` | — |
| `unit` | `@c.css_unit` | — |

```c
uint8_t css_computed_word_spacing ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_word_spacing`](../document.lm2#L23236):**

```lm2
document\css\libcss\css_computed_word_spacing(input_style input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:131](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2075d58ced58983f"></a>
## `css_computed_writing_mode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |

```c
uint8_t css_computed_writing_mode ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_writing_mode`](../document.lm2#L22820):**

```lm2
document\css\libcss\css_computed_writing_mode(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:313](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L313)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_baf343d3301bd45c"></a>
## `css_computed_z_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | — |
| `z_index` | `@c.int32_t` | — |

```c
uint8_t css_computed_z_index ( const css_computed_style * style , int32_t * z_index )
```

**Native result:** `uint8_t`.

**Форма вызова [`css_computed_z_index`](../document.lm2#L23556):**

```lm2
document\css\libcss\css_computed_z_index(input_style input_z_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [computed.h:242](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L242)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_baa366239306685c"></a>
## `css_divide_fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_netsurf_extra_libcss_readonly_css_fixed_292fdf4677` | — |
| `y` | `c.lmx_netsurf_extra_libcss_readonly_css_fixed_292fdf4677` | — |

```c
static inline css_fixed css_divide_fixed ( const css_fixed x , const css_fixed y )
```

**Native result:** `css_fixed`.

**Форма вызова [`css_divide_fixed`](../document.lm2#L22864):**

```lm2
document\css\libcss\css_divide_fixed(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fpmath.h:55](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2565fef9f27072d1"></a>
## `css_error_to_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `c.css_error` | error code для преобразования |

```c
const char * css_error_to_string ( css_error error )
```

Преобразование значения ошибки libcss в string

Преобразование error code LibCSS в string

**Результат:** pointer на строковое представление ошибки или NULL, если неизвестно.

**Форма вызова [`css_error_to_string`](../document.lm2#L22573):**

```lm2
document\css\libcss\css_error_to_string(input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [errors.c:12](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/utils/errors.c#L12) · [errors.h:32](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/errors.h#L32) · [errors.h:33](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/errors.h#L33)


<a id="method-capi_eb8f485296e358af"></a>
## `css_float_to_fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_netsurf_extra_libcss_readonly_float_6bd86abe1c` | — |

```c
static inline css_fixed css_float_to_fixed ( const float a )
```

**Native result:** `css_fixed`.

**Форма вызова [`css_float_to_fixed`](../document.lm2#L22928):**

```lm2
document\css\libcss\css_float_to_fixed(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fpmath.h:94](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fd7a9b136d1567cb"></a>
## `css_font_face_count_srcs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font_face` | `c.lmx_netsurf_extra_libcss_readonly_css_font_face_241b4aced2` | Шрифт-лицо |
| `count` | `@c.uint32_t` | pointer на местоположение для получения результата |

```c
css_error css_font_face_count_srcs ( const css_font_face * font_face , uint32_t * count )
```

Получите количество потенциальных местоположений источников для шрифта.

**Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

**Форма вызова [`css_font_face_count_srcs`](../document.lm2#L23604):**

```lm2
document\css\libcss\css_font_face_count_srcs(input_font_face input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [font_face.c:144](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L144) · [font_face.h:60](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L60)


<a id="method-capi_724490157bf9407c"></a>
## `css_font_face_font_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font_face` | `c.lmx_netsurf_extra_libcss_readonly_css_font_face_241b4aced2` | — |

```c
uint8_t css_font_face_font_style ( const css_font_face * font_face )
```

Получите стиль шрифта для шрифта-face.

**Результат:** Стиль, как css_font_style_e

**Форма вызова [`css_font_face_font_style`](../document.lm2#L22888):**

```lm2
document\css\libcss\css_font_face_font_style(input_font_face)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [font_face.c:122](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L122) · [font_face.h:72](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L72)


<a id="method-capi_da5eb3a56742f09f"></a>
## `css_font_face_font_weight`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font_face` | `c.lmx_netsurf_extra_libcss_readonly_css_font_face_241b4aced2` | — |

```c
uint8_t css_font_face_font_weight ( const css_font_face * font_face )
```

Получите вес шрифта для шрифта-face.

**Результат:** Стиль, как css_font_weight_e

**Форма вызова [`css_font_face_font_weight`](../document.lm2#L22895):**

```lm2
document\css\libcss\css_font_face_font_weight(input_font_face)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [font_face.c:133](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L133) · [font_face.h:73](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L73)


<a id="method-capi_1371fe5a009f8cf8"></a>
## `css_font_face_get_font_family`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font_face` | `c.lmx_netsurf_extra_libcss_readonly_css_font_face_241b4aced2` | Шрифт-лицо |
| `font_family` | `@@c.lwc_string` | — |

```c
css_error css_font_face_get_font_family ( const css_font_face * font_face , lwc_string * * font_family )
```

Получить имя семейства шрифтов шрифта

**Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

**Форма вызова [`css_font_face_get_font_family`](../document.lm2#L23618):**

```lm2
document\css\libcss\css_font_face_get_font_family(input_font_face input_font_family)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [font_face.c:103](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L103) · [font_face.h:56](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L56)


<a id="method-capi_fc871ceb124df683"></a>
## `css_font_face_get_src`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font_face` | `c.lmx_netsurf_extra_libcss_readonly_css_font_face_241b4aced2` | Шрифт-лицо |
| `index` | `c.uint32_t` | index разыскиваемого источника. |
| `src` | `c.lmx_netsurf_extra_libcss_readonly_css_font_face_src_5db814b1de` | — |

```c
css_error css_font_face_get_src ( const css_font_face * font_face , uint32_t index , const css_font_face_src * * src )
```

Получить определенное местоположение источника из шрифта

**Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

**Форма вызова [`css_font_face_get_src`](../document.lm2#L23590):**

```lm2
document\css\libcss\css_font_face_get_src(input_font_face input_index input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [font_face.c:162](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L162) · [font_face.h:62](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L62)


<a id="method-capi_3972ad1227ba508b"></a>
## `css_font_face_src_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `c.lmx_netsurf_extra_libcss_readonly_css_font_face_src_028967ccf7` | Источник шрифта |

```c
css_font_face_format css_font_face_src_format ( const css_font_face_src * src )
```

Получите format шрифта для источника Font-face.

**Результат:** format, если он указан

**Форма вызова [`css_font_face_src_format`](../document.lm2#L22907):**

```lm2
document\css\libcss\css_font_face_src_format(input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [font_face.c:217](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L217) · [font_face.h:70](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L70)


<a id="method-capi_a9810ee4e1dd79d5"></a>
## `css_font_face_src_get_location`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `c.lmx_netsurf_extra_libcss_readonly_css_font_face_src_028967ccf7` | — |
| `location` | `@@c.lwc_string` | — |

```c
css_error css_font_face_src_get_location ( const css_font_face_src * src , lwc_string * * location )
```

Получите местоположение источника шрифта-face.

**Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

Примечание. type местоположения (локальный или URL) можно получить из css_font_face_src_location_type, а format шрифта (если указан) из css_font_face_src_format.

**Форма вызова [`css_font_face_src_get_location`](../document.lm2#L23632):**

```lm2
document\css\libcss\css_font_face_src_get_location(input_src input_location)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [font_face.c:182](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L182) · [font_face.h:65](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L65)


<a id="method-capi_b31beab700c08902"></a>
## `css_font_face_src_location_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `c.lmx_netsurf_extra_libcss_readonly_css_font_face_src_028967ccf7` | Источник шрифта |

```c
css_font_face_location_type css_font_face_src_location_type ( const css_font_face_src * src )
```

Получите type местоположения для источника шрифта-face.

**Результат:** type местоположения

**Форма вызова [`css_font_face_src_location_type`](../document.lm2#L22918):**

```lm2
document\css\libcss\css_font_face_src_location_type(input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [font_face.c:205](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L205) · [font_face.h:68](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L68)


<a id="method-capi_d727ee68b3b0352c"></a>
## `css_int_to_fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_netsurf_extra_libcss_readonly_int_8569929f9f` | — |

```c
static inline css_fixed css_int_to_fixed ( const int a )
```

**Native result:** `css_fixed`.

**Форма вызова [`css_int_to_fixed`](../document.lm2#L22938):**

```lm2
document\css\libcss\css_int_to_fixed(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fpmath.h:81](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L81)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a90a59527bc0641"></a>
## `css_libcss_node_data_handler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handler` | `@c.css_select_handler` | Обработчик выбора vtable |
| `action` | `c.css_node_data_action` | type действия узла. |
| `pw` | `@` | Данные клиента |
| `node` | `@` | Узел DOM для получения данных |
| `clone_node` | `@` | Клонировать узел, или NULL |
| `libcss_node_data` | `@` | Данные узла (не NULL) |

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

**Форма вызова [`css_libcss_node_data_handler`](../document.lm2#L23818):**

```lm2
document\css\libcss\css_libcss_node_data_handler(input_handler input_action input_pw input_node input_clone_node input_libcss_node_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:183](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L183) · [select.h:171](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L171) · [select.h:198](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L198)


<a id="method-capi_e27868817aafe0c4"></a>
## `css_multiply_fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_netsurf_extra_libcss_readonly_css_fixed_292fdf4677` | — |
| `y` | `c.lmx_netsurf_extra_libcss_readonly_css_fixed_292fdf4677` | — |

```c
static inline css_fixed css_multiply_fixed ( const css_fixed x , const css_fixed y )
```

**Native result:** `css_fixed`.

**Форма вызова [`css_multiply_fixed`](../document.lm2#L22870):**

```lm2
document\css\libcss\css_multiply_fixed(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fpmath.h:68](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a6202453d30e45bb"></a>
## `css_round_fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `c.css_fixed` | [in] Значение, которое необходимо округлить. |

```c
static inline css_fixed css_round_fixed ( css_fixed value )
```

Округлите значение css_fixed до ближайшего целого числа.

Значения в пределах 0.5 от F_MAX округляются в меньшую сторону, чтобы избежать переполнения.

**Результат:** Значение округляется до целого числа.

**Форма вызова [`css_round_fixed`](../document.lm2#L22585):**

```lm2
document\css\libcss\css_round_fixed(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fpmath.h:157](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L157) · [fpmath.h:165](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L165)


<a id="method-capi_dc9481c01608de7d"></a>
## `css_select_ctx_append_sheet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.css_select_ctx` | context для добавления |
| `sheet` | `c.lmx_netsurf_extra_libcss_readonly_css_stylesheet_ff17308da6` | Лист для добавления |
| `origin` | `c.css_origin` | Происхождение листа |
| `media` | `c.lmx_netsurf_extra_libcss_readonly_char_bf6e16c899` | Медиа-string для таблицы стилей |

```c
css_error css_select_ctx_append_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet , css_origin origin , const char * media )
```

Добавить таблицу стилей в context выбора

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_ctx_append_sheet`](../document.lm2#L23684):**

```lm2
document\css\libcss\css_select_ctx_append_sheet(input_ctx input_sheet input_origin input_media)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:300](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L300) · [select.h:205](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L205)


<a id="method-capi_e44b4587256a2cb8"></a>
## `css_select_ctx_count_sheets`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.css_select_ctx` | context для рассмотрения |
| `count` | `@c.uint32_t` | pointer на место для получения количества листов |

```c
css_error css_select_ctx_count_sheets ( css_select_ctx * ctx , uint32_t * count )
```

Подсчитайте количество листов верхнего уровня в context выбора

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_ctx_count_sheets`](../document.lm2#L23796):**

```lm2
document\css\libcss\css_select_ctx_count_sheets(input_ctx input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:421](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L421) · [select.h:214](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L214)


<a id="method-capi_515eca50da17d0ac"></a>
## `css_select_ctx_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@@c.css_select_ctx` | pointer на местоположение для получения созданного context |

```c
css_error css_select_ctx_create ( css_select_ctx * * result )
```

Создайте context выбора

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_ctx_create`](../document.lm2#L24057):**

```lm2
document\css\libcss\css_select_ctx_create(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:234](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L234) · [select.h:202](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L202)


<a id="method-capi_162b0915aa5af4bf"></a>
## `css_select_ctx_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.css_select_ctx` | context, который нужно уничтожить |

```c
css_error css_select_ctx_destroy ( css_select_ctx * ctx )
```

Уничтожить context выбора

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_ctx_destroy`](../document.lm2#L23988):**

```lm2
document\css\libcss\css_select_ctx_destroy(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:270](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L270) · [select.h:203](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L203)


<a id="method-capi_68e8cb54a596970c"></a>
## `css_select_ctx_get_sheet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.css_select_ctx` | context для поиска |
| `index` | `c.uint32_t` | index в context для просмотра |
| `sheet` | `c.lmx_netsurf_extra_libcss_readonly_css_stylesheet_247197d1d1` | pointer на место получения листа |

```c
css_error css_select_ctx_get_sheet ( css_select_ctx * ctx , uint32_t index , const css_stylesheet * * sheet )
```

Получить лист из context выбора

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_ctx_get_sheet`](../document.lm2#L23734):**

```lm2
document\css\libcss\css_select_ctx_get_sheet(input_ctx input_index input_sheet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:438](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L438) · [select.h:215](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L215)


<a id="method-capi_af5f0b8f85d20410"></a>
## `css_select_ctx_insert_sheet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.css_select_ctx` | context для вставки |
| `sheet` | `c.lmx_netsurf_extra_libcss_readonly_css_stylesheet_ff17308da6` | Лист для вставки |
| `index` | `c.uint32_t` | index в context для вставки листа |
| `origin` | `c.css_origin` | Происхождение листа |
| `media` | `c.lmx_netsurf_extra_libcss_readonly_char_bf6e16c899` | Медиа-string для таблицы стилей |

```c
css_error css_select_ctx_insert_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet , uint32_t index , css_origin origin , const char * media )
```

Вставка таблицы стилей в context выбора

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_ctx_insert_sheet`](../document.lm2#L23704):**

```lm2
document\css\libcss\css_select_ctx_insert_sheet(input_ctx input_sheet input_index input_origin input_media)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:320](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L320) · [select.h:208](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L208)


<a id="method-capi_273e3251e86975fa"></a>
## `css_select_ctx_remove_sheet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.css_select_ctx` | context, из которого нужно удалить |
| `sheet` | `c.lmx_netsurf_extra_libcss_readonly_css_stylesheet_ff17308da6` | Лист для удаления |

```c
css_error css_select_ctx_remove_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet )
```

Удаление листа из context выбора

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_ctx_remove_sheet`](../document.lm2#L23718):**

```lm2
document\css\libcss\css_select_ctx_remove_sheet(input_ctx input_sheet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:387](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L387) · [select.h:211](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L211)


<a id="method-capi_df18c02f84a02de1"></a>
## `css_select_default_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.css_select_ctx` | context выбора (используется, чтобы избежать повторного создания значения по умолчанию) |
| `handler` | `@c.css_select_handler` | Таблица диспетчеризации function-обработчиков |
| `pw` | `@` | Персональные данные, специфичные для клиента, для function обработчика |
| `style` | `@@c.css_computed_style` | pointer на местоположение для получения стиля по умолчанию |

```c
css_error css_select_default_style ( css_select_ctx * ctx , css_select_handler * handler , void * pw , css_computed_style * * style )
```

Получите стиль по умолчанию, например. для анонимного блока подразумеваемого элемента

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_default_style`](../document.lm2#L23782):**

```lm2
document\css\libcss\css_select_default_style(input_ctx input_handler input_pw input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:498](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L498) · [select.h:218](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L218)


<a id="method-capi_4d55caf1b0213847"></a>
## `css_select_font_faces`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.css_select_ctx` | context выбора |
| `media` | `c.lmx_netsurf_extra_libcss_readonly_css_media_48a4f8d9ea` | Действующая в настоящее время медиа-спецификация |
| `unit_ctx` | `c.lmx_netsurf_extra_libcss_readonly_css_unit_ctx_d88adbf53f` | Текущий context преобразования единиц. |
| `font_family` | `@c.lwc_string` | Семейство шрифтов для поиска |
| `result` | `@@c.css_select_font_faces_results` | pointer на местоположение для получения результата |

```c
css_error css_select_font_faces ( css_select_ctx * ctx , const css_media * media , const css_unit_ctx * unit_ctx , lwc_string * font_family , css_select_font_faces_results * * result )
```

Поиск context выбора для определенных гарнитур шрифтов

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_font_faces`](../document.lm2#L23666):**

```lm2
document\css\libcss\css_select_font_faces(input_ctx input_media input_unit_ctx input_font_family input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:1557](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1557) · [select.h:228](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L228)


<a id="method-capi_a40eaf1db7860b35"></a>
## `css_select_font_faces_results_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `results` | `@c.css_select_font_faces_results` | Набор результатов для уничтожения |

```c
css_error css_select_font_faces_results_destroy ( css_select_font_faces_results * results )
```

Уничтожить набор результатов шрифта

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_font_faces_results_destroy`](../document.lm2#L24000):**

```lm2
document\css\libcss\css_select_font_faces_results_destroy(input_results)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:1670](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1670) · [select.h:233](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L233)


<a id="method-capi_8d24c22db59b6570"></a>
## `css_select_results_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `results` | `@c.css_select_results` | Набор результатов для уничтожения |

```c
css_error css_select_results_destroy ( css_select_results * results )
```

Уничтожить набор результатов выбора

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_select_results_destroy`](../document.lm2#L24012):**

```lm2
document\css\libcss\css_select_results_destroy(input_results)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:1534](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1534) · [select.h:226](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L226)


<a id="method-capi_0675c075dbb701ff"></a>
## `css_select_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.css_select_ctx` | context выбора для использования |
| `node` | `@` | Узел для выбора стиля |
| `unit_ctx` | `c.lmx_netsurf_extra_libcss_readonly_css_unit_ctx_d88adbf53f` | context для преобразования единиц длины. |
| `media` | `c.lmx_netsurf_extra_libcss_readonly_css_media_48a4f8d9ea` | Текущая активная спецификация носителя |
| `inline_style` | `c.lmx_netsurf_extra_libcss_readonly_css_stylesheet_ff17308da6` | Соответствующий встроенный стиль для узла или NULL. |
| `handler` | `@c.css_select_handler` | Таблица диспетчеризации function-обработчиков |
| `pw` | `@` | Персональные данные, специфичные для клиента, для function обработчика |
| `result` | `@@c.css_select_results` | pointer на местоположение для получения набора результатов |

```c
css_error css_select_style ( css_select_ctx * ctx , void * node , const css_unit_ctx * unit_ctx , const css_media * media , const css_stylesheet * inline_style , css_select_handler * handler , void * pw , css_select_results * * result )
```

Выберите стиль для данного узла

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

При вычислении стиля не делается никаких ссылок на стиль родительского узла. Таким образом, полученный вычисленный стиль не готов к немедленному использованию, поскольку некоторые свойства могут быть помечены как унаследованные.
Используйте css_computed_style_compose(), чтобы получить полностью вычисленный стиль.

Этот двухэтапный подход к вычислению стиля позволяет клиенту сохранять частично вычисленный стиль и эффективно обновлять полностью вычисленный стиль узла при изменении макета.

**Форма вызова [`css_select_style`](../document.lm2#L23764):**

```lm2
document\css\libcss\css_select_style(input_ctx input_node input_unit_ctx input_media input_inline_style input_handler input_pw input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [select.c:1233](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1233) · [select.h:221](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L221)


<a id="method-capi_c524fac499dafeeb"></a>
## `css_stylesheet_append_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@c.css_stylesheet` | Таблица стилей, в которую добавляются данные |
| `data` | `c.lmx_netsurf_extra_libcss_readonly_uint8_t_c8fbfd3d5a` | pointer на данные для добавления |
| `len` | `size_t` | Длина добавляемых данных в byte |

```c
css_error css_stylesheet_append_data ( css_stylesheet * sheet , const uint8_t * data , size_t len )
```

Добавить исходные данные в таблицу стилей

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_append_data`](../document.lm2#L23875):**

```lm2
document\css\libcss\css_stylesheet_append_data(input_sheet input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:306](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L306) · [stylesheet.h:142](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L142)


<a id="method-capi_8d68065ab8641ff8"></a>
## `css_stylesheet_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `params` | `c.lmx_netsurf_extra_libcss_readonly_css_stylesheet_params_be3517c9ed` | parameter таблицы стилей |
| `stylesheet` | `@@c.css_stylesheet` | pointer на место для получения таблицы стилей |

```c
css_error css_stylesheet_create ( const css_stylesheet_params * params , css_stylesheet * * stylesheet )
```

Создать таблицу стилей

**Результат:** CSS_OK при успехе, CSS_BADPARM при неверных parameter, CSS_NOMEM при нехватке memory

**Форма вызова [`css_stylesheet_create`](../document.lm2#L23646):**

```lm2
document\css\libcss\css_stylesheet_create(input_params input_stylesheet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:119](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L119) · [stylesheet.h:138](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L138)


<a id="method-capi_2b5b28013e80c753"></a>
## `css_stylesheet_data_done`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@c.css_stylesheet` | Таблица стилей, о которой идет речь |

```c
css_error css_stylesheet_data_done ( css_stylesheet * sheet )
```

Пометить, что были просмотрены последние данные таблицы стилей

**Результат:** CSS_OK в случае успеха, CSS_IMPORTS_PENDING, если ожидается импорт, в противном случае соответствующая ошибка

**Форма вызова [`css_stylesheet_data_done`](../document.lm2#L24038):**

```lm2
document\css\libcss\css_stylesheet_data_done(input_sheet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:326](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L326) · [stylesheet.h:144](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L144)


<a id="method-capi_ea5c46202801267a"></a>
## `css_stylesheet_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@c.css_stylesheet` | Таблица стилей, которую нужно уничтожить |

```c
css_error css_stylesheet_destroy ( css_stylesheet * sheet )
```

Уничтожить таблицу стилей

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_destroy`](../document.lm2#L24045):**

```lm2
document\css\libcss\css_stylesheet_destroy(input_sheet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:249](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L249) · [stylesheet.h:140](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L140)


<a id="method-capi_5dd3193ae10b4656"></a>
## `css_stylesheet_get_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@c.css_stylesheet` | Таблица стилей, которую следует учитывать |
| `disabled` | `@c.bool` | pointer на местоположение для получения отключенного состояния |

```c
css_error css_stylesheet_get_disabled ( css_stylesheet * sheet , bool * disabled )
```

Получить отключенный статус таблицы стилей

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_get_disabled`](../document.lm2#L23902):**

```lm2
document\css\libcss\css_stylesheet_get_disabled(input_sheet input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:550](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L550) · [stylesheet.h:158](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L158)


<a id="method-capi_9715894bede9ee21"></a>
## `css_stylesheet_get_language_level`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@c.css_stylesheet` | Таблица стилей для получения уровня языка |
| `level` | `@c.css_language_level` | pointer местоположения для получения уровня языка |

```c
css_error css_stylesheet_get_language_level ( css_stylesheet * sheet , css_language_level * level )
```

Получить уровень языка таблицы стилей

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_get_language_level`](../document.lm2#L23929):**

```lm2
document\css\libcss\css_stylesheet_get_language_level(input_sheet input_level)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:463](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L463) · [stylesheet.h:151](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L151)


<a id="method-capi_48c7077751189a02"></a>
## `css_stylesheet_get_title`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@c.css_stylesheet` | Таблица стилей, из которой нужно получить заголовок |
| `title` | `c.lmx_netsurf_extra_libcss_readonly_char_21bdf8b8bf` | pointer на местоположение, чтобы получить pointer на заголовок |

```c
css_error css_stylesheet_get_title ( css_stylesheet * sheet , const char * * title )
```

Получить заголовок, связанный с таблицей стилей

**Результат:** CSS_Ok в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_get_title`](../document.lm2#L23846):**

```lm2
document\css\libcss\css_stylesheet_get_title(input_sheet input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:498](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L498) · [stylesheet.h:154](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L154)


<a id="method-capi_dcd5aaa34bbe30e6"></a>
## `css_stylesheet_get_url`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@c.css_stylesheet` | Таблица стилей для получения URL из |
| `url` | `c.lmx_netsurf_extra_libcss_readonly_char_21bdf8b8bf` | pointer на местоположение для получения pointer на URL |

```c
css_error css_stylesheet_get_url ( css_stylesheet * sheet , const char * * url )
```

Получите URL, связанный с таблицей стилей.

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_get_url`](../document.lm2#L23859):**

```lm2
document\css\libcss\css_stylesheet_get_url(input_sheet input_url)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:481](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L481) · [stylesheet.h:153](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L153)


<a id="method-capi_bfa6e43f326a21d8"></a>
## `css_stylesheet_next_pending_import`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parent` | `@c.css_stylesheet` | Родительская таблица стилей |
| `url` | `@@c.lwc_string` | pointer на object, который будет заполнен деталями URL импортированной таблицы стилей (возможно, относительной). |

```c
css_error css_stylesheet_next_pending_import ( css_stylesheet * parent , lwc_string * * url )
```

Получить следующий ожидающий импорт для родительской таблицы стилей.

**Результат:** CSS_OK в случае успеха, CSS_INVALID, если не осталось ожидающих импорта

Клиент должен разрешить абсолютный URL импортированной таблицы стилей, используя родительский URL в качестве основы. Затем он должен получить импортированную таблицу стилей и полностью проанализировать ее, включая выборку любых таблиц стилей, которые он может импортировать. Полученный лист затем необходимо зарегистрировать у родителя с помощью css_stylesheet_register_import().

Затем клиент должен снова вызвать эту function, чтобы определить, есть ли дальнейшие импорты для родительской таблицы стилей, и, если да, обработать их, как описано выше.

Если клиент не может получить импортированную таблицу стилей, он должен зарегистрировать на ее месте пустую таблицу стилей с родительским элементом.

**Форма вызова [`css_stylesheet_next_pending_import`](../document.lm2#L23950):**

```lm2
document\css\libcss\css_stylesheet_next_pending_import(input_parent input_url)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:378](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L378) · [stylesheet.h:146](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L146)


<a id="method-capi_e9f2366b60474298"></a>
## `css_stylesheet_quirks_allowed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@c.css_stylesheet` | Таблица стилей, которую следует учитывать |
| `allowed` | `@c.bool` | — |

```c
css_error css_stylesheet_quirks_allowed ( css_stylesheet * sheet , bool * allowed )
```

Определите, разрешен ли необычный синтаксический анализ в таблице стилей.

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_quirks_allowed`](../document.lm2#L23889):**

```lm2
document\css\libcss\css_stylesheet_quirks_allowed(input_sheet input_allowed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:515](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L515) · [stylesheet.h:155](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L155)


<a id="method-capi_2b5c74fa3e4286fb"></a>
## `css_stylesheet_register_import`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parent` | `@c.css_stylesheet` | Родительская таблица стилей |
| `child` | `@c.css_stylesheet` | Импортированный лист |

```c
css_error css_stylesheet_register_import ( css_stylesheet * parent , css_stylesheet * child )
```

Зарегистрируйте импортированную таблицу стилей с ее родителем

**Результат:** CSS_OK в случае успеха, CSS_INVALID, если нет незавершенных импортов, в противном случае соответствующая ошибка.

Право собственности на импортированную таблицу стилей сохраняется за клиентом.

**Форма вызова [`css_stylesheet_register_import`](../document.lm2#L24027):**

```lm2
document\css\libcss\css_stylesheet_register_import(input_parent input_child)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:426](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L426) · [stylesheet.h:148](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L148)


<a id="method-capi_9c46cefc8d04c715"></a>
## `css_stylesheet_set_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@c.css_stylesheet` | Таблица стилей, которую нужно изменить |
| `disabled` | `c.bool` | Новое отключенное состояние |

```c
css_error css_stylesheet_set_disabled ( css_stylesheet * sheet , bool disabled )
```

Установить отключенное состояние таблицы стилей

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_set_disabled`](../document.lm2#L23832):**

```lm2
document\css\libcss\css_stylesheet_set_disabled(input_sheet input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:567](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L567) · [stylesheet.h:159](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L159)


<a id="method-capi_722bc72dad943bde"></a>
## `css_stylesheet_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@c.css_stylesheet` | Лист для рассмотрения |
| `size` | `@size_t` | pointer на местоположение для получения количества byte |

```c
css_error css_stylesheet_size ( css_stylesheet * sheet , size_t * size )
```

Определить резидентный размер таблицы стилей в memory

**Результат:** CSS_OK об успехе.

Примечание. Возвращаемый размер не будет включать размер встроенных string или импортированных таблиц стилей.

**Форма вызова [`css_stylesheet_size`](../document.lm2#L23964):**

```lm2
document\css\libcss\css_stylesheet_size(input_sheet input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:586](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L586) · [stylesheet.h:161](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L161)


<a id="method-capi_8643f22bc690e4db"></a>
## `css_stylesheet_used_quirks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheet` | `@c.css_stylesheet` | Таблица стилей, которую следует учитывать |
| `quirks` | `@c.bool` | pointer на местоположение, чтобы получить необычность |

```c
css_error css_stylesheet_used_quirks ( css_stylesheet * sheet , bool * quirks )
```

Определите, использовался ли необычный синтаксический анализ в таблице стилей.

**Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`css_stylesheet_used_quirks`](../document.lm2#L23915):**

```lm2
document\css\libcss\css_stylesheet_used_quirks(input_sheet input_quirks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stylesheet.c:533](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L533) · [stylesheet.h:156](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L156)


<a id="method-capi_85192469cad7a517"></a>
## `css_subtract_fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_netsurf_extra_libcss_readonly_css_fixed_292fdf4677` | — |
| `y` | `c.lmx_netsurf_extra_libcss_readonly_css_fixed_292fdf4677` | — |

```c
static inline css_fixed css_subtract_fixed ( const css_fixed x , const css_fixed y )
```

**Native result:** `css_fixed`.

**Форма вызова [`css_subtract_fixed`](../document.lm2#L22876):**

```lm2
document\css\libcss\css_subtract_fixed(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fpmath.h:42](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d0b443b616874540"></a>
## `css_unit_css2device_px`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `css_pixels` | `c.lmx_netsurf_extra_libcss_readonly_css_fixed_292fdf4677` | [in] Длина в CSS-пикселях. |
| `device_dpi` | `c.lmx_netsurf_extra_libcss_readonly_css_fixed_292fdf4677` | [in] Устройство точек на дюйм. |

```c
static inline css_fixed css_unit_css2device_px ( const css_fixed css_pixels , const css_fixed device_dpi )
```

Преобразование пикселей CSS в физические пиксели.

**Результат:** Длина в пикселях устройства.

**Форма вызова [`css_unit_css2device_px`](../document.lm2#L22834):**

```lm2
document\css\libcss\css_unit_css2device_px(input_css_pixels input_device_dpi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unit.h:78](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L78) · [unit.h:85](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L85)


<a id="method-capi_c3a1d57d79f9b47b"></a>
## `css_unit_device2css_px`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `device_pixels` | `c.lmx_netsurf_extra_libcss_readonly_css_fixed_292fdf4677` | [in] Длина в физических пикселях. |
| `device_dpi` | `c.lmx_netsurf_extra_libcss_readonly_css_fixed_292fdf4677` | [in] Устройство точек на дюйм. |

```c
static inline css_fixed css_unit_device2css_px ( const css_fixed device_pixels , const css_fixed device_dpi )
```

Преобразуйте пиксели устройства в пиксели CSS.

**Результат:** Длина в CSS-пикселях.

**Форма вызова [`css_unit_device2css_px`](../document.lm2#L22847):**

```lm2
document\css\libcss\css_unit_device2css_px(input_device_pixels input_device_dpi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unit.h:92](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L92) · [unit.h:99](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L99)


<a id="method-capi_f95ceeafdd355ee3"></a>
## `css_unit_font_size_len2pt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | [in] Стиль для выполнения преобразования или NULL. |
| `ctx` | `c.lmx_netsurf_extra_libcss_readonly_css_unit_ctx_d88adbf53f` | [in] context преобразования единиц длины. |
| `length` | `c.lmx_netsurf_extra_libcss_readonly_css_fixed_292fdf4677` | [in] Длина для преобразования. |
| `unit` | `c.lmx_netsurf_extra_libcss_readonly_css_unit_59eba540cd` | [in] Текущая единица длины. |

```c
css_fixed css_unit_font_size_len2pt ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )
```

Преобразуйте длину в точки (pt).

Экспортированная function, описанная в libcss/unit.h.

**Результат:** Длина в пунктах.

**Форма вызова [`css_unit_font_size_len2pt`](../document.lm2#L23363):**

```lm2
document\css\libcss\css_unit_font_size_len2pt(input_style input_ctx input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unit.c:118](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L118) · [unit.h:106](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L106) · [unit.h:115](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L115)


<a id="method-capi_e74ac8ef874528e5"></a>
## `css_unit_len2css_px`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | [in] Стиль для выполнения преобразования или NULL. |
| `ctx` | `c.lmx_netsurf_extra_libcss_readonly_css_unit_ctx_d88adbf53f` | [in] context преобразования единиц длины. |
| `length` | `c.lmx_netsurf_extra_libcss_readonly_css_fixed_292fdf4677` | [in] Длина для преобразования. |
| `unit` | `c.lmx_netsurf_extra_libcss_readonly_css_unit_59eba540cd` | [in] Текущая единица длины. |

```c
css_fixed css_unit_len2css_px ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )
```

Преобразуйте длину в пиксели CSS.

Экспортированная function, описанная в libcss/unit.h.

**Результат:** Длина в пикселях CSS.

**Форма вызова [`css_unit_len2css_px`](../document.lm2#L23373):**

```lm2
document\css\libcss\css_unit_len2css_px(input_style input_ctx input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unit.c:337](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L337) · [unit.h:121](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L121) · [unit.h:130](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L130)


<a id="method-capi_56f39ee9b76e6ffc"></a>
## `css_unit_len2device_px`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_netsurf_extra_libcss_readonly_css_computed_style_758ca43eef` | [in] Стиль для выполнения преобразования или NULL. |
| `ctx` | `c.lmx_netsurf_extra_libcss_readonly_css_unit_ctx_d88adbf53f` | [in] context преобразования единиц длины. |
| `length` | `c.lmx_netsurf_extra_libcss_readonly_css_fixed_292fdf4677` | [in] Длина для преобразования. |
| `unit` | `c.lmx_netsurf_extra_libcss_readonly_css_unit_59eba540cd` | [in] Текущая единица длины. |

```c
css_fixed css_unit_len2device_px ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )
```

Преобразуйте длину в пиксели устройства.

Экспортированная function, описанная в libcss/unit.h.

**Результат:** Длина в пикселях устройства.

**Форма вызова [`css_unit_len2device_px`](../document.lm2#L23383):**

```lm2
document\css\libcss\css_unit_len2device_px(input_style input_ctx input_length input_unit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unit.c:357](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L357) · [unit.h:136](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L136) · [unit.h:145](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L145)
