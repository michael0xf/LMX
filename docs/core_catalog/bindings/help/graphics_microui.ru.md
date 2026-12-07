# graphics:microui — справка по методам

Закреплённая версия исходников: `0850aba86095`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_cd5612ad9db98577"></a>
## `mu_begin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |

```c
void mu_begin ( mu_Context * ctx )
```

**Native result:** `void`.

**Форма вызова [`mu_begin`](../ui.lm2#L657):**

```lm2
ui\microui\mu_begin(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:221](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L221)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec41f61be4d8bbee"></a>
## `mu_begin_panel_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `name` | `c.lmx_graphics_microui_readonly_char_15b1f747a3` | — |
| `opt` | `int` | — |

```c
void mu_begin_panel_ex ( mu_Context * ctx , const char * name , int opt )
```

**Native result:** `void`.

**Форма вызова [`mu_begin_panel_ex`](../ui.lm2#L170):**

```lm2
ui\microui\mu_begin_panel_ex(input_ctx input_name input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:293](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L293)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f2c7a678beb9097"></a>
## `mu_begin_popup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `name` | `c.lmx_graphics_microui_readonly_char_15b1f747a3` | — |

```c
int mu_begin_popup ( mu_Context * ctx , const char * name )
```

**Native result:** `int`.

**Форма вызова [`mu_begin_popup`](../ui.lm2#L61):**

```lm2
ui\microui\mu_begin_popup(input_ctx input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:291](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L291)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a37f6f91a932946"></a>
## `mu_begin_treenode_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `label` | `c.lmx_graphics_microui_readonly_char_15b1f747a3` | — |
| `opt` | `int` | — |

```c
int mu_begin_treenode_ex ( mu_Context * ctx , const char * label , int opt )
```

**Native result:** `int`.

**Форма вызова [`mu_begin_treenode_ex`](../ui.lm2#L151):**

```lm2
ui\microui\mu_begin_treenode_ex(input_ctx input_label input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:286](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L286)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b96ef646545a947b"></a>
## `mu_begin_window_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `title` | `c.lmx_graphics_microui_readonly_char_15b1f747a3` | — |
| `rect` | `c.mu_Rect` | — |
| `opt` | `int` | — |

```c
int mu_begin_window_ex ( mu_Context * ctx , const char * title , mu_Rect rect , int opt )
```

**Native result:** `int`.

**Форма вызова [`mu_begin_window_ex`](../ui.lm2#L120):**

```lm2
ui\microui\mu_begin_window_ex(input_ctx input_title input_rect input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:288](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L288)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b37e0f4a1dcce090"></a>
## `mu_bring_to_front`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `cnt` | `@c.mu_Container` | — |

```c
void mu_bring_to_front ( mu_Context * ctx , mu_Container * cnt )
```

**Native result:** `void`.

**Форма вызова [`mu_bring_to_front`](../ui.lm2#L498):**

```lm2
ui\microui\mu_bring_to_front(input_ctx input_cnt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:233](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L233)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb254a3d1f6ce65d"></a>
## `mu_button_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `label` | `c.lmx_graphics_microui_readonly_char_15b1f747a3` | — |
| `icon` | `int` | — |
| `opt` | `int` | — |

```c
int mu_button_ex ( mu_Context * ctx , const char * label , int icon , int opt )
```

**Native result:** `int`.

**Форма вызова [`mu_button_ex`](../ui.lm2#L186):**

```lm2
ui\microui\mu_button_ex(input_ctx input_label input_icon input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:279](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L279)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_05763b940ffc14fe"></a>
## `mu_check_clip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `r` | `c.mu_Rect` | — |

```c
int mu_check_clip ( mu_Context * ctx , mu_Rect r )
```

**Native result:** `int`.

**Форма вызова [`mu_check_clip`](../ui.lm2#L300):**

```lm2
ui\microui\mu_check_clip(input_ctx input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:230](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L230)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_45100e8e7c3ae024"></a>
## `mu_checkbox`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `label` | `c.lmx_graphics_microui_readonly_char_15b1f747a3` | — |
| `state` | `@int` | — |

```c
int mu_checkbox ( mu_Context * ctx , const char * label , int * state )
```

**Native result:** `int`.

**Форма вызова [`mu_checkbox`](../ui.lm2#L200):**

```lm2
ui\microui\mu_checkbox(input_ctx input_label input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:280](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L280)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b443fcf4cc0970b5"></a>
## `mu_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `int` | — |
| `g` | `int` | — |
| `b` | `int` | — |
| `a` | `int` | — |

```c
mu_Color mu_color ( int r , int g , int b , int a )
```

**Native result:** `mu_Color`.

**Форма вызова [`mu_color`](../ui.lm2#L23):**

```lm2
ui\microui\mu_color(input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:218](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L218)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ccba02d05aeb0903"></a>
## `mu_draw_box`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `rect` | `c.mu_Rect` | — |
| `color` | `c.mu_Color` | — |

```c
void mu_draw_box ( mu_Context * ctx , mu_Rect rect , mu_Color color )
```

**Native result:** `void`.

**Форма вызова [`mu_draw_box`](../ui.lm2#L340):**

```lm2
ui\microui\mu_draw_box(input_ctx input_rect input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:251](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L251)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c527178352816c4"></a>
## `mu_draw_control_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `id` | `c.mu_Id` | — |
| `rect` | `c.mu_Rect` | — |
| `colorid` | `int` | — |
| `opt` | `int` | — |

```c
void mu_draw_control_frame ( mu_Context * ctx , mu_Id id , mu_Rect rect , int colorid , int opt )
```

**Native result:** `void`.

**Форма вызова [`mu_draw_control_frame`](../ui.lm2#L288):**

```lm2
ui\microui\mu_draw_control_frame(input_ctx input_id input_rect input_colorid input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:263](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L263)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5d789809e7c95ec"></a>
## `mu_draw_control_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `str` | `c.lmx_graphics_microui_readonly_char_15b1f747a3` | — |
| `rect` | `c.mu_Rect` | — |
| `colorid` | `int` | — |
| `opt` | `int` | — |

```c
void mu_draw_control_text ( mu_Context * ctx , const char * str , mu_Rect rect , int colorid , int opt )
```

**Native result:** `void`.

**Форма вызова [`mu_draw_control_text`](../ui.lm2#L137):**

```lm2
ui\microui\mu_draw_control_text(input_ctx input_str input_rect input_colorid input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:264](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L264)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c87d5671af99e7ed"></a>
## `mu_draw_icon`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `id` | `int` | — |
| `rect` | `c.mu_Rect` | — |
| `color` | `c.mu_Color` | — |

```c
void mu_draw_icon ( mu_Context * ctx , int id , mu_Rect rect , mu_Color color )
```

**Native result:** `void`.

**Форма вызова [`mu_draw_icon`](../ui.lm2#L427):**

```lm2
ui\microui\mu_draw_icon(input_ctx input_id input_rect input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:253](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L253)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f31eaa7dc8c1e50"></a>
## `mu_draw_rect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `rect` | `c.mu_Rect` | — |
| `color` | `c.mu_Color` | — |

```c
void mu_draw_rect ( mu_Context * ctx , mu_Rect rect , mu_Color color )
```

**Native result:** `void`.

**Форма вызова [`mu_draw_rect`](../ui.lm2#L347):**

```lm2
ui\microui\mu_draw_rect(input_ctx input_rect input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:250](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L250)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f5f7940de6338f7"></a>
## `mu_draw_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `font` | `c.mu_Font` | — |
| `str` | `c.lmx_graphics_microui_readonly_char_15b1f747a3` | — |
| `len` | `int` | — |
| `pos` | `c.mu_Vec2` | — |
| `color` | `c.mu_Color` | — |

```c
void mu_draw_text ( mu_Context * ctx , mu_Font font , const char * str , int len , mu_Vec2 pos , mu_Color color )
```

**Native result:** `void`.

**Форма вызова [`mu_draw_text`](../ui.lm2#L245):**

```lm2
ui\microui\mu_draw_text(input_ctx input_font input_str input_len input_pos input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:252](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L252)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5aec43c5e9520547"></a>
## `mu_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |

```c
void mu_end ( mu_Context * ctx )
```

**Native result:** `void`.

**Форма вызова [`mu_end`](../ui.lm2#L662):**

```lm2
ui\microui\mu_end(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:222](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L222)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_534a833699627fa8"></a>
## `mu_end_panel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |

```c
void mu_end_panel ( mu_Context * ctx )
```

**Native result:** `void`.

**Форма вызова [`mu_end_panel`](../ui.lm2#L667):**

```lm2
ui\microui\mu_end_panel(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:294](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L294)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_78bd37124d0e84ff"></a>
## `mu_end_popup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |

```c
void mu_end_popup ( mu_Context * ctx )
```

**Native result:** `void`.

**Форма вызова [`mu_end_popup`](../ui.lm2#L672):**

```lm2
ui\microui\mu_end_popup(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:292](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L292)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d8c8b7ec74853b0a"></a>
## `mu_end_treenode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |

```c
void mu_end_treenode ( mu_Context * ctx )
```

**Native result:** `void`.

**Форма вызова [`mu_end_treenode`](../ui.lm2#L677):**

```lm2
ui\microui\mu_end_treenode(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:287](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L287)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c3ba45c0ba43af6"></a>
## `mu_end_window`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |

```c
void mu_end_window ( mu_Context * ctx )
```

**Native result:** `void`.

**Форма вызова [`mu_end_window`](../ui.lm2#L682):**

```lm2
ui\microui\mu_end_window(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:289](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L289)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_461d2d4ceb40b242"></a>
## `mu_get_clip_rect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |

```c
mu_Rect mu_get_clip_rect ( mu_Context * ctx )
```

**Native result:** `mu_Rect`.

**Форма вызова [`mu_get_clip_rect`](../ui.lm2#L635):**

```lm2
ui\microui\mu_get_clip_rect(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:229](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L229)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d263b1f54cb7ebdf"></a>
## `mu_get_container`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `name` | `c.lmx_graphics_microui_readonly_char_15b1f747a3` | — |

```c
mu_Container * mu_get_container ( mu_Context * ctx , const char * name )
```

**Native result:** `mu_Container *`.

**Форма вызова [`mu_get_container`](../ui.lm2#L72):**

```lm2
ui\microui\mu_get_container(input_ctx input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:232](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L232)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3759cab1bd9548c"></a>
## `mu_get_current_container`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |

```c
mu_Container * mu_get_current_container ( mu_Context * ctx )
```

**Native result:** `mu_Container *`.

**Форма вызова [`mu_get_current_container`](../ui.lm2#L649):**

```lm2
ui\microui\mu_get_current_container(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:231](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L231)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e77b5d299ed23b20"></a>
## `mu_get_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `data` | `c.lmx_graphics_microui_readonly_void_e80c4e068c` | — |
| `size` | `int` | — |

```c
mu_Id mu_get_id ( mu_Context * ctx , const void * data , int size )
```

**Native result:** `mu_Id`.

**Форма вызова [`mu_get_id`](../ui.lm2#L214):**

```lm2
ui\microui\mu_get_id(input_ctx input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:224](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L224)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db951bd3d78f0130"></a>
## `mu_header_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `label` | `c.lmx_graphics_microui_readonly_char_15b1f747a3` | — |
| `opt` | `int` | — |

```c
int mu_header_ex ( mu_Context * ctx , const char * label , int opt )
```

**Native result:** `int`.

**Форма вызова [`mu_header_ex`](../ui.lm2#L158):**

```lm2
ui\microui\mu_header_ex(input_ctx input_label input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:285](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L285)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1369b8d08ade99f6"></a>
## `mu_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |

```c
void mu_init ( mu_Context * ctx )
```

**Native result:** `void`.

**Форма вызова [`mu_init`](../ui.lm2#L687):**

```lm2
ui\microui\mu_init(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:220](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L220)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eedd50edf66365f2"></a>
## `mu_input_keydown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `key` | `int` | — |

```c
void mu_input_keydown ( mu_Context * ctx , int key )
```

**Native result:** `void`.

**Форма вызова [`mu_input_keydown`](../ui.lm2#L381):**

```lm2
ui\microui\mu_input_keydown(input_ctx input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:243](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L243)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_042c8cf174be87d0"></a>
## `mu_input_keyup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `key` | `int` | — |

```c
void mu_input_keyup ( mu_Context * ctx , int key )
```

**Native result:** `void`.

**Форма вызова [`mu_input_keyup`](../ui.lm2#L387):**

```lm2
ui\microui\mu_input_keyup(input_ctx input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:244](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L244)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8613e02d94caf006"></a>
## `mu_input_mousedown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `x` | `int` | — |
| `y` | `int` | — |
| `btn` | `int` | — |

```c
void mu_input_mousedown ( mu_Context * ctx , int x , int y , int btn )
```

**Native result:** `void`.

**Форма вызова [`mu_input_mousedown`](../ui.lm2#L479):**

```lm2
ui\microui\mu_input_mousedown(input_ctx input_x input_y input_btn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:240](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L240)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d0c0b2ac3a89ace"></a>
## `mu_input_mousemove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `x` | `int` | — |
| `y` | `int` | — |

```c
void mu_input_mousemove ( mu_Context * ctx , int x , int y )
```

========================================================================= * обработчики ввода *=========================================================================

**Native result:** `void`.

**Форма вызова [`mu_input_mousemove`](../ui.lm2#L457):**

```lm2
ui\microui\mu_input_mousemove(input_ctx input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.c:376](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L376) · [microui.h:239](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L239)


<a id="method-capi_82c3ed0e056e3cf9"></a>
## `mu_input_mouseup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `x` | `int` | — |
| `y` | `int` | — |
| `btn` | `int` | — |

```c
void mu_input_mouseup ( mu_Context * ctx , int x , int y , int btn )
```

**Native result:** `void`.

**Форма вызова [`mu_input_mouseup`](../ui.lm2#L487):**

```lm2
ui\microui\mu_input_mouseup(input_ctx input_x input_y input_btn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:241](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L241)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_02fc9a66167c1c0b"></a>
## `mu_input_scroll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `x` | `int` | — |
| `y` | `int` | — |

```c
void mu_input_scroll ( mu_Context * ctx , int x , int y )
```

**Native result:** `void`.

**Форма вызова [`mu_input_scroll`](../ui.lm2#L464):**

```lm2
ui\microui\mu_input_scroll(input_ctx input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:242](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L242)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9337684adb90e6e7"></a>
## `mu_input_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `text` | `c.lmx_graphics_microui_readonly_char_15b1f747a3` | — |

```c
void mu_input_text ( mu_Context * ctx , const char * text )
```

**Native result:** `void`.

**Форма вызова [`mu_input_text`](../ui.lm2#L92):**

```lm2
ui\microui\mu_input_text(input_ctx input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:245](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L245)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7d8e27ce63444cab"></a>
## `mu_label`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `text` | `c.lmx_graphics_microui_readonly_char_15b1f747a3` | — |

```c
void mu_label ( mu_Context * ctx , const char * text )
```

**Native result:** `void`.

**Форма вызова [`mu_label`](../ui.lm2#L98):**

```lm2
ui\microui\mu_label(input_ctx input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:278](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L278)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d64874a26056620f"></a>
## `mu_layout_begin_column`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |

```c
void mu_layout_begin_column ( mu_Context * ctx )
```

**Native result:** `void`.

**Форма вызова [`mu_layout_begin_column`](../ui.lm2#L692):**

```lm2
ui\microui\mu_layout_begin_column(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:258](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L258)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_69e944b2876d0f5c"></a>
## `mu_layout_end_column`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |

```c
void mu_layout_end_column ( mu_Context * ctx )
```

**Native result:** `void`.

**Форма вызова [`mu_layout_end_column`](../ui.lm2#L697):**

```lm2
ui\microui\mu_layout_end_column(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:259](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L259)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa663b6afbd37dc8"></a>
## `mu_layout_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `height` | `int` | — |

```c
void mu_layout_height ( mu_Context * ctx , int height )
```

**Native result:** `void`.

**Форма вызова [`mu_layout_height`](../ui.lm2#L371):**

```lm2
ui\microui\mu_layout_height(input_ctx input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:257](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L257)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9de6aa3e7a91dd8d"></a>
## `mu_layout_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |

```c
mu_Rect mu_layout_next ( mu_Context * ctx )
```

**Native result:** `mu_Rect`.

**Форма вызова [`mu_layout_next`](../ui.lm2#L640):**

```lm2
ui\microui\mu_layout_next(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:261](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L261)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d0157644497f8dfb"></a>
## `mu_layout_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `items` | `int` | — |
| `widths` | `c.lmx_graphics_microui_readonly_int_7b6929b461` | — |
| `height` | `int` | — |

```c
void mu_layout_row ( mu_Context * ctx , int items , const int * widths , int height )
```

**Native result:** `void`.

**Форма вызова [`mu_layout_row`](../ui.lm2#L412):**

```lm2
ui\microui\mu_layout_row(input_ctx input_items input_widths input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:255](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L255)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dcddca99f811ef86"></a>
## `mu_layout_set_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `r` | `c.mu_Rect` | — |
| `relative` | `int` | — |

```c
void mu_layout_set_next ( mu_Context * ctx , mu_Rect r , int relative )
```

**Native result:** `void`.

**Форма вызова [`mu_layout_set_next`](../ui.lm2#L360):**

```lm2
ui\microui\mu_layout_set_next(input_ctx input_r input_relative)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:260](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L260)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bbe8a353d1a86430"></a>
## `mu_layout_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `width` | `int` | — |

```c
void mu_layout_width ( mu_Context * ctx , int width )
```

**Native result:** `void`.

**Форма вызова [`mu_layout_width`](../ui.lm2#L397):**

```lm2
ui\microui\mu_layout_width(input_ctx input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:256](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L256)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c0803dc311e54d6c"></a>
## `mu_mouse_over`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `rect` | `c.mu_Rect` | — |

```c
int mu_mouse_over ( mu_Context * ctx , mu_Rect rect )
```

**Native result:** `int`.

**Форма вызова [`mu_mouse_over`](../ui.lm2#L311):**

```lm2
ui\microui\mu_mouse_over(input_ctx input_rect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:265](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L265)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9f68b93aeeb0db4e"></a>
## `mu_next_command`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `cmd` | `@@c.mu_Command` | — |

```c
int mu_next_command ( mu_Context * ctx , mu_Command * * cmd )
```

**Native result:** `int`.

**Форма вызова [`mu_next_command`](../ui.lm2#L625):**

```lm2
ui\microui\mu_next_command(input_ctx input_cmd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:248](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L248)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_583ebf2abbe13ba1"></a>
## `mu_number_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `value` | `@c.mu_Real` | — |
| `step` | `c.mu_Real` | — |
| `fmt` | `c.lmx_graphics_microui_readonly_char_15b1f747a3` | — |
| `opt` | `int` | — |

```c
int mu_number_ex ( mu_Context * ctx , mu_Real * value , mu_Real step , const char * fmt , int opt )
```

**Native result:** `int`.

**Форма вызова [`mu_number_ex`](../ui.lm2#L555):**

```lm2
ui\microui\mu_number_ex(input_ctx input_value input_step input_fmt input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:284](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L284)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bacfa7b7bef63452"></a>
## `mu_open_popup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `name` | `c.lmx_graphics_microui_readonly_char_15b1f747a3` | — |

```c
void mu_open_popup ( mu_Context * ctx , const char * name )
```

**Native result:** `void`.

**Форма вызова [`mu_open_popup`](../ui.lm2#L82):**

```lm2
ui\microui\mu_open_popup(input_ctx input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:290](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L290)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ba51ec2cbb04ab7"></a>
## `mu_pool_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `items` | `@c.mu_PoolItem` | — |
| `len` | `int` | — |
| `id` | `c.mu_Id` | — |

```c
int mu_pool_get ( mu_Context * ctx , mu_PoolItem * items , int len , mu_Id id )
```

**Native result:** `int`.

**Форма вызова [`mu_pool_get`](../ui.lm2#L527):**

```lm2
ui\microui\mu_pool_get(input_ctx input_items input_len input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:236](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L236)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e65f834d74a240c"></a>
## `mu_pool_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `items` | `@c.mu_PoolItem` | — |
| `len` | `int` | — |
| `id` | `c.mu_Id` | — |

```c
int mu_pool_init ( mu_Context * ctx , mu_PoolItem * items , int len , mu_Id id )
```

========================================================================= * пул *=========================================================================

**Native result:** `int`.

**Форма вызова [`mu_pool_init`](../ui.lm2#L537):**

```lm2
ui\microui\mu_pool_init(input_ctx input_items input_len input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.c:342](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L342) · [microui.h:235](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L235)


<a id="method-capi_0345c61b95e44f04"></a>
## `mu_pool_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `items` | `@c.mu_PoolItem` | — |
| `idx` | `int` | — |

```c
void mu_pool_update ( mu_Context * ctx , mu_PoolItem * items , int idx )
```

**Native result:** `void`.

**Форма вызова [`mu_pool_update`](../ui.lm2#L511):**

```lm2
ui\microui\mu_pool_update(input_ctx input_items input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:237](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L237)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e40bc8f105fa114f"></a>
## `mu_pop_clip_rect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |

```c
void mu_pop_clip_rect ( mu_Context * ctx )
```

**Native result:** `void`.

**Форма вызова [`mu_pop_clip_rect`](../ui.lm2#L702):**

```lm2
ui\microui\mu_pop_clip_rect(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:228](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L228)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b3284adfe27f1ea"></a>
## `mu_pop_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |

```c
void mu_pop_id ( mu_Context * ctx )
```

**Native result:** `void`.

**Форма вызова [`mu_pop_id`](../ui.lm2#L707):**

```lm2
ui\microui\mu_pop_id(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:226](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L226)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df4e3077e5acb394"></a>
## `mu_push_clip_rect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `rect` | `c.mu_Rect` | — |

```c
void mu_push_clip_rect ( mu_Context * ctx , mu_Rect rect )
```

**Native result:** `void`.

**Форма вызова [`mu_push_clip_rect`](../ui.lm2#L321):**

```lm2
ui\microui\mu_push_clip_rect(input_ctx input_rect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:227](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L227)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07cc2a8d0a5d8757"></a>
## `mu_push_command`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `type` | `int` | — |
| `size` | `int` | — |

```c
mu_Command * mu_push_command ( mu_Context * ctx , int type , int size )
```

========================================================================= * список команд *=========================================================================

**Native result:** `mu_Command *`.

**Форма вызова [`mu_push_command`](../ui.lm2#L443):**

```lm2
ui\microui\mu_push_command(input_ctx input_type input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.c:423](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L423) · [microui.h:247](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L247)


<a id="method-capi_7665d6b05cc96eb8"></a>
## `mu_push_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `data` | `c.lmx_graphics_microui_readonly_void_e80c4e068c` | — |
| `size` | `int` | — |

```c
void mu_push_id ( mu_Context * ctx , const void * data , int size )
```

**Native result:** `void`.

**Форма вызова [`mu_push_id`](../ui.lm2#L226):**

```lm2
ui\microui\mu_push_id(input_ctx input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:225](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L225)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6601e60ce9e2b712"></a>
## `mu_rect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `int` | — |
| `y` | `int` | — |
| `w` | `int` | — |
| `h` | `int` | — |

```c
mu_Rect mu_rect ( int x , int y , int w , int h )
```

**Native result:** `mu_Rect`.

**Форма вызова [`mu_rect`](../ui.lm2#L49):**

```lm2
ui\microui\mu_rect(input_x input_y input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:217](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L217)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_237fcdcb8275707e"></a>
## `mu_set_clip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `rect` | `c.mu_Rect` | — |

```c
void mu_set_clip ( mu_Context * ctx , mu_Rect rect )
```

**Native result:** `void`.

**Форма вызова [`mu_set_clip`](../ui.lm2#L327):**

```lm2
ui\microui\mu_set_clip(input_ctx input_rect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:249](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L249)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df77cc2472027e23"></a>
## `mu_set_focus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `id` | `c.mu_Id` | — |

```c
void mu_set_focus ( mu_Context * ctx , mu_Id id )
```

**Native result:** `void`.

**Форма вызова [`mu_set_focus`](../ui.lm2#L256):**

```lm2
ui\microui\mu_set_focus(input_ctx input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:223](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L223)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f31ff2ffb4c9cfce"></a>
## `mu_slider_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `value` | `@c.mu_Real` | — |
| `low` | `c.mu_Real` | — |
| `high` | `c.mu_Real` | — |
| `step` | `c.mu_Real` | — |
| `fmt` | `c.lmx_graphics_microui_readonly_char_15b1f747a3` | — |
| `opt` | `int` | — |

```c
int mu_slider_ex ( mu_Context * ctx , mu_Real * value , mu_Real low , mu_Real high , mu_Real step , const char * fmt , int opt )
```

**Native result:** `int`.

**Форма вызова [`mu_slider_ex`](../ui.lm2#L577):**

```lm2
ui\microui\mu_slider_ex(input_ctx input_value input_low input_high input_step input_fmt input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:283](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L283)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e5782e156d4eac67"></a>
## `mu_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `text` | `c.lmx_graphics_microui_readonly_char_15b1f747a3` | — |

```c
void mu_text ( mu_Context * ctx , const char * text )
```

**Native result:** `void`.

**Форма вызова [`mu_text`](../ui.lm2#L104):**

```lm2
ui\microui\mu_text(input_ctx input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:277](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L277)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e01993f4208da50f"></a>
## `mu_textbox_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `buf` | `@char` | — |
| `bufsz` | `int` | — |
| `opt` | `int` | — |

```c
int mu_textbox_ex ( mu_Context * ctx , char * buf , int bufsz , int opt )
```

**Native result:** `int`.

**Форма вызова [`mu_textbox_ex`](../ui.lm2#L613):**

```lm2
ui\microui\mu_textbox_ex(input_ctx input_buf input_bufsz input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:282](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L282)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a03f7d932efd4b6"></a>
## `mu_textbox_raw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `buf` | `@char` | — |
| `bufsz` | `int` | — |
| `id` | `c.mu_Id` | — |
| `r` | `c.mu_Rect` | — |
| `opt` | `int` | — |

```c
int mu_textbox_raw ( mu_Context * ctx , char * buf , int bufsz , mu_Id id , mu_Rect r , int opt )
```

**Native result:** `int`.

**Форма вызова [`mu_textbox_raw`](../ui.lm2#L597):**

```lm2
ui\microui\mu_textbox_raw(input_ctx input_buf input_bufsz input_id input_r input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:281](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L281)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d89900f84e1126cc"></a>
## `mu_update_control`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@c.mu_Context` | — |
| `id` | `c.mu_Id` | — |
| `rect` | `c.mu_Rect` | — |
| `opt` | `int` | — |

```c
void mu_update_control ( mu_Context * ctx , mu_Id id , mu_Rect rect , int opt )
```

**Native result:** `void`.

**Форма вызова [`mu_update_control`](../ui.lm2#L271):**

```lm2
ui\microui\mu_update_control(input_ctx input_id input_rect input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:266](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L266)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b7eb576f0330764"></a>
## `mu_vec2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `int` | — |
| `y` | `int` | — |

```c
mu_Vec2 mu_vec2 ( int x , int y )
```

**Native result:** `mu_Vec2`.

**Форма вызова [`mu_vec2`](../ui.lm2#L34):**

```lm2
ui\microui\mu_vec2(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microui.h:216](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L216)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
