# netsurf_extra:libdom — справка по методам

Закреплённая версия исходников: `0.4.2`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_0dbb77b8862760f5"></a>
## `dom__html_select_element_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `select` | `dom_html_select_element *` | Параметр исходного C-объявления. |
| `ele` | `struct dom_html_element *` | Параметр исходного C-объявления. |
| `before` | `struct dom_html_element *` | Параметр исходного C-объявления. |

```c
dom_exception dom__html_select_element_add ( dom_html_select_element * select , struct dom_html_element * ele , struct dom_html_element * before )
```

function

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom__html_select_element_add(select := input_select; ele := input_ele; before := input_before)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:636](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L636) · [html_select_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L75) · [html_select_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L76)


<a id="method-capi_30e61df7138c4ddc"></a>
## `dom__html_select_element_get_options`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | object элемента |
| `col` | `struct dom_html_options_collection * *` | Возвращенный object коллекции |

```c
dom_exception dom__html_select_element_get_options ( dom_html_select_element * ele , struct dom_html_options_collection * * col )
```

Коллекция элементов OPTION этого элемента

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom__html_select_element_get_options(ele := input_ele; col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:476](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L476) · [html_select_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L43)


<a id="method-capi_26eda91c0dfe246a"></a>
## `dom_attr_get_bool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `dom_attr *` | object атрибута |
| `value` | `bool *` | Возвращаемое значение |

```c
dom_exception dom_attr_get_bool ( dom_attr * a , bool * value )
```

Получите значение bool этого атрибута.

**Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является атрибутом bool.

**Форма вызова:**

```lm2
document\dom\libdom\dom_attr_get_bool(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.c:332](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L332) · [attr.h:142](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L142)


<a id="method-capi_3d8a68f74dfa1983"></a>
## `dom_attr_get_integer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `dom_attr *` | object атрибута |
| `value` | `uint32_t *` | Возвращаемое значение |

```c
dom_exception dom_attr_get_integer ( dom_attr * a , uint32_t * value )
```

Получить integer значение этого атрибута

**Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является integer атрибутом.

**Форма вызова:**

```lm2
document\dom\libdom\dom_attr_get_integer(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.c:198](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L198) · [attr.h:138](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L138)


<a id="method-capi_e566f430eee3ffd6"></a>
## `dom_attr_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `attr` | `struct dom_attr *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_attr_get_name ( struct dom_attr * attr , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_attr_get_name(attr := input_attr; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c3e374991e68880"></a>
## `dom_attr_get_owner_element`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `attr` | `struct dom_attr *` | Параметр исходного C-объявления. |
| `result` | `struct dom_element * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_attr_get_owner_element ( struct dom_attr * attr , struct dom_element * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_attr_get_owner_element(attr := input_attr; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_95c13a912ab02a0f"></a>
## `dom_attr_get_schema_type_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `attr` | `struct dom_attr *` | Параметр исходного C-объявления. |
| `result` | `struct dom_type_info * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_attr_get_schema_type_info ( struct dom_attr * attr , struct dom_type_info * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_attr_get_schema_type_info(attr := input_attr; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3c5182171d499ee1"></a>
## `dom_attr_get_short`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `dom_attr *` | object атрибута |
| `value` | `unsigned short *` | Возвращаемое значение |

```c
dom_exception dom_attr_get_short ( dom_attr * a , unsigned short * value )
```

Получить короткое значение этого атрибута

**Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является коротким атрибутом.

**Форма вызова:**

```lm2
document\dom\libdom\dom_attr_get_short(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.c:265](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L265) · [attr.h:140](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L140)


<a id="method-capi_6862d2f09e1f662a"></a>
## `dom_attr_get_specified`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `attr` | `struct dom_attr *` | Параметр исходного C-объявления. |
| `result` | `bool *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_attr_get_specified ( struct dom_attr * attr , bool * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_attr_get_specified(attr := input_attr; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_122ba09db486eb7e"></a>
## `dom_attr_get_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `dom_attr *` | Узел атрибута |

```c
dom_attr_type dom_attr_get_type ( dom_attr * a )
```

Ниже приведены API-интерфейсы нашей реализации.

Эти API определены для того, чтобы в HTML и других модулях DOM были некоторые атрибуты, type которых не DOMString, а uint32_t или boolean. Для этих type атрибутов клиенты должны вызвать один из следующих API, чтобы установить его.

При создании узла Attr его type не задан, и его можно преобразовать в любой из четырех type. Как только type будет зафиксирован вызовом любого из четырех
API:
dom_attr_set_value
dom_attr_set_integer
dom_attr_set_short
dom_attr_set_bool
it нельзя изменить в будущем.

Для атрибутов целого/короткого type/bool мы не предоставляем их строковое представление, поэтому при вызове dom_attr_get_value для этих трех type узлов атрибутов вы всегда будете получать пустой dom_string.
Если вы хотите что-то сделать с узлом Attr, вы должны сначала узнать его type, вызвав dom_attr_get_type, прежде чем вы решите вызывать другие function dom_attr_get_*.

Получить type узла Attr

**Результат:** type

**Форма вызова:**

```lm2
document\dom\libdom\dom_attr_get_type(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.c:187](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L187) · [attr.h:113](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L113) · [attr.h:137](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L137)


<a id="method-capi_db536aeacf2af203"></a>
## `dom_attr_get_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `attr` | `struct dom_attr *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_attr_get_value ( struct dom_attr * attr , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_attr_get_value(attr := input_attr; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_091c9d78e3d5f3a2"></a>
## `dom_attr_is_id`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `attr` | `struct dom_attr *` | Параметр исходного C-объявления. |
| `result` | `bool *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_attr_is_id ( struct dom_attr * attr , bool * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_attr_is_id(attr := input_attr; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1845c03f8e4e9029"></a>
## `dom_attr_mark_readonly`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `dom_attr *` | Атрибут |

```c
void dom_attr_mark_readonly ( dom_attr * a )
```

Сделать узел атрибута доступным только для чтения

Установите узел как атрибут только для чтения.

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_attr_mark_readonly(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.c:399](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L399) · [attr.h:144](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L144) · [attr.h:145](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L145)


<a id="method-capi_9769bedb3c881030"></a>
## `dom_attr_set_bool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `dom_attr *` | object атрибута |
| `value` | `bool` | Новое значение |

```c
dom_exception dom_attr_set_bool ( dom_attr * a , bool value )
```

Установите значение bool этого атрибута.

**Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является атрибутом bool, DOM_NO_MODIFICATION_ALLOWED_ERR, если ::a доступен только для чтения.

**Форма вызова:**

```lm2
document\dom\libdom\dom_attr_set_bool(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.c:351](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L351) · [attr.h:143](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L143)


<a id="method-capi_492120e30e7467f5"></a>
## `dom_attr_set_integer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `dom_attr *` | object атрибута |
| `value` | `uint32_t` | Новое значение |

```c
dom_exception dom_attr_set_integer ( dom_attr * a , uint32_t value )
```

Установите integer значение этого атрибута

**Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является integer атрибутом, DOM_NO_MODIFICATION_ALLOWED_ERR, если ::a доступен только для чтения.

**Форма вызова:**

```lm2
document\dom\libdom\dom_attr_set_integer(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.c:217](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L217) · [attr.h:139](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L139)


<a id="method-capi_06a654ef9aee50c1"></a>
## `dom_attr_set_short`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `dom_attr *` | object атрибута |
| `value` | `unsigned short` | Новое значение |

```c
dom_exception dom_attr_set_short ( dom_attr * a , unsigned short value )
```

Установите короткое значение этого атрибута

**Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является коротким атрибутом, DOM_NO_MODIFICATION_ALLOWED_ERR, если ::a доступен только для чтения.

**Форма вызова:**

```lm2
document\dom\libdom\dom_attr_set_short(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.c:284](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L284) · [attr.h:141](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L141)


<a id="method-capi_c632eba367b2900d"></a>
## `dom_attr_set_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `attr` | `struct dom_attr *` | Параметр исходного C-объявления. |
| `value` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_attr_set_value ( struct dom_attr * attr , dom_string * value )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_attr_set_value(attr := input_attr; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d6d073720039507"></a>
## `dom_characterdata_append_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cdata` | `struct dom_characterdata *` | Параметр исходного C-объявления. |
| `data` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_characterdata_append_data ( struct dom_characterdata * cdata , dom_string * data )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_characterdata_append_data(cdata := input_cdata; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [characterdata.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_94f5e5c5ccb9a247"></a>
## `dom_characterdata_delete_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cdata` | `struct dom_characterdata *` | Параметр исходного C-объявления. |
| `offset` | `uint32_t` | Параметр исходного C-объявления. |
| `count` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_characterdata_delete_data ( struct dom_characterdata * cdata , uint32_t offset , uint32_t count )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_characterdata_delete_data(cdata := input_cdata; offset := input_offset; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [characterdata.h:107](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0af4432eb7753e86"></a>
## `dom_characterdata_get_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cdata` | `struct dom_characterdata *` | Параметр исходного C-объявления. |
| `data` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_characterdata_get_data ( struct dom_characterdata * cdata , dom_string * * data )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_characterdata_get_data(cdata := input_cdata; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [characterdata.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1194f2b573e84593"></a>
## `dom_characterdata_get_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cdata` | `struct dom_characterdata *` | Параметр исходного C-объявления. |
| `length` | `dom_ulong *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_characterdata_get_length ( struct dom_characterdata * cdata , dom_ulong * length )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_characterdata_get_length(cdata := input_cdata; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [characterdata.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d64ac7982c61ce89"></a>
## `dom_characterdata_insert_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cdata` | `struct dom_characterdata *` | Параметр исходного C-объявления. |
| `offset` | `uint32_t` | Параметр исходного C-объявления. |
| `data` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_characterdata_insert_data ( struct dom_characterdata * cdata , uint32_t offset , dom_string * data )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_characterdata_insert_data(cdata := input_cdata; offset := input_offset; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [characterdata.h:97](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f46d35ec78ba941"></a>
## `dom_characterdata_replace_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cdata` | `struct dom_characterdata *` | Параметр исходного C-объявления. |
| `offset` | `uint32_t` | Параметр исходного C-объявления. |
| `count` | `uint32_t` | Параметр исходного C-объявления. |
| `data` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_characterdata_replace_data ( struct dom_characterdata * cdata , uint32_t offset , uint32_t count , dom_string * data )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_characterdata_replace_data(cdata := input_cdata; offset := input_offset; count := input_count; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [characterdata.h:118](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e0c709e54be2d98"></a>
## `dom_characterdata_set_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cdata` | `struct dom_characterdata *` | Параметр исходного C-объявления. |
| `data` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_characterdata_set_data ( struct dom_characterdata * cdata , dom_string * data )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_characterdata_set_data(cdata := input_cdata; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [characterdata.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5678a36a5da6eeb7"></a>
## `dom_characterdata_substring_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cdata` | `struct dom_characterdata *` | Параметр исходного C-объявления. |
| `offset` | `uint32_t` | Параметр исходного C-объявления. |
| `count` | `uint32_t` | Параметр исходного C-объявления. |
| `data` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_characterdata_substring_data ( struct dom_characterdata * cdata , uint32_t offset , uint32_t count , dom_string * * data )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_characterdata_substring_data(cdata := input_cdata; offset := input_offset; count := input_count; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [characterdata.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f653a5e9efb81b41"></a>
## `dom_document_adopt_node`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `struct dom_node * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_adopt_node ( struct dom_document * doc , struct dom_node * node , struct dom_node * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_adopt_node(doc := input_doc; node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:415](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L415)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ddc4f6b345b30f69"></a>
## `dom_document_create_attribute`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_attr * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_create_attribute ( struct dom_document * doc , dom_string * name , struct dom_attr * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_create_attribute(doc := input_doc; name := input_name; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:230](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L230)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a2028d0e47ba53fb"></a>
## `dom_document_create_attribute_ns`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `namespace` | `dom_string *` | Параметр исходного C-объявления. |
| `qname` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_attr * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_create_attribute_ns ( struct dom_document * doc , dom_string * namespace , dom_string * qname , struct dom_attr * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_create_attribute_ns(doc := input_doc; namespace := input_namespace; qname := input_qname; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:288](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L288)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8bd5fdfe3b73597a"></a>
## `dom_document_create_cdata_section`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `data` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_cdata_section * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_create_cdata_section ( struct dom_document * doc , dom_string * data , struct dom_cdata_section * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_create_cdata_section(doc := input_doc; data := input_data; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:205](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L205)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98fc7a2ee51d86b5"></a>
## `dom_document_create_comment`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `data` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_comment * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_create_comment ( struct dom_document * doc , dom_string * data , struct dom_comment * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_create_comment(doc := input_doc; data := input_data; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:194](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L194)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9b60990a77d2353f"></a>
## `dom_document_create_document_fragment`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `result` | `struct dom_document_fragment * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_create_document_fragment ( struct dom_document * doc , struct dom_document_fragment * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_create_document_fragment(doc := input_doc; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:172](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L172)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1851bbb85c0840cf"></a>
## `dom_document_create_element`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `tag_name` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_element * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_create_element ( struct dom_document * doc , dom_string * tag_name , struct dom_element * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_create_element(doc := input_doc; tag_name := input_tag_name; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:161](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L161)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f247e4be0e7e1059"></a>
## `dom_document_create_element_ns`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `namespace` | `dom_string *` | Параметр исходного C-объявления. |
| `qname` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_element * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_create_element_ns ( struct dom_document * doc , dom_string * namespace , dom_string * qname , struct dom_element * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_create_element_ns(doc := input_doc; namespace := input_namespace; qname := input_qname; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:275](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L275)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4263f8b82ae56667"></a>
## `dom_document_create_entity_reference`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_entity_reference * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_create_entity_reference ( struct dom_document * doc , dom_string * name , struct dom_entity_reference * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_create_entity_reference(doc := input_doc; name := input_name; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:241](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L241)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d6e868d2ac76a12"></a>
## `dom_document_create_processing_instruction`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `target` | `dom_string *` | Параметр исходного C-объявления. |
| `data` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_processing_instruction * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_create_processing_instruction ( struct dom_document * doc , dom_string * target , dom_string * data , struct dom_processing_instruction * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_create_processing_instruction(doc := input_doc; target := input_target; data := input_data; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:216](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L216)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_71d1970be4014ea5"></a>
## `dom_document_create_text_node`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `data` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_text * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_create_text_node ( struct dom_document * doc , dom_string * data , struct dom_text * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_create_text_node(doc := input_doc; data := input_data; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:183](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L183)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0fada98327dd9abe"></a>
## `dom_document_get_doctype`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `result` | `struct dom_document_type * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_get_doctype ( struct dom_document * doc , struct dom_document_type * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_get_doctype(doc := input_doc; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:133](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L133)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1bf897f0e0832027"></a>
## `dom_document_get_document_element`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `result` | `struct dom_element * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_get_document_element ( struct dom_document * doc , struct dom_element * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_get_document_element(doc := input_doc; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:151](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9ee7995830edae0"></a>
## `dom_document_get_dom_config`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `result` | `struct dom_configuration * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_get_dom_config ( struct dom_document * doc , struct dom_configuration * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_get_dom_config(doc := input_doc; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:424](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L424)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c598ba829fec7a78"></a>
## `dom_document_get_element_by_id`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `id` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_element * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_get_element_by_id ( struct dom_document * doc , dom_string * id , struct dom_element * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_get_element_by_id(doc := input_doc; id := input_id; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:312](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L312)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3678ac13be0273d7"></a>
## `dom_document_get_elements_by_tag_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `tagname` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_nodelist * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_get_elements_by_tag_name ( struct dom_document * doc , dom_string * tagname , struct dom_nodelist * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_get_elements_by_tag_name(doc := input_doc; tagname := input_tagname; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:253](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L253)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b33e7599c79e20e"></a>
## `dom_document_get_elements_by_tag_name_ns`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `namespace` | `dom_string *` | Параметр исходного C-объявления. |
| `localname` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_nodelist * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_get_elements_by_tag_name_ns ( struct dom_document * doc , dom_string * namespace , dom_string * localname , struct dom_nodelist * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_get_elements_by_tag_name_ns(doc := input_doc; namespace := input_namespace; localname := input_localname; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L300)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cae7e7e37a15303e"></a>
## `dom_document_get_implementation`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `result` | `dom_implementation * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_get_implementation ( struct dom_document * doc , dom_implementation * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_get_implementation(doc := input_doc; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:142](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L142)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e4bf9ae39c65aa6"></a>
## `dom_document_get_input_encoding`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_get_input_encoding ( struct dom_document * doc , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_get_input_encoding(doc := input_doc; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:323](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L323)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1ebfcbe4a5ad8a3"></a>
## `dom_document_get_quirks_mode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_document *` | Параметр исходного C-объявления. |
| `result` | `dom_document_quirks_mode *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_get_quirks_mode ( dom_document * doc , dom_document_quirks_mode * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_get_quirks_mode(doc := input_doc; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:453](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L453)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6efa0295ddc79b0e"></a>
## `dom_document_get_strict_error_checking`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `result` | `bool *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_get_strict_error_checking ( struct dom_document * doc , bool * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_get_strict_error_checking(doc := input_doc; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:377](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L377)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_255d1a837001c499"></a>
## `dom_document_get_uri`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_get_uri ( struct dom_document * doc , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_get_uri(doc := input_doc; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:397](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L397)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b67da83fdb406b51"></a>
## `dom_document_get_xml_encoding`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_get_xml_encoding ( struct dom_document * doc , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_get_xml_encoding(doc := input_doc; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:332](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L332)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8400e25db2c1d57"></a>
## `dom_document_get_xml_standalone`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `result` | `bool *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_get_xml_standalone ( struct dom_document * doc , bool * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_get_xml_standalone(doc := input_doc; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:341](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L341)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_67077679e279ca23"></a>
## `dom_document_get_xml_version`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_get_xml_version ( struct dom_document * doc , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_get_xml_version(doc := input_doc; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:359](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L359)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7204e295937a1fcf"></a>
## `dom_document_import_node`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `deep` | `bool` | Параметр исходного C-объявления. |
| `result` | `struct dom_node * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_import_node ( struct dom_document * doc , struct dom_node * node , bool deep , struct dom_node * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_import_node(doc := input_doc; node := input_node; deep := input_deep; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:265](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L265)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ebbf5e7047cfd6d0"></a>
## `dom_document_normalize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_normalize ( struct dom_document * doc )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_normalize(doc := input_doc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:433](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L433)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b157ca2889c79eee"></a>
## `dom_document_rename_node`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `namespace` | `dom_string *` | Параметр исходного C-объявления. |
| `qname` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_node * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_rename_node ( struct dom_document * doc , struct dom_node * node , dom_string * namespace , dom_string * qname , struct dom_node * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_rename_node(doc := input_doc; node := input_node; namespace := input_namespace; qname := input_qname; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:440](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L440)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d9925e1343040494"></a>
## `dom_document_set_quirks_mode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_document *` | Параметр исходного C-объявления. |
| `quirks` | `dom_document_quirks_mode` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_set_quirks_mode ( dom_document * doc , dom_document_quirks_mode quirks )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_set_quirks_mode(doc := input_doc; quirks := input_quirks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:462](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L462)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e118e5a4d721a82e"></a>
## `dom_document_set_strict_error_checking`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `strict` | `bool` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_set_strict_error_checking ( struct dom_document * doc , bool strict )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_set_strict_error_checking(doc := input_doc; strict := input_strict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:387](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L387)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d4ea939e7bf0e3f1"></a>
## `dom_document_set_uri`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `uri` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_set_uri ( struct dom_document * doc , dom_string * uri )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_set_uri(doc := input_doc; uri := input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:406](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L406)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3d47652c366015f"></a>
## `dom_document_set_xml_standalone`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `standalone` | `bool` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_set_xml_standalone ( struct dom_document * doc , bool standalone )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_set_xml_standalone(doc := input_doc; standalone := input_standalone)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:350](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L350)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a7ceae207b74be8"></a>
## `dom_document_set_xml_version`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `struct dom_document *` | Параметр исходного C-объявления. |
| `version` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_set_xml_version ( struct dom_document * doc , dom_string * version )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_set_xml_version(doc := input_doc; version := input_version)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:368](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L368)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2cc7b6e4246aa76e"></a>
## `dom_document_type_get_entities`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc_type` | `struct dom_document_type *` | Параметр исходного C-объявления. |
| `result` | `struct dom_namednodemap * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_type_get_entities ( struct dom_document_type * doc_type , struct dom_namednodemap * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_type_get_entities(doc_type := input_doc_type; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document_type.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ed9678d10db7a547"></a>
## `dom_document_type_get_internal_subset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc_type` | `struct dom_document_type *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_type_get_internal_subset ( struct dom_document_type * doc_type , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_type_get_internal_subset(doc_type := input_doc_type; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document_type.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e3dc42a6f6df72fa"></a>
## `dom_document_type_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc_type` | `struct dom_document_type *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_type_get_name ( struct dom_document_type * doc_type , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_type_get_name(doc_type := input_doc_type; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document_type.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a73cc3ddfe24f92d"></a>
## `dom_document_type_get_notations`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc_type` | `struct dom_document_type *` | Параметр исходного C-объявления. |
| `result` | `struct dom_namednodemap * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_type_get_notations ( struct dom_document_type * doc_type , struct dom_namednodemap * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_type_get_notations(doc_type := input_doc_type; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document_type.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5833d6487a7f1125"></a>
## `dom_document_type_get_public_id`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc_type` | `struct dom_document_type *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_type_get_public_id ( struct dom_document_type * doc_type , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_type_get_public_id(doc_type := input_doc_type; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document_type.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ee51f25d9647870c"></a>
## `dom_document_type_get_system_id`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc_type` | `struct dom_document_type *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_document_type_get_system_id ( struct dom_document_type * doc_type , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_document_type_get_system_id(doc_type := input_doc_type; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document_type.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63b27f49a256f409"></a>
## `dom_element_get_attribute`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |
| `value` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_get_attribute ( struct dom_element * element , dom_string * name , dom_string * * value )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_get_attribute(element := input_element; name := input_name; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_506af204a507df65"></a>
## `dom_element_get_attribute_node`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_attr * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_get_attribute_node ( struct dom_element * element , dom_string * name , struct dom_attr * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_get_attribute_node(element := input_element; name := input_name; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:139](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a779cd9203e83f6d"></a>
## `dom_element_get_attribute_node_ns`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `namespace` | `dom_string *` | Параметр исходного C-объявления. |
| `localname` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_attr * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_get_attribute_node_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , struct dom_attr * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_get_attribute_node_ns(element := input_element; namespace := input_namespace; localname := input_localname; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:224](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L224)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb9371a2e72ae775"></a>
## `dom_element_get_attribute_ns`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `namespace` | `dom_string *` | Параметр исходного C-объявления. |
| `localname` | `dom_string *` | Параметр исходного C-объявления. |
| `value` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_get_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , dom_string * * value )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_get_attribute_ns(element := input_element; namespace := input_namespace; localname := input_localname; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:186](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L186)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_97674c07cd1f7721"></a>
## `dom_element_get_classes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `classes` | `lwc_string * * *` | Параметр исходного C-объявления. |
| `n_classes` | `uint32_t *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_get_classes ( struct dom_element * element , lwc_string * * * classes , uint32_t * n_classes )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_get_classes(element := input_element; classes := input_classes; n_classes := input_n_classes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:327](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L327)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e7d4e7f1bedd051d"></a>
## `dom_element_get_elements_by_tag_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_nodelist * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_get_elements_by_tag_name ( struct dom_element * element , dom_string * name , struct dom_nodelist * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_get_elements_by_tag_name(element := input_element; name := input_name; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:174](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L174)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_178471c2c100863d"></a>
## `dom_element_get_elements_by_tag_name_ns`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `namespace` | `dom_string *` | Параметр исходного C-объявления. |
| `localname` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_nodelist * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_get_elements_by_tag_name_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , struct dom_nodelist * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_get_elements_by_tag_name_ns(element := input_element; namespace := input_namespace; localname := input_localname; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:249](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L249)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55fff20364cef41d"></a>
## `dom_element_get_schema_type_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `result` | `struct dom_type_info * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_get_schema_type_info ( struct dom_element * element , struct dom_type_info * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_get_schema_type_info(element := input_element; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:282](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L282)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f891be09c8fdb3a9"></a>
## `dom_element_get_tag_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_get_tag_name ( struct dom_element * element , dom_string * * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_get_tag_name(element := input_element; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e133bc47d52fd59"></a>
## `dom_element_has_attribute`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `bool *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_has_attribute ( struct dom_element * element , dom_string * name , bool * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_has_attribute(element := input_element; name := input_name; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:261](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L261)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a1592bf093689cb"></a>
## `dom_element_has_attribute_ns`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `namespace` | `dom_string *` | Параметр исходного C-объявления. |
| `localname` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `bool *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_has_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , bool * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_has_attribute_ns(element := input_element; namespace := input_namespace; localname := input_localname; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:271](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L271)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d6bc549fae862c4b"></a>
## `dom_element_has_class`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `name` | `lwc_string *` | Параметр исходного C-объявления. |
| `match` | `bool *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_has_class ( struct dom_element * element , lwc_string * name , bool * match )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_has_class(element := input_element; name := input_name; match := input_match)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:338](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L338)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fab0ecfb28b3dca3"></a>
## `dom_element_named_ancestor_node`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_element *` | Элемент, который следует учитывать |
| `name` | `lwc_string *` | Имя узла для поиска |
| `ancestor` | `dom_element * *` | pointer на место получения узла. |

```c
dom_exception dom_element_named_ancestor_node ( dom_element * element , lwc_string * name , dom_element * * ancestor )
```

function для реализации некоторых callback выбора libcss. Обратите внимание, что они не принимают ссылку на возвращаемый элемент, поэтому они называются UNSAFE, если вам требуется, чтобы возвращаемый элемент продолжал существовать после следующего раза, когда DOM получит возможность измениться.

Получить именованный родительский узел

Вызывающая сторона несет ответственность за отмену возврата возвращаемого узла.

**Результат:** DOM_NO_ERR.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_named_ancestor_node(element := input_element; name := input_name; ancestor := input_ancestor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.c:1232](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/element.c#L1232) · [element.h:349](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L349) · [element.h:353](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L353)


<a id="method-capi_777111b93bb54270"></a>
## `dom_element_named_parent_node`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_element *` | Элемент, который следует учитывать |
| `name` | `lwc_string *` | Имя узла для поиска |
| `parent` | `dom_element * *` | pointer на местоположение для получения pointer узла |

```c
dom_exception dom_element_named_parent_node ( dom_element * element , lwc_string * name , dom_element * * parent )
```

Получить именованный родительский узел

Вызывающая сторона несет ответственность за отмену возврата возвращаемого узла.

**Результат:** DOM_NO_ERR.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_named_parent_node(element := input_element; name := input_name; parent := input_parent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.c:1264](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/element.c#L1264) · [element.h:355](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L355)


<a id="method-capi_33c5b23bb0129325"></a>
## `dom_element_parent_node`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_element *` | Элемент, который следует учитывать |
| `parent` | `dom_element * *` | pointer на местоположение для получения pointer узла |

```c
dom_exception dom_element_parent_node ( dom_element * element , dom_element * * parent )
```

Получить именованный родительский узел

Вызывающая сторона несет ответственность за отмену возврата возвращаемого узла.

**Результат:** DOM_NO_ERR.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_parent_node(element := input_element; parent := input_parent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.c:1296](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/element.c#L1296) · [element.h:357](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L357)


<a id="method-capi_7ad16409dcfd34ee"></a>
## `dom_element_remove_attribute`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_remove_attribute ( struct dom_element * element , dom_string * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_remove_attribute(element := input_element; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:130](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_77a855e42aa6513a"></a>
## `dom_element_remove_attribute_node`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `attr` | `struct dom_attr *` | Параметр исходного C-объявления. |
| `result` | `struct dom_attr * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_remove_attribute_node ( struct dom_element * element , struct dom_attr * attr , struct dom_attr * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_remove_attribute_node(element := input_element; attr := input_attr; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:161](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L161)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4610e6cd31d21006"></a>
## `dom_element_remove_attribute_ns`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `namespace` | `dom_string *` | Параметр исходного C-объявления. |
| `localname` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_remove_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_remove_attribute_ns(element := input_element; namespace := input_namespace; localname := input_localname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:211](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L211)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d065530cba1f768"></a>
## `dom_element_set_attribute`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |
| `value` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_set_attribute ( struct dom_element * element , dom_string * name , dom_string * value )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_set_attribute(element := input_element; name := input_name; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4802ee0d0c1a0a1"></a>
## `dom_element_set_attribute_node`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `attr` | `struct dom_attr *` | Параметр исходного C-объявления. |
| `result` | `struct dom_attr * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_set_attribute_node ( struct dom_element * element , struct dom_attr * attr , struct dom_attr * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_set_attribute_node(element := input_element; attr := input_attr; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L150)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d754cc492c3e88c7"></a>
## `dom_element_set_attribute_node_ns`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `attr` | `struct dom_attr *` | Параметр исходного C-объявления. |
| `result` | `struct dom_attr * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_set_attribute_node_ns ( struct dom_element * element , struct dom_attr * attr , struct dom_attr * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_set_attribute_node_ns(element := input_element; attr := input_attr; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:237](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L237)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d1b23f59e8844280"></a>
## `dom_element_set_attribute_ns`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `namespace` | `dom_string *` | Параметр исходного C-объявления. |
| `qname` | `dom_string *` | Параметр исходного C-объявления. |
| `value` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_set_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * qname , dom_string * value )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_set_attribute_ns(element := input_element; namespace := input_namespace; qname := input_qname; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:198](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L198)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_85765c2336835ef0"></a>
## `dom_element_set_id_attribute`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |
| `is_id` | `bool` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_set_id_attribute ( struct dom_element * element , dom_string * name , bool is_id )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_set_id_attribute(element := input_element; name := input_name; is_id := input_is_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:292](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L292)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_be09fde8d9fc661d"></a>
## `dom_element_set_id_attribute_node`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `id_attr` | `struct dom_attr *` | Параметр исходного C-объявления. |
| `is_id` | `bool` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_set_id_attribute_node ( struct dom_element * element , struct dom_attr * id_attr , bool is_id )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_set_id_attribute_node(element := input_element; id_attr := input_id_attr; is_id := input_is_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:315](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L315)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31ec81eed244b2f3"></a>
## `dom_element_set_id_attribute_ns`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_element *` | Параметр исходного C-объявления. |
| `namespace` | `dom_string *` | Параметр исходного C-объявления. |
| `localname` | `dom_string *` | Параметр исходного C-объявления. |
| `is_id` | `bool` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_element_set_id_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , bool is_id )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_element_set_id_attribute_ns(element := input_element; namespace := input_namespace; localname := input_localname; is_id := input_is_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:303](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L303)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_536dc7fd13111ce2"></a>
## `dom_event_listener_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handler` | `handle_event` | function событий |
| `pw` | `void *` | Частные данные |
| `listener` | `dom_event_listener * *` | Возвращенный EventListener |

```c
dom_exception dom_event_listener_create ( handle_event handler , void * pw , dom_event_listener * * listener )
```

Создать EventListener.

**Результат:** DOM_NO_ERR в случае успеха, DOM_NO_MEM_ERR в случае исчерпания memory.

**Форма вызова:**

```lm2
document\dom\libdom\dom_event_listener_create(handler := input_handler; pw := input_pw; listener := input_listener)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [event_listener.c:13](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/events/event_listener.c#L13) · [event_listener.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_listener.h#L20)


<a id="method-capi_c9fc7253b6267b89"></a>
## `dom_event_listener_ref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `listener` | `dom_event_listener *` | object EventListener |

```c
void dom_event_listener_ref ( dom_event_listener * listener )
```

Заявить новую ссылку на object прослушивателя

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_event_listener_ref(listener := input_listener)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [event_listener.c:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/events/event_listener.c#L38) · [event_listener.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_listener.h#L23)


<a id="method-capi_37f3be83ffb6c985"></a>
## `dom_event_listener_unref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `listener` | `dom_event_listener *` | object EventListener |

```c
void dom_event_listener_unref ( dom_event_listener * listener )
```

Освободите ссылку на object прослушивателя

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_event_listener_unref(listener := input_listener)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [event_listener.c:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/events/event_listener.c#L48) · [event_listener.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_listener.h#L24)


<a id="method-capi_cd975816a48092a8"></a>
## `dom_event_target_add_event_listener`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `et` | `dom_event_target *` | Параметр исходного C-объявления. |
| `type` | `dom_string *` | Параметр исходного C-объявления. |
| `listener` | `struct dom_event_listener *` | Параметр исходного C-объявления. |
| `capture` | `bool` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_event_target_add_event_listener ( dom_event_target * et , dom_string * type , struct dom_event_listener * listener , bool capture )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_event_target_add_event_listener(et := input_et; type := input_type; listener := input_listener; capture := input_capture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [event_target.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e055b1cdb3d84e96"></a>
## `dom_event_target_add_event_listener_ns`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `et` | `dom_event_target *` | Параметр исходного C-объявления. |
| `namespace` | `dom_string *` | Параметр исходного C-объявления. |
| `type` | `dom_string *` | Параметр исходного C-объявления. |
| `listener` | `struct dom_event_listener *` | Параметр исходного C-объявления. |
| `capture` | `bool` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_event_target_add_event_listener_ns ( dom_event_target * et , dom_string * namespace , dom_string * type , struct dom_event_listener * listener , bool capture )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_event_target_add_event_listener_ns(et := input_et; namespace := input_namespace; type := input_type; listener := input_listener; capture := input_capture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [event_target.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96ff3a9d04ae7e04"></a>
## `dom_event_target_dispatch_event`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `et` | `dom_event_target *` | Параметр исходного C-объявления. |
| `evt` | `struct dom_event *` | Параметр исходного C-объявления. |
| `success` | `bool *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_event_target_dispatch_event ( dom_event_target * et , struct dom_event * evt , bool * success )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_event_target_dispatch_event(et := input_et; evt := input_evt; success := input_success)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [event_target.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_292c257040ea58cb"></a>
## `dom_event_target_remove_event_listener`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `et` | `dom_event_target *` | Параметр исходного C-объявления. |
| `type` | `dom_string *` | Параметр исходного C-объявления. |
| `listener` | `struct dom_event_listener *` | Параметр исходного C-объявления. |
| `capture` | `bool` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_event_target_remove_event_listener ( dom_event_target * et , dom_string * type , struct dom_event_listener * listener , bool capture )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_event_target_remove_event_listener(et := input_et; type := input_type; listener := input_listener; capture := input_capture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [event_target.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34c6d13115e62a69"></a>
## `dom_event_target_remove_event_listener_ns`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `et` | `dom_event_target *` | Параметр исходного C-объявления. |
| `namespace` | `dom_string *` | Параметр исходного C-объявления. |
| `type` | `dom_string *` | Параметр исходного C-объявления. |
| `listener` | `struct dom_event_listener *` | Параметр исходного C-объявления. |
| `capture` | `bool` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_event_target_remove_event_listener_ns ( dom_event_target * et , dom_string * namespace , dom_string * type , struct dom_event_listener * listener , bool capture )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_event_target_remove_event_listener_ns(et := input_et; namespace := input_namespace; type := input_type; listener := input_listener; capture := input_capture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [event_target.h:96](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_899d4ab586609ca0"></a>
## `dom_html_anchor_element_blur`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_anchor_element *` | object формы |

```c
dom_exception dom_html_anchor_element_blur ( dom_html_anchor_element * ele )
```

Размытие этого элемента управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_blur(ele := input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.c:215](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_anchor_element.c#L215) · [html_anchor_element.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L91)


<a id="method-capi_747f18fe5a8e37c3"></a>
## `dom_html_anchor_element_focus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_anchor_element *` | object формы |

```c
dom_exception dom_html_anchor_element_focus ( dom_html_anchor_element * ele )
```

Сосредоточьте этот элемент управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_focus(ele := input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.c:235](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_anchor_element.c#L235) · [html_anchor_element.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L92)


<a id="method-capi_4c45c5ffdbfbd5c3"></a>
## `dom_html_anchor_element_get_access_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `access_key` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_get_access_key ( dom_html_anchor_element * anchor , dom_string * * access_key )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_access_key(anchor := input_anchor; access_key := input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4f1462c341834bd"></a>
## `dom_html_anchor_element_get_charset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `charset` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_get_charset ( dom_html_anchor_element * anchor , dom_string * * charset )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_charset(anchor := input_anchor; charset := input_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_355d77c67ba554e9"></a>
## `dom_html_anchor_element_get_coords`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `coords` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_get_coords ( dom_html_anchor_element * anchor , dom_string * * coords )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_coords(anchor := input_anchor; coords := input_coords)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5459aca86bea2ad"></a>
## `dom_html_anchor_element_get_href`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `href` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_get_href ( dom_html_anchor_element * anchor , dom_string * * href )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_href(anchor := input_anchor; href := input_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8fb38519187c830"></a>
## `dom_html_anchor_element_get_hreflang`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `hreflang` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_get_hreflang ( dom_html_anchor_element * anchor , dom_string * * hreflang )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_hreflang(anchor := input_anchor; hreflang := input_hreflang)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f9d651d32e5c2ff3"></a>
## `dom_html_anchor_element_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_get_name ( dom_html_anchor_element * anchor , dom_string * * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_name(anchor := input_anchor; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1a2c6b1c8d41201"></a>
## `dom_html_anchor_element_get_rel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `rel` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_get_rel ( dom_html_anchor_element * anchor , dom_string * * rel )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_rel(anchor := input_anchor; rel := input_rel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa9f4a74b0488dd0"></a>
## `dom_html_anchor_element_get_rev`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `rev` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_get_rev ( dom_html_anchor_element * anchor , dom_string * * rev )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_rev(anchor := input_anchor; rev := input_rev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b89147f3a5392be"></a>
## `dom_html_anchor_element_get_shape`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `shape` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_get_shape ( dom_html_anchor_element * anchor , dom_string * * shape )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_shape(anchor := input_anchor; shape := input_shape)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:67](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0eb7a4ce7d8640eb"></a>
## `dom_html_anchor_element_get_tab_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `tab_index` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_get_tab_index ( dom_html_anchor_element * anchor , int32_t * tab_index )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_tab_index(anchor := input_anchor; tab_index := input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:85](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd0115015592ee57"></a>
## `dom_html_anchor_element_get_target`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `target` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_get_target ( dom_html_anchor_element * anchor , dom_string * * target )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_target(anchor := input_anchor; target := input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b2bc7b3ae7efa669"></a>
## `dom_html_anchor_element_get_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_get_type ( dom_html_anchor_element * anchor , dom_string * * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_type(anchor := input_anchor; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_277659759e5e58ca"></a>
## `dom_html_anchor_element_set_access_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `access_key` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_set_access_key ( dom_html_anchor_element * anchor , dom_string * access_key )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_access_key(anchor := input_anchor; access_key := input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12a9a37f24897d22"></a>
## `dom_html_anchor_element_set_charset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `charset` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_set_charset ( dom_html_anchor_element * anchor , dom_string * charset )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_charset(anchor := input_anchor; charset := input_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_459926aefd8fd8f8"></a>
## `dom_html_anchor_element_set_coords`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `coords` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_set_coords ( dom_html_anchor_element * anchor , dom_string * coords )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_coords(anchor := input_anchor; coords := input_coords)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a541bb40c3b0806a"></a>
## `dom_html_anchor_element_set_href`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `href` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_set_href ( dom_html_anchor_element * anchor , dom_string * href )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_href(anchor := input_anchor; href := input_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1686f7517785dcae"></a>
## `dom_html_anchor_element_set_hreflang`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `hreflang` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_set_hreflang ( dom_html_anchor_element * anchor , dom_string * hreflang )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_hreflang(anchor := input_anchor; hreflang := input_hreflang)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28b9cc11300b2b2f"></a>
## `dom_html_anchor_element_set_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_set_name ( dom_html_anchor_element * anchor , dom_string * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_name(anchor := input_anchor; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:52](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cb1031319d69cb53"></a>
## `dom_html_anchor_element_set_rel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `rel` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_set_rel ( dom_html_anchor_element * anchor , dom_string * rel )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_rel(anchor := input_anchor; rel := input_rel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:58](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_345bf7461453cf5d"></a>
## `dom_html_anchor_element_set_rev`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `rev` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_set_rev ( dom_html_anchor_element * anchor , dom_string * rev )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_rev(anchor := input_anchor; rev := input_rev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1957f6786cf5ce22"></a>
## `dom_html_anchor_element_set_shape`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `shape` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_set_shape ( dom_html_anchor_element * anchor , dom_string * shape )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_shape(anchor := input_anchor; shape := input_shape)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ec0da3f1e2196a2"></a>
## `dom_html_anchor_element_set_tab_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `tab_index` | `uint32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_set_tab_index ( dom_html_anchor_element * anchor , uint32_t tab_index )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_tab_index(anchor := input_anchor; tab_index := input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c2440feae9c2cfa"></a>
## `dom_html_anchor_element_set_target`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `target` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_set_target ( dom_html_anchor_element * anchor , dom_string * target )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_target(anchor := input_anchor; target := input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fec46ff5595e952e"></a>
## `dom_html_anchor_element_set_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_anchor_element_set_type ( dom_html_anchor_element * anchor , dom_string * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_type(anchor := input_anchor; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e95fbe12f3290871"></a>
## `dom_html_applet_element_get_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_get_align ( dom_html_applet_element * applet , dom_string * * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_get_align(applet := input_applet; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4277c81cb894bd6"></a>
## `dom_html_applet_element_get_alt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `alt` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_get_alt ( dom_html_applet_element * applet , dom_string * * alt )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_get_alt(applet := input_applet; alt := input_alt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc25afaabdd380c9"></a>
## `dom_html_applet_element_get_archive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `archive` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_get_archive ( dom_html_applet_element * applet , dom_string * * archive )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_get_archive(applet := input_applet; archive := input_archive)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_26ec02615962639b"></a>
## `dom_html_applet_element_get_code`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `code` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_get_code ( dom_html_applet_element * applet , dom_string * * code )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_get_code(applet := input_applet; code := input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a583943cfc63ab5"></a>
## `dom_html_applet_element_get_code_base`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `code_base` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_get_code_base ( dom_html_applet_element * applet , dom_string * * code_base )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_get_code_base(applet := input_applet; code_base := input_code_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48f040743750322d"></a>
## `dom_html_applet_element_get_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `height` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_get_height ( dom_html_applet_element * applet , dom_string * * height )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_get_height(applet := input_applet; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_585c9fdc5a49fa5b"></a>
## `dom_html_applet_element_get_hspace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `hspace` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_get_hspace ( dom_html_applet_element * applet , int32_t * hspace )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_get_hspace(applet := input_applet; hspace := input_hspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8614e609e670469f"></a>
## `dom_html_applet_element_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_get_name ( dom_html_applet_element * applet , dom_string * * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_get_name(applet := input_applet; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0bb63b174e980f5"></a>
## `dom_html_applet_element_get_object`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `object` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_get_object ( dom_html_applet_element * applet , dom_string * * object )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_get_object(applet := input_applet; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_67cb26c0d6c2de64"></a>
## `dom_html_applet_element_get_vspace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `vspace` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_get_vspace ( dom_html_applet_element * applet , int32_t * vspace )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_get_vspace(applet := input_applet; vspace := input_vspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e1ad37c830d5739a"></a>
## `dom_html_applet_element_get_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `width` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_get_width ( dom_html_applet_element * applet , dom_string * * width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_get_width(applet := input_applet; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f8e447bcad59c5c8"></a>
## `dom_html_applet_element_set_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_set_align ( dom_html_applet_element * applet , dom_string * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_set_align(applet := input_applet; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e83b2d16d33e357a"></a>
## `dom_html_applet_element_set_alt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `alt` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_set_alt ( dom_html_applet_element * applet , dom_string * alt )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_set_alt(applet := input_applet; alt := input_alt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_201b8602c517d595"></a>
## `dom_html_applet_element_set_archive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `archive` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_set_archive ( dom_html_applet_element * applet , dom_string * archive )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_set_archive(applet := input_applet; archive := input_archive)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c87a0c604cf82a3"></a>
## `dom_html_applet_element_set_code`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `code` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_set_code ( dom_html_applet_element * applet , dom_string * code )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_set_code(applet := input_applet; code := input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a14110a672df7ca7"></a>
## `dom_html_applet_element_set_code_base`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `code_base` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_set_code_base ( dom_html_applet_element * applet , dom_string * code_base )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_set_code_base(applet := input_applet; code_base := input_code_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b1bbf46a58e38d2"></a>
## `dom_html_applet_element_set_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `height` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_set_height ( dom_html_applet_element * applet , dom_string * height )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_set_height(applet := input_applet; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e549f659607dadfc"></a>
## `dom_html_applet_element_set_hspace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `hspace` | `uint32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_set_hspace ( dom_html_applet_element * applet , uint32_t hspace )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_set_hspace(applet := input_applet; hspace := input_hspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c302ac4cb9e1a77b"></a>
## `dom_html_applet_element_set_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_set_name ( dom_html_applet_element * applet , dom_string * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_set_name(applet := input_applet; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d448f128c2005fc"></a>
## `dom_html_applet_element_set_object`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `object` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_set_object ( dom_html_applet_element * applet , dom_string * object )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_set_object(applet := input_applet; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f7b45e36b30f1d71"></a>
## `dom_html_applet_element_set_vspace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `vspace` | `uint32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_set_vspace ( dom_html_applet_element * applet , uint32_t vspace )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_set_vspace(applet := input_applet; vspace := input_vspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_033e9387b1a93a81"></a>
## `dom_html_applet_element_set_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Параметр исходного C-объявления. |
| `width` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_applet_element_set_width ( dom_html_applet_element * applet , dom_string * width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_applet_element_set_width(applet := input_applet; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_525c3b81f1460a7a"></a>
## `dom_html_area_element_get_access_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `area` | `dom_html_area_element *` | Параметр исходного C-объявления. |
| `access_key` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_area_element_get_access_key ( dom_html_area_element * area , dom_string * * access_key )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_area_element_get_access_key(area := input_area; access_key := input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e254de453bfd0fc4"></a>
## `dom_html_area_element_get_alt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `area` | `dom_html_area_element *` | Параметр исходного C-объявления. |
| `alt` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_area_element_get_alt ( dom_html_area_element * area , dom_string * * alt )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_area_element_get_alt(area := input_area; alt := input_alt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c3c2bd8055644647"></a>
## `dom_html_area_element_get_coords`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `area` | `dom_html_area_element *` | Параметр исходного C-объявления. |
| `coords` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_area_element_get_coords ( dom_html_area_element * area , dom_string * * coords )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_area_element_get_coords(area := input_area; coords := input_coords)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e90d15f423aed1a3"></a>
## `dom_html_area_element_get_href`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `area` | `dom_html_area_element *` | Параметр исходного C-объявления. |
| `href` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_area_element_get_href ( dom_html_area_element * area , dom_string * * href )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_area_element_get_href(area := input_area; href := input_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_68a6dc2cd760a53b"></a>
## `dom_html_area_element_get_no_href`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_area_element *` | object dom_html_area_element |
| `no_href` | `bool *` | Статус |

```c
dom_exception dom_html_area_element_get_no_href ( dom_html_area_element * ele , bool * no_href )
```

Получите свойство no_href.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_area_element_get_no_href(ele := input_ele; no_href := input_no_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L87) · [html_area_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L45)


<a id="method-capi_f7fabd8da10472cc"></a>
## `dom_html_area_element_get_shape`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `area` | `dom_html_area_element *` | Параметр исходного C-объявления. |
| `shape` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_area_element_get_shape ( dom_html_area_element * area , dom_string * * shape )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_area_element_get_shape(area := input_area; shape := input_shape)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_769a1e7e35b3fcea"></a>
## `dom_html_area_element_get_tab_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `area` | `dom_html_area_element *` | Параметр исходного C-объявления. |
| `tab_index` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_area_element_get_tab_index ( dom_html_area_element * area , int32_t * tab_index )
```

Установите свойство tab_index.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_area_element_get_tab_index(area := input_area; tab_index := input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.c:115](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L115) · [html_area_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L57)


<a id="method-capi_145165345fde7088"></a>
## `dom_html_area_element_get_target`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `area` | `dom_html_area_element *` | Параметр исходного C-объявления. |
| `target` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_area_element_get_target ( dom_html_area_element * area , dom_string * * target )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_area_element_get_target(area := input_area; target := input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d8f79ee46a59a07"></a>
## `dom_html_area_element_set_access_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `area` | `dom_html_area_element *` | Параметр исходного C-объявления. |
| `access_key` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_area_element_set_access_key ( dom_html_area_element * area , dom_string * access_key )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_area_element_set_access_key(area := input_area; access_key := input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_65cc76a2bd0be029"></a>
## `dom_html_area_element_set_alt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `area` | `dom_html_area_element *` | Параметр исходного C-объявления. |
| `alt` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_area_element_set_alt ( dom_html_area_element * area , dom_string * alt )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_area_element_set_alt(area := input_area; alt := input_alt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_10e8b9baecd7fbe0"></a>
## `dom_html_area_element_set_coords`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `area` | `dom_html_area_element *` | Параметр исходного C-объявления. |
| `coords` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_area_element_set_coords ( dom_html_area_element * area , dom_string * coords )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_area_element_set_coords(area := input_area; coords := input_coords)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e7b31164993952b"></a>
## `dom_html_area_element_set_href`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `area` | `dom_html_area_element *` | Параметр исходного C-объявления. |
| `href` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_area_element_set_href ( dom_html_area_element * area , dom_string * href )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_area_element_set_href(area := input_area; href := input_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_757fb3bdfb587d7f"></a>
## `dom_html_area_element_set_no_href`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_area_element *` | object dom_html_area_element |
| `no_href` | `bool` | Статус |

```c
dom_exception dom_html_area_element_set_no_href ( dom_html_area_element * ele , bool no_href )
```

Установите свойство no_href.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_area_element_set_no_href(ele := input_ele; no_href := input_no_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L101) · [html_area_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L48)


<a id="method-capi_d6f4603bf387b11d"></a>
## `dom_html_area_element_set_shape`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `area` | `dom_html_area_element *` | Параметр исходного C-объявления. |
| `shape` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_area_element_set_shape ( dom_html_area_element * area , dom_string * shape )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_area_element_set_shape(area := input_area; shape := input_shape)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9623214bc527cb72"></a>
## `dom_html_area_element_set_tab_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `area` | `dom_html_area_element *` | Параметр исходного C-объявления. |
| `tab_index` | `uint32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_area_element_set_tab_index ( dom_html_area_element * area , uint32_t tab_index )
```

Установите свойство tab_index.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_area_element_set_tab_index(area := input_area; tab_index := input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.c:129](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L129) · [html_area_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L60)


<a id="method-capi_19e3504ee22a92d6"></a>
## `dom_html_area_element_set_target`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `area` | `dom_html_area_element *` | Параметр исходного C-объявления. |
| `target` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_area_element_set_target ( dom_html_area_element * area , dom_string * target )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_area_element_set_target(area := input_area; target := input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_19dd6a0c35ae7ec1"></a>
## `dom_html_base_element_get_href`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_base_element *` | Параметр исходного C-объявления. |
| `href` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_base_element_get_href ( dom_html_base_element * element , dom_string * * href )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_base_element_get_href(element := input_element; href := input_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_base_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_base_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1408a9bad95dd18c"></a>
## `dom_html_base_element_get_target`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_base_element *` | Параметр исходного C-объявления. |
| `target` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_base_element_get_target ( dom_html_base_element * element , dom_string * * target )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_base_element_get_target(element := input_element; target := input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_base_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_base_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a409fd6f1294959"></a>
## `dom_html_base_element_set_href`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_base_element *` | Параметр исходного C-объявления. |
| `href` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_base_element_set_href ( dom_html_base_element * element , dom_string * href )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_base_element_set_href(element := input_element; href := input_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_base_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_base_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_53d5854f8f5e6929"></a>
## `dom_html_base_element_set_target`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_base_element *` | Параметр исходного C-объявления. |
| `target` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_base_element_set_target ( dom_html_base_element * element , dom_string * target )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_base_element_set_target(element := input_element; target := input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_base_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_base_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0edc7dc2d3bcf1a1"></a>
## `dom_html_base_font_element_get_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_base_font_element *` | Параметр исходного C-объявления. |
| `color` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_base_font_element_get_color ( dom_html_base_font_element * element , dom_string * * color )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_base_font_element_get_color(element := input_element; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_basefont_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07d69b9359414724"></a>
## `dom_html_base_font_element_get_face`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_base_font_element *` | Параметр исходного C-объявления. |
| `face` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_base_font_element_get_face ( dom_html_base_font_element * element , dom_string * * face )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_base_font_element_get_face(element := input_element; face := input_face)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_basefont_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4bb710229128f42f"></a>
## `dom_html_base_font_element_get_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_base_font_element *` | object dom_html_base_font_element |
| `size` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_base_font_element_get_size ( dom_html_base_font_element * element , int32_t * size )
```

Получить свойство ширины

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_base_font_element_get_size(element := input_element; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_basefont_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_basefont_element.c#L87) · [html_basefont_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L17)


<a id="method-capi_0a9aa90cf2bd5587"></a>
## `dom_html_base_font_element_set_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_base_font_element *` | Параметр исходного C-объявления. |
| `color` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_base_font_element_set_color ( dom_html_base_font_element * element , dom_string * color )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_base_font_element_set_color(element := input_element; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_basefont_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_74f486afd300f24d"></a>
## `dom_html_base_font_element_set_face`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_base_font_element *` | Параметр исходного C-объявления. |
| `face` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_base_font_element_set_face ( dom_html_base_font_element * element , dom_string * face )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_base_font_element_set_face(element := input_element; face := input_face)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_basefont_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f78f3014bcacf6b"></a>
## `dom_html_base_font_element_set_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_base_font_element *` | object dom_html_base_font_element |
| `size` | `uint32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_base_font_element_set_size ( dom_html_base_font_element * element , uint32_t size )
```

Установите свойство ширины

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_base_font_element_set_size(element := input_element; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_basefont_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_basefont_element.c#L99) · [html_basefont_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L20)


<a id="method-capi_7e1039fad3743f41"></a>
## `dom_html_body_element_get_a_link`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_body_element *` | Параметр исходного C-объявления. |
| `a_link` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_body_element_get_a_link ( dom_html_body_element * ele , dom_string * * a_link )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_body_element_get_a_link(ele := input_ele; a_link := input_a_link)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:16](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bba7c04a10b3d898"></a>
## `dom_html_body_element_get_background`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_body_element *` | Параметр исходного C-объявления. |
| `background` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_body_element_get_background ( dom_html_body_element * ele , dom_string * * background )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_body_element_get_background(ele := input_ele; background := input_background)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_94aed3daebf1b13f"></a>
## `dom_html_body_element_get_bg_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_body_element *` | Параметр исходного C-объявления. |
| `bg_color` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_body_element_get_bg_color ( dom_html_body_element * ele , dom_string * * bg_color )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_body_element_get_bg_color(ele := input_ele; bg_color := input_bg_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_72fd89a7a796a468"></a>
## `dom_html_body_element_get_link`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_body_element *` | Параметр исходного C-объявления. |
| `link` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_body_element_get_link ( dom_html_body_element * ele , dom_string * * link )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_body_element_get_link(ele := input_ele; link := input_link)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b78e80036c8c3c9a"></a>
## `dom_html_body_element_get_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_body_element *` | Параметр исходного C-объявления. |
| `text` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_body_element_get_text ( dom_html_body_element * ele , dom_string * * text )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_body_element_get_text(ele := input_ele; text := input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_457ba65d8a110718"></a>
## `dom_html_body_element_get_v_link`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_body_element *` | Параметр исходного C-объявления. |
| `v_link` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_body_element_get_v_link ( dom_html_body_element * ele , dom_string * * v_link )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_body_element_get_v_link(ele := input_ele; v_link := input_v_link)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e32b466b0a75950"></a>
## `dom_html_body_element_set_a_link`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_body_element *` | Параметр исходного C-объявления. |
| `a_link` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_body_element_set_a_link ( dom_html_body_element * ele , dom_string * a_link )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_body_element_set_a_link(ele := input_ele; a_link := input_a_link)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2f0ae64158fb7d9"></a>
## `dom_html_body_element_set_background`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_body_element *` | Параметр исходного C-объявления. |
| `background` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_body_element_set_background ( dom_html_body_element * ele , dom_string * background )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_body_element_set_background(ele := input_ele; background := input_background)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46dffe23a80333bc"></a>
## `dom_html_body_element_set_bg_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_body_element *` | Параметр исходного C-объявления. |
| `bg_color` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_body_element_set_bg_color ( dom_html_body_element * ele , dom_string * bg_color )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_body_element_set_bg_color(ele := input_ele; bg_color := input_bg_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2258a054e7af04dd"></a>
## `dom_html_body_element_set_link`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_body_element *` | Параметр исходного C-объявления. |
| `link` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_body_element_set_link ( dom_html_body_element * ele , dom_string * link )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_body_element_set_link(ele := input_ele; link := input_link)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_edf560074a2de5c1"></a>
## `dom_html_body_element_set_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_body_element *` | Параметр исходного C-объявления. |
| `text` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_body_element_set_text ( dom_html_body_element * ele , dom_string * text )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_body_element_set_text(ele := input_ele; text := input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7581ab1f1024b9db"></a>
## `dom_html_body_element_set_v_link`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_body_element *` | Параметр исходного C-объявления. |
| `v_link` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_body_element_set_v_link ( dom_html_body_element * ele , dom_string * v_link )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_body_element_set_v_link(ele := input_ele; v_link := input_v_link)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52f2fff9419da087"></a>
## `dom_html_br_element_get_clear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_br_element *` | Параметр исходного C-объявления. |
| `clear` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_br_element_get_clear ( dom_html_br_element * ele , dom_string * * clear )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_br_element_get_clear(ele := input_ele; clear := input_clear)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_br_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_br_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a59a8367e7a42c29"></a>
## `dom_html_br_element_set_clear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_br_element *` | Параметр исходного C-объявления. |
| `clear` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_br_element_set_clear ( dom_html_br_element * ele , dom_string * clear )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_br_element_set_clear(ele := input_ele; clear := input_clear)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_br_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_br_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_60208146b16e27cc"></a>
## `dom_html_button_element_get_access_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `button` | `dom_html_button_element *` | Параметр исходного C-объявления. |
| `access_key` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_button_element_get_access_key ( dom_html_button_element * button , dom_string * * access_key )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_button_element_get_access_key(button := input_button; access_key := input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4dae1c164648a04e"></a>
## `dom_html_button_element_get_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `button` | `dom_html_button_element *` | object dom_html_button_element |
| `disabled` | `bool *` | Возвращенный статус |

```c
dom_exception dom_html_button_element_get_disabled ( dom_html_button_element * button , bool * disabled )
```

Получить инвалидное имущество

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_button_element_get_disabled(button := input_button; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.c:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_button_element.c#L92) · [html_button_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L27)


<a id="method-capi_539bd056c605830e"></a>
## `dom_html_button_element_get_form`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `button` | `dom_html_button_element *` | Параметр исходного C-объявления. |
| `form` | `dom_html_form_element * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_button_element_get_form ( dom_html_button_element * button , dom_html_form_element * * form )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_button_element_get_form(button := input_button; form := input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11e5d54dbb4f8cb7"></a>
## `dom_html_button_element_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `button` | `dom_html_button_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_button_element_get_name ( dom_html_button_element * button , dom_string * * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_button_element_get_name(button := input_button; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08c336c79b821f00"></a>
## `dom_html_button_element_get_tab_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `button` | `dom_html_button_element *` | Параметр исходного C-объявления. |
| `tab_index` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_button_element_get_tab_index ( dom_html_button_element * button , int32_t * tab_index )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_button_element_get_tab_index(button := input_button; tab_index := input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f20f751dc5fc6f32"></a>
## `dom_html_button_element_get_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `button` | `dom_html_button_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_button_element_get_type ( dom_html_button_element * button , dom_string * * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_button_element_get_type(button := input_button; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4949959d8f9c6872"></a>
## `dom_html_button_element_get_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `button` | `dom_html_button_element *` | Параметр исходного C-объявления. |
| `value` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_button_element_get_value ( dom_html_button_element * button , dom_string * * value )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_button_element_get_value(button := input_button; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b16a01033af5df4"></a>
## `dom_html_button_element_set_access_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `button` | `dom_html_button_element *` | Параметр исходного C-объявления. |
| `access_key` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_button_element_set_access_key ( dom_html_button_element * button , dom_string * access_key )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_button_element_set_access_key(button := input_button; access_key := input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e5d19e4905587996"></a>
## `dom_html_button_element_set_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `button` | `dom_html_button_element *` | object dom_html_button_element |
| `disabled` | `bool` | Статус |

```c
dom_exception dom_html_button_element_set_disabled ( dom_html_button_element * button , bool disabled )
```

Установить отключенное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_button_element_set_disabled(button := input_button; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.c:106](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_button_element.c#L106) · [html_button_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L30)


<a id="method-capi_5ea35bc137f167ca"></a>
## `dom_html_button_element_set_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `button` | `dom_html_button_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_button_element_set_name ( dom_html_button_element * button , dom_string * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_button_element_set_name(button := input_button; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5459ca240bfbbb7e"></a>
## `dom_html_button_element_set_tab_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `button` | `dom_html_button_element *` | Параметр исходного C-объявления. |
| `tab_index` | `uint32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_button_element_set_tab_index ( dom_html_button_element * button , uint32_t tab_index )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_button_element_set_tab_index(button := input_button; tab_index := input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d57456a6152ba3e"></a>
## `dom_html_button_element_set_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `button` | `dom_html_button_element *` | Параметр исходного C-объявления. |
| `value` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_button_element_set_value ( dom_html_button_element * button , dom_string * value )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_button_element_set_value(button := input_button; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7506bc762961fdf0"></a>
## `dom_html_canvas_element_get_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_canvas_element *` | Параметр исходного C-объявления. |
| `height` | `dom_ulong *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_canvas_element_get_height ( dom_html_canvas_element * object , dom_ulong * height )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_canvas_element_get_height(object := input_object; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_canvas_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_canvas_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3bdd9f33eab8b617"></a>
## `dom_html_canvas_element_get_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_canvas_element *` | Параметр исходного C-объявления. |
| `width` | `dom_ulong *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_canvas_element_get_width ( dom_html_canvas_element * object , dom_ulong * width )
```

API function

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_canvas_element_get_width(object := input_object; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_canvas_element.c:148](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_canvas_element.c#L148) · [html_canvas_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_canvas_element.h#L18)


<a id="method-capi_43cb1eeaa0103340"></a>
## `dom_html_canvas_element_set_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_canvas_element *` | Параметр исходного C-объявления. |
| `height` | `dom_ulong` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_canvas_element_set_height ( dom_html_canvas_element * object , dom_ulong height )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_canvas_element_set_height(object := input_object; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_canvas_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_canvas_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1262434212fc57ac"></a>
## `dom_html_canvas_element_set_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_canvas_element *` | Параметр исходного C-объявления. |
| `width` | `dom_ulong` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_canvas_element_set_width ( dom_html_canvas_element * object , dom_ulong width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_canvas_element_set_width(object := input_object; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_canvas_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_canvas_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e5ac8d8709e7ed8b"></a>
## `dom_html_collection_get_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `col` | `dom_html_collection *` | object dom_html_collection |
| `len` | `uint32_t *` | Возвращаемая длина этой коллекции |

```c
dom_exception dom_html_collection_get_length ( dom_html_collection * col , uint32_t * len )
```

Получите длину этого dom_html_collection

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_collection_get_length(col := input_col; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_collection.c:109](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L109) · [html_collection.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L18)


<a id="method-capi_8b80a3f693bf0f14"></a>
## `dom_html_collection_item`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `col` | `dom_html_collection *` | object dom_html_collection |
| `index` | `uint32_t` | Индексный номер, основанный на нуле |
| `node` | `struct dom_node * *` | Возвращенный object узла |

```c
dom_exception dom_html_collection_item ( dom_html_collection * col , uint32_t index , struct dom_node * * node )
```

Получить узел с определенным index

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_collection_item(col := input_col; index := input_index; node := input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_collection.c:152](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L152) · [html_collection.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L20)


<a id="method-capi_5771697c4bcef093"></a>
## `dom_html_collection_named_item`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `col` | `dom_html_collection *` | Коллекция |
| `name` | `dom_string *` | Имя целевого узла |
| `node` | `struct dom_node * *` | Возвращенный object узла |

```c
dom_exception dom_html_collection_named_item ( dom_html_collection * col , dom_string * name , struct dom_node * * node )
```

Получить узел в коллекции по имени

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_collection_named_item(col := input_col; name := input_name; node := input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_collection.c:204](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L204) · [html_collection.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L22)


<a id="method-capi_a7deca7081003c9e"></a>
## `dom_html_collection_ref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `col` | `dom_html_collection *` | object коллекции |

```c
void dom_html_collection_ref ( dom_html_collection * col )
```

Запросить ссылку на эту коллекцию

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_collection_ref(col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_collection.c:287](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L287) · [html_collection.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L25)


<a id="method-capi_be6f5ab1bcc698e1"></a>
## `dom_html_collection_unref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `col` | `dom_html_collection *` | object коллекции |

```c
void dom_html_collection_unref ( dom_html_collection * col )
```

Выпустите ссылку на эту коллекцию

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_collection_unref(col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_collection.c:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L300) · [html_collection.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L26)


<a id="method-capi_30bb81c92eebf48d"></a>
## `dom_html_directory_element_get_compact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_directory_element *` | object dom_html_directory_element |
| `compact` | `bool *` | Статус |

```c
dom_exception dom_html_directory_element_get_compact ( dom_html_directory_element * ele , bool * compact )
```

Получите компактное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_directory_element_get_compact(ele := input_ele; compact := input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_directory_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_directory_element.c#L87) · [html_directory_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_directory_element.h#L17)


<a id="method-capi_0541ef510d5f5a79"></a>
## `dom_html_directory_element_set_compact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_directory_element *` | object dom_html_directory_element |
| `compact` | `bool` | Статус |

```c
dom_exception dom_html_directory_element_set_compact ( dom_html_directory_element * ele , bool compact )
```

Установите свойство компактности

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_directory_element_set_compact(ele := input_ele; compact := input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_directory_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_directory_element.c#L101) · [html_directory_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_directory_element.h#L20)


<a id="method-capi_1034ffc9327b81f8"></a>
## `dom_html_div_element_get_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_div_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_div_element_get_align ( dom_html_div_element * element , dom_string * * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_div_element_get_align(element := input_element; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_div_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_div_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b573cc7c1b2bf65"></a>
## `dom_html_div_element_set_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_div_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_div_element_set_align ( dom_html_div_element * element , dom_string * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_div_element_set_align(element := input_element; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_div_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_div_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7734260b7dfbc7c7"></a>
## `dom_html_dlist_element_get_compact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_dlist_element *` | object dom_html_dlist_element |
| `compact` | `bool *` | Статус |

```c
dom_exception dom_html_dlist_element_get_compact ( dom_html_dlist_element * ele , bool * compact )
```

Получите компактное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_dlist_element_get_compact(ele := input_ele; compact := input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_dlist_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_dlist_element.c#L87) · [html_dlist_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_dlist_element.h#L17)


<a id="method-capi_0571ac96515a62ae"></a>
## `dom_html_dlist_element_set_compact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_dlist_element *` | object dom_html_dlist_element |
| `compact` | `bool` | Статус |

```c
dom_exception dom_html_dlist_element_set_compact ( dom_html_dlist_element * ele , bool compact )
```

Установите свойство компактности

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_dlist_element_set_compact(ele := input_ele; compact := input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_dlist_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_dlist_element.c#L101) · [html_dlist_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_dlist_element.h#L20)


<a id="method-capi_2d6042ca4a9a953a"></a>
## `dom_html_document_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_close ( dom_html_document * doc )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_close(doc := input_doc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:207](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L207)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3d78ec3df0e4ddb0"></a>
## `dom_html_document_get_anchors`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `col` | `struct dom_html_collection * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_get_anchors ( dom_html_document * doc , struct dom_html_collection * * col )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_get_anchors(doc := input_doc; col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:170](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L170)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b86a4433545359bb"></a>
## `dom_html_document_get_applets`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `col` | `struct dom_html_collection * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_get_applets ( dom_html_document * doc , struct dom_html_collection * * col )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_get_applets(doc := input_doc; col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:140](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56d95ac8aa64b198"></a>
## `dom_html_document_get_body`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `body` | `struct dom_html_element * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_get_body ( dom_html_document * doc , struct dom_html_element * * body )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_get_body(doc := input_doc; body := input_body)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b34e55e1ee395d36"></a>
## `dom_html_document_get_cookie`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `cookie` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_get_cookie ( dom_html_document * doc , dom_string * * cookie )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_get_cookie(doc := input_doc; cookie := input_cookie)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:180](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L180)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a71fc049f61d4f06"></a>
## `dom_html_document_get_domain`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `domain` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_get_domain ( dom_html_document * doc , dom_string * * domain )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_get_domain(doc := input_doc; domain := input_domain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L92)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a0b65d6f670348a"></a>
## `dom_html_document_get_elements_by_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |
| `list` | `struct dom_nodelist * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_get_elements_by_name ( dom_html_document * doc , dom_string * name , struct dom_nodelist * * list )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_get_elements_by_name(doc := input_doc; name := input_name; list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:234](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L234)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_758854657d378332"></a>
## `dom_html_document_get_forms`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `col` | `struct dom_html_collection * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_get_forms ( dom_html_document * doc , struct dom_html_collection * * col )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_get_forms(doc := input_doc; col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:160](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L160)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d54578bfff6911d"></a>
## `dom_html_document_get_images`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `col` | `struct dom_html_collection * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_get_images ( dom_html_document * doc , struct dom_html_collection * * col )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_get_images(doc := input_doc; col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:130](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c7f1e860cde6bd7b"></a>
## `dom_html_document_get_links`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `col` | `struct dom_html_collection * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_get_links ( dom_html_document * doc , struct dom_html_collection * * col )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_get_links(doc := input_doc; col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L150)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c31774732d48d57b"></a>
## `dom_html_document_get_referrer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `referrer` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_get_referrer ( dom_html_document * doc , dom_string * * referrer )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_get_referrer(doc := input_doc; referrer := input_referrer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2266bd3d818feb4f"></a>
## `dom_html_document_get_title`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `title` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_get_title ( dom_html_document * doc , dom_string * * title )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_get_title(doc := input_doc; title := input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_40974c8e2e7ba94e"></a>
## `dom_html_document_get_url`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `url` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_get_url ( dom_html_document * doc , dom_string * * url )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_get_url(doc := input_doc; url := input_url)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_79a280436ef449d3"></a>
## `dom_html_document_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_open ( dom_html_document * doc )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_open(doc := input_doc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:199](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L199)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_745ecf98400d488e"></a>
## `dom_html_document_set_body`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `body` | `struct dom_html_element *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_set_body ( dom_html_document * doc , struct dom_html_element * body )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_set_body(doc := input_doc; body := input_body)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd5438b90f324930"></a>
## `dom_html_document_set_cookie`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `cookie` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_set_cookie ( dom_html_document * doc , dom_string * cookie )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_set_cookie(doc := input_doc; cookie := input_cookie)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:189](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L189)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d593904c4ce769ef"></a>
## `dom_html_document_set_title`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `title` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_set_title ( dom_html_document * doc , dom_string * title )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_set_title(doc := input_doc; title := input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_83eaad055c43b203"></a>
## `dom_html_document_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `text` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_write ( dom_html_document * doc , dom_string * text )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_write(doc := input_doc; text := input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:216](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L216)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d22767131226816"></a>
## `dom_html_document_writeln`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `doc` | `dom_html_document *` | Параметр исходного C-объявления. |
| `text` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_document_writeln ( dom_html_document * doc , dom_string * text )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_document_writeln(doc := input_doc; text := input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:225](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L225)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d7b89e1938a1080"></a>
## `dom_html_element_get_class_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_html_element *` | Параметр исходного C-объявления. |
| `class_name` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_element_get_class_name ( struct dom_html_element * element , dom_string * * class_name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_element_get_class_name(element := input_element; class_name := input_class_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:129](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f8ab384c83a01a9"></a>
## `dom_html_element_get_dir`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_html_element *` | Параметр исходного C-объявления. |
| `dir` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_element_get_dir ( struct dom_html_element * element , dom_string * * dir )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_element_get_dir(element := input_element; dir := input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efc529c4d165a2d3"></a>
## `dom_html_element_get_id`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_html_element *` | Параметр исходного C-объявления. |
| `id` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_element_get_id ( struct dom_html_element * element , dom_string * * id )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_element_get_id(element := input_element; id := input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cea6d9c57a485848"></a>
## `dom_html_element_get_lang`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_html_element *` | Параметр исходного C-объявления. |
| `lang` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_element_get_lang ( struct dom_html_element * element , dom_string * * lang )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_element_get_lang(element := input_element; lang := input_lang)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_838ea88fa33e7c3f"></a>
## `dom_html_element_get_tag_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `const struct dom_html_element *` | Параметр исходного C-объявления. |
| `type` | `dom_html_element_type *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_element_get_tag_type ( const struct dom_html_element * element , dom_html_element_type * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_element_get_tag_type(element := input_element; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:149](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0b3157715cea927"></a>
## `dom_html_element_get_title`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_html_element *` | Параметр исходного C-объявления. |
| `title` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_element_get_title ( struct dom_html_element * element , dom_string * * title )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_element_get_title(element := input_element; title := input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8c84e56bda071e8f"></a>
## `dom_html_element_set_class_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_html_element *` | Параметр исходного C-объявления. |
| `class_name` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_element_set_class_name ( struct dom_html_element * element , dom_string * class_name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_element_set_class_name(element := input_element; class_name := input_class_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:139](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_faa5bbbf4169e4b6"></a>
## `dom_html_element_set_dir`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_html_element *` | Параметр исходного C-объявления. |
| `dir` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_element_set_dir ( struct dom_html_element * element , dom_string * dir )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_element_set_dir(element := input_element; dir := input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c511003290f86e7d"></a>
## `dom_html_element_set_id`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_html_element *` | Параметр исходного C-объявления. |
| `id` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_element_set_id ( struct dom_html_element * element , dom_string * id )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_element_set_id(element := input_element; id := input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8988dd36e8f1fde"></a>
## `dom_html_element_set_lang`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_html_element *` | Параметр исходного C-объявления. |
| `lang` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_element_set_lang ( struct dom_html_element * element , dom_string * lang )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_element_set_lang(element := input_element; lang := input_lang)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:102](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a359cd288f3e06b"></a>
## `dom_html_element_set_title`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_html_element *` | Параметр исходного C-объявления. |
| `title` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_html_element_set_title ( struct dom_html_element * element , dom_string * title )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_element_set_title(element := input_element; title := input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2be6f0c4f588a55"></a>
## `dom_html_field_set_element_get_form`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_field_set_element *` | object dom_html_legend_element |
| `form` | `dom_html_form_element * *` | Возвращенный object dom_html_form_element. |

```c
dom_exception dom_html_field_set_element_get_form ( dom_html_field_set_element * ele , dom_html_form_element * * form )
```

Получите object dom_html_form_element.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_field_set_element_get_form(ele := input_ele; form := input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_fieldset_element.c:147](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_fieldset_element.c#L147) · [html_fieldset_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_fieldset_element.h#L21)


<a id="method-capi_ccd0616aff9f3258"></a>
## `dom_html_font_element_get_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_font_element *` | Параметр исходного C-объявления. |
| `color` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_font_element_get_color ( dom_html_font_element * ele , dom_string * * color )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_font_element_get_color(ele := input_ele; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_font_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d14c0149a7e3d9b"></a>
## `dom_html_font_element_get_face`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_font_element *` | Параметр исходного C-объявления. |
| `face` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_font_element_get_face ( dom_html_font_element * ele , dom_string * * face )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_font_element_get_face(ele := input_ele; face := input_face)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_font_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6615621f33c405b"></a>
## `dom_html_font_element_get_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_font_element *` | Параметр исходного C-объявления. |
| `size` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_font_element_get_size ( dom_html_font_element * ele , dom_string * * size )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_font_element_get_size(ele := input_ele; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_font_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e47ac0d09da1a4d7"></a>
## `dom_html_font_element_set_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_font_element *` | Параметр исходного C-объявления. |
| `color` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_font_element_set_color ( dom_html_font_element * ele , dom_string * color )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_font_element_set_color(ele := input_ele; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_font_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8f7589cf5ffd6df"></a>
## `dom_html_font_element_set_face`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_font_element *` | Параметр исходного C-объявления. |
| `face` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_font_element_set_face ( dom_html_font_element * ele , dom_string * face )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_font_element_set_face(ele := input_ele; face := input_face)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_font_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d3a50cd451e126ca"></a>
## `dom_html_font_element_set_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_font_element *` | Параметр исходного C-объявления. |
| `size` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_font_element_set_size ( dom_html_font_element * ele , dom_string * size )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_font_element_set_size(ele := input_ele; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_font_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf7f068a88a7bdf1"></a>
## `dom_html_form_element_get_accept_charset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_form_element *` | Параметр исходного C-объявления. |
| `accept_charset` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_form_element_get_accept_charset ( dom_html_form_element * ele , dom_string * * accept_charset )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_form_element_get_accept_charset(ele := input_ele; accept_charset := input_accept_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_511731d00cf621d7"></a>
## `dom_html_form_element_get_action`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_form_element *` | Параметр исходного C-объявления. |
| `action` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_form_element_get_action ( dom_html_form_element * ele , dom_string * * action )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_form_element_get_action(ele := input_ele; action := input_action)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1687bde682a20db7"></a>
## `dom_html_form_element_get_elements`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_form_element *` | object формы |
| `col` | `struct dom_html_collection * *` | Коллекция элементов управления формой |

```c
dom_exception dom_html_form_element_get_elements ( dom_html_form_element * ele , struct dom_html_collection * * col )
```

Получите элементы управления формой под этим элементом формы.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_form_element_get_elements(ele := input_ele; col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.c:162](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L162) · [html_form_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L18)


<a id="method-capi_bb84e603a43c6775"></a>
## `dom_html_form_element_get_enctype`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_form_element *` | Параметр исходного C-объявления. |
| `enctype` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_form_element_get_enctype ( dom_html_form_element * ele , dom_string * * enctype )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_form_element_get_enctype(ele := input_ele; enctype := input_enctype)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28592d1167b2e5cd"></a>
## `dom_html_form_element_get_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_form_element *` | object формы |
| `len` | `uint32_t *` | Количество элементов управления |

```c
dom_exception dom_html_form_element_get_length ( dom_html_form_element * ele , uint32_t * len )
```

Получить количество элементов управления формы под этим элементом формы.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_form_element_get_length(ele := input_ele; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.c:182](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L182) · [html_form_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L20)


<a id="method-capi_de9e437feb9669e9"></a>
## `dom_html_form_element_get_method`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_form_element *` | Параметр исходного C-объявления. |
| `method` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_form_element_get_method ( dom_html_form_element * ele , dom_string * * method )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_form_element_get_method(ele := input_ele; method := input_method)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_748cf4e2c7674602"></a>
## `dom_html_form_element_get_target`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_form_element *` | Параметр исходного C-объявления. |
| `target` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_form_element_get_target ( dom_html_form_element * ele , dom_string * * target )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_form_element_get_target(ele := input_ele; target := input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a4caa5f9232517cf"></a>
## `dom_html_form_element_reset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_form_element *` | object формы |

```c
dom_exception dom_html_form_element_reset ( dom_html_form_element * ele )
```

Сбросить эту форму

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_form_element_reset(ele := input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.c:275](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L275) · [html_form_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L54)


<a id="method-capi_c246d2a418376b82"></a>
## `dom_html_form_element_set_accept_charset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_form_element *` | Параметр исходного C-объявления. |
| `accept_charset` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_form_element_set_accept_charset ( dom_html_form_element * ele , dom_string * accept_charset )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_form_element_set_accept_charset(ele := input_ele; accept_charset := input_accept_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_85ae3ed7f4bade9e"></a>
## `dom_html_form_element_set_action`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_form_element *` | Параметр исходного C-объявления. |
| `action` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_form_element_set_action ( dom_html_form_element * ele , dom_string * action )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_form_element_set_action(ele := input_ele; action := input_action)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7cbdae01e628c791"></a>
## `dom_html_form_element_set_enctype`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_form_element *` | Параметр исходного C-объявления. |
| `enctype` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_form_element_set_enctype ( dom_html_form_element * ele , dom_string * enctype )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_form_element_set_enctype(ele := input_ele; enctype := input_enctype)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_149d134424d6c3e6"></a>
## `dom_html_form_element_set_method`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_form_element *` | Параметр исходного C-объявления. |
| `method` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_form_element_set_method ( dom_html_form_element * ele , dom_string * method )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_form_element_set_method(ele := input_ele; method := input_method)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9abb2c28aa279855"></a>
## `dom_html_form_element_set_target`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_form_element *` | Параметр исходного C-объявления. |
| `target` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_form_element_set_target ( dom_html_form_element * ele , dom_string * target )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_form_element_set_target(ele := input_ele; target := input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c78042ced323cd5e"></a>
## `dom_html_form_element_submit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_form_element *` | object формы |

```c
dom_exception dom_html_form_element_submit ( dom_html_form_element * ele )
```

Отправьте эту форму

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_form_element_submit(ele := input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.c:253](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L253) · [html_form_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L53)


<a id="method-capi_95730103e6e00902"></a>
## `dom_html_frame_element_get_content_document`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_frame_element *` | Параметр исходного C-объявления. |
| `content_document` | `dom_document * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_element_get_content_document ( dom_html_frame_element * ele , dom_document * * content_document )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_get_content_document(ele := input_ele; content_document := input_content_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9531d9e1230ee56f"></a>
## `dom_html_frame_element_get_frame_border`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_frame_element *` | Параметр исходного C-объявления. |
| `frame_border` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_element_get_frame_border ( dom_html_frame_element * element , dom_string * * frame_border )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_get_frame_border(element := input_element; frame_border := input_frame_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1450ffecbc2dadf2"></a>
## `dom_html_frame_element_get_long_desc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_frame_element *` | Параметр исходного C-объявления. |
| `long_desc` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_element_get_long_desc ( dom_html_frame_element * ele , dom_string * * long_desc )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_get_long_desc(ele := input_ele; long_desc := input_long_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4b79445e6feb6b7"></a>
## `dom_html_frame_element_get_margin_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_frame_element *` | Параметр исходного C-объявления. |
| `margin_height` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_element_get_margin_height ( dom_html_frame_element * element , dom_string * * margin_height )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_get_margin_height(element := input_element; margin_height := input_margin_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9b2558f25b1e4077"></a>
## `dom_html_frame_element_get_margin_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_frame_element *` | Параметр исходного C-объявления. |
| `margin_width` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_element_get_margin_width ( dom_html_frame_element * element , dom_string * * margin_width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_get_margin_width(element := input_element; margin_width := input_margin_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cab28fb174e148d6"></a>
## `dom_html_frame_element_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_frame_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_element_get_name ( dom_html_frame_element * element , dom_string * * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_get_name(element := input_element; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24cebd5d3228323e"></a>
## `dom_html_frame_element_get_no_resize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_frame_element *` | object dom_html_frame_element |
| `no_resize` | `bool *` | Статус |

```c
dom_exception dom_html_frame_element_get_no_resize ( dom_html_frame_element * ele , bool * no_resize )
```

Получите свойство no_resize.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_get_no_resize(ele := input_ele; no_resize := input_no_resize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_frame_element.c#L87) · [html_frame_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L63)


<a id="method-capi_f78c74dc371f36d4"></a>
## `dom_html_frame_element_get_scrolling`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_frame_element *` | Параметр исходного C-объявления. |
| `scrolling` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_element_get_scrolling ( dom_html_frame_element * element , dom_string * * scrolling )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_get_scrolling(element := input_element; scrolling := input_scrolling)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7672d615ad4cd300"></a>
## `dom_html_frame_element_get_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_frame_element *` | Параметр исходного C-объявления. |
| `src` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_element_get_src ( dom_html_frame_element * element , dom_string * * src )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_get_src(element := input_element; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_72886db98b1e9540"></a>
## `dom_html_frame_element_set_frame_border`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_frame_element *` | Параметр исходного C-объявления. |
| `frame_border` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_element_set_frame_border ( dom_html_frame_element * element , dom_string * frame_border )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_set_frame_border(element := input_element; frame_border := input_frame_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a5050c28d6db130b"></a>
## `dom_html_frame_element_set_long_desc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_frame_element *` | Параметр исходного C-объявления. |
| `long_desc` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_element_set_long_desc ( dom_html_frame_element * ele , dom_string * long_desc )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_set_long_desc(ele := input_ele; long_desc := input_long_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5deb98598541e078"></a>
## `dom_html_frame_element_set_margin_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_frame_element *` | Параметр исходного C-объявления. |
| `margin_height` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_element_set_margin_height ( dom_html_frame_element * element , dom_string * margin_height )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_set_margin_height(element := input_element; margin_height := input_margin_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4d6d1af58a17167"></a>
## `dom_html_frame_element_set_margin_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_frame_element *` | Параметр исходного C-объявления. |
| `margin_width` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_element_set_margin_width ( dom_html_frame_element * element , dom_string * margin_width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_set_margin_width(element := input_element; margin_width := input_margin_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0de56843edd022b"></a>
## `dom_html_frame_element_set_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_frame_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_element_set_name ( dom_html_frame_element * element , dom_string * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_set_name(element := input_element; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7125bfbb82eca3ff"></a>
## `dom_html_frame_element_set_no_resize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_frame_element *` | object dom_html_frame_element |
| `no_resize` | `bool` | Статус |

```c
dom_exception dom_html_frame_element_set_no_resize ( dom_html_frame_element * ele , bool no_resize )
```

Установите свойство no_resize.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_set_no_resize(ele := input_ele; no_resize := input_no_resize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_frame_element.c#L101) · [html_frame_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L60)


<a id="method-capi_9392a28ee25c092a"></a>
## `dom_html_frame_element_set_scrolling`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_frame_element *` | Параметр исходного C-объявления. |
| `scrolling` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_element_set_scrolling ( dom_html_frame_element * element , dom_string * scrolling )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_set_scrolling(element := input_element; scrolling := input_scrolling)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1c353ac0edb6c9c"></a>
## `dom_html_frame_element_set_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_frame_element *` | Параметр исходного C-объявления. |
| `src` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_element_set_src ( dom_html_frame_element * element , dom_string * src )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_element_set_src(element := input_element; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_60dbdcf2520fa3b3"></a>
## `dom_html_frame_set_element_get_cols`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_frame_set_element *` | Параметр исходного C-объявления. |
| `cols` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_set_element_get_cols ( dom_html_frame_set_element * ele , dom_string * * cols )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_set_element_get_cols(ele := input_ele; cols := input_cols)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frameset_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11dbe57f0d2cd84b"></a>
## `dom_html_frame_set_element_get_rows`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_frame_set_element *` | Параметр исходного C-объявления. |
| `rows` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_set_element_get_rows ( dom_html_frame_set_element * element , dom_string * * rows )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_set_element_get_rows(element := input_element; rows := input_rows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frameset_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50adab5fbbfd110c"></a>
## `dom_html_frame_set_element_set_cols`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_frame_set_element *` | Параметр исходного C-объявления. |
| `cols` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_set_element_set_cols ( dom_html_frame_set_element * ele , dom_string * cols )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_set_element_set_cols(ele := input_ele; cols := input_cols)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frameset_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9545585bb9ffce9a"></a>
## `dom_html_frame_set_element_set_rows`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_frame_set_element *` | Параметр исходного C-объявления. |
| `rows` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_frame_set_element_set_rows ( dom_html_frame_set_element * element , dom_string * rows )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_frame_set_element_set_rows(element := input_element; rows := input_rows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frameset_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c6774ccef3fffde"></a>
## `dom_html_head_element_get_profile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_html_head_element *` | Параметр исходного C-объявления. |
| `profile` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_head_element_get_profile ( struct dom_html_head_element * element , dom_string * * profile )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_head_element_get_profile(element := input_element; profile := input_profile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_head_element.h:15](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_head_element.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_85027bce02526144"></a>
## `dom_html_head_element_set_profile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_html_head_element *` | Параметр исходного C-объявления. |
| `profile` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_head_element_set_profile ( struct dom_html_head_element * element , dom_string * profile )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_head_element_set_profile(element := input_element; profile := input_profile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_head_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_head_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d1656782be4e8c1"></a>
## `dom_html_heading_element_get_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_heading_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_heading_element_get_align ( dom_html_heading_element * element , dom_string * * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_heading_element_get_align(element := input_element; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_heading_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_heading_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a7a6024aa0629e6"></a>
## `dom_html_heading_element_set_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_heading_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_heading_element_set_align ( dom_html_heading_element * element , dom_string * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_heading_element_set_align(element := input_element; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_heading_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_heading_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1abaed40a53ea318"></a>
## `dom_html_hr_element_get_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_hr_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_hr_element_get_align ( dom_html_hr_element * element , dom_string * * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_hr_element_get_align(element := input_element; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_hr_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2bff823caddce32d"></a>
## `dom_html_hr_element_get_no_shade`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_hr_element *` | object dom_html_hr_element |
| `no_shade` | `bool *` | Статус |

```c
dom_exception dom_html_hr_element_get_no_shade ( dom_html_hr_element * ele , bool * no_shade )
```

Получите свойство no_shade.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_hr_element_get_no_shade(ele := input_ele; no_shade := input_no_shade)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_hr_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_hr_element.c#L87) · [html_hr_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L17)


<a id="method-capi_ec9ee0c6585beed3"></a>
## `dom_html_hr_element_get_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_hr_element *` | Параметр исходного C-объявления. |
| `size` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_hr_element_get_size ( dom_html_hr_element * element , dom_string * * size )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_hr_element_get_size(element := input_element; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_hr_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12ea7eb98d1cfbc2"></a>
## `dom_html_hr_element_get_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_hr_element *` | Параметр исходного C-объявления. |
| `width` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_hr_element_get_width ( dom_html_hr_element * ele , dom_string * * width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_hr_element_get_width(ele := input_ele; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_hr_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6f954e5e74ae7a70"></a>
## `dom_html_hr_element_set_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_hr_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_hr_element_set_align ( dom_html_hr_element * element , dom_string * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_hr_element_set_align(element := input_element; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_hr_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9827d1b750fce76"></a>
## `dom_html_hr_element_set_no_shade`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_hr_element *` | object dom_html_hr_element |
| `no_shade` | `bool` | Статус |

```c
dom_exception dom_html_hr_element_set_no_shade ( dom_html_hr_element * ele , bool no_shade )
```

Установите свойство no_shade.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_hr_element_set_no_shade(ele := input_ele; no_shade := input_no_shade)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_hr_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_hr_element.c#L101) · [html_hr_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L20)


<a id="method-capi_6b2d5728f392a516"></a>
## `dom_html_hr_element_set_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_hr_element *` | Параметр исходного C-объявления. |
| `size` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_hr_element_set_size ( dom_html_hr_element * ele , dom_string * size )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_hr_element_set_size(ele := input_ele; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_hr_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a84edb39711baccc"></a>
## `dom_html_hr_element_set_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_hr_element *` | Параметр исходного C-объявления. |
| `width` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_hr_element_set_width ( dom_html_hr_element * ele , dom_string * width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_hr_element_set_width(ele := input_ele; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_hr_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b6dee0ec45cb7dc"></a>
## `dom_html_html_element_get_version`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_html_html_element *` | Параметр исходного C-объявления. |
| `version` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_html_element_get_version ( struct dom_html_html_element * element , dom_string * * version )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_html_element_get_version(element := input_element; version := input_version)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_html_element.h:15](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_html_element.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e2c650457db8d7ed"></a>
## `dom_html_html_element_set_version`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `struct dom_html_html_element *` | Параметр исходного C-объявления. |
| `version` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_html_element_set_version ( struct dom_html_html_element * element , dom_string * version )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_html_element_set_version(element := input_element; version := input_version)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_html_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_html_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50cee3c4d4c2950b"></a>
## `dom_html_iframe_element_get_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_get_align ( dom_html_iframe_element * element , dom_string * * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_align(element := input_element; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e9d2dc7bfb2ea65d"></a>
## `dom_html_iframe_element_get_content_document`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_iframe_element *` | object dom_html_iframe_element |
| `content_document` | `dom_document * *` | Возвращенный статус |

```c
dom_exception dom_html_iframe_element_get_content_document ( dom_html_iframe_element * ele , dom_document * * content_document )
```

Получите свойство content_document.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_content_document(ele := input_ele; content_document := input_content_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.c:199](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_iframe_element.c#L199) · [html_iframe_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L78)


<a id="method-capi_93d4605cb708bae3"></a>
## `dom_html_iframe_element_get_frame_border`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `frame_border` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_get_frame_border ( dom_html_iframe_element * element , dom_string * * frame_border )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_frame_border(element := input_element; frame_border := input_frame_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1447aa2fc6f5762b"></a>
## `dom_html_iframe_element_get_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `height` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_get_height ( dom_html_iframe_element * element , dom_string * * height )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_height(element := input_element; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_810188a857e656bb"></a>
## `dom_html_iframe_element_get_long_desc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `long_desc` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_get_long_desc ( dom_html_iframe_element * ele , dom_string * * long_desc )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_long_desc(ele := input_ele; long_desc := input_long_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bd33570d632c5bb7"></a>
## `dom_html_iframe_element_get_margin_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `margin_height` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_get_margin_height ( dom_html_iframe_element * element , dom_string * * margin_height )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_margin_height(element := input_element; margin_height := input_margin_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4ad5a8355bccb5f"></a>
## `dom_html_iframe_element_get_margin_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `margin_width` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_get_margin_width ( dom_html_iframe_element * element , dom_string * * margin_width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_margin_width(element := input_element; margin_width := input_margin_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb5a418e38a6c4dc"></a>
## `dom_html_iframe_element_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_get_name ( dom_html_iframe_element * element , dom_string * * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_name(element := input_element; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_88e8cb1cd59e35c6"></a>
## `dom_html_iframe_element_get_scrolling`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `scrolling` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_get_scrolling ( dom_html_iframe_element * element , dom_string * * scrolling )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_scrolling(element := input_element; scrolling := input_scrolling)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_048b0649a5b819b4"></a>
## `dom_html_iframe_element_get_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `src` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_get_src ( dom_html_iframe_element * element , dom_string * * src )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_src(element := input_element; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c05700b3c33bb5db"></a>
## `dom_html_iframe_element_get_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `width` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_get_width ( dom_html_iframe_element * element , dom_string * * width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_width(element := input_element; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a6359f6226d10801"></a>
## `dom_html_iframe_element_set_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_set_align ( dom_html_iframe_element * element , dom_string * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_align(element := input_element; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1feda9872e30cb5"></a>
## `dom_html_iframe_element_set_frame_border`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `frame_border` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_set_frame_border ( dom_html_iframe_element * element , dom_string * frame_border )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_frame_border(element := input_element; frame_border := input_frame_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28f2d2b90243a398"></a>
## `dom_html_iframe_element_set_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `height` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_set_height ( dom_html_iframe_element * element , dom_string * height )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_height(element := input_element; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe3c955b486c20e4"></a>
## `dom_html_iframe_element_set_long_desc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `long_desc` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_set_long_desc ( dom_html_iframe_element * ele , dom_string * long_desc )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_long_desc(ele := input_ele; long_desc := input_long_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a5b74775b0491fe4"></a>
## `dom_html_iframe_element_set_margin_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `margin_height` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_set_margin_height ( dom_html_iframe_element * element , dom_string * margin_height )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_margin_height(element := input_element; margin_height := input_margin_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_64a5e0daeb352054"></a>
## `dom_html_iframe_element_set_margin_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `margin_width` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_set_margin_width ( dom_html_iframe_element * element , dom_string * margin_width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_margin_width(element := input_element; margin_width := input_margin_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_87781663236e25e8"></a>
## `dom_html_iframe_element_set_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_set_name ( dom_html_iframe_element * element , dom_string * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_name(element := input_element; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3c3201529f8a0d5"></a>
## `dom_html_iframe_element_set_scrolling`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `scrolling` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_set_scrolling ( dom_html_iframe_element * element , dom_string * scrolling )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_scrolling(element := input_element; scrolling := input_scrolling)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70ef1e8a7c10e6b0"></a>
## `dom_html_iframe_element_set_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `src` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_set_src ( dom_html_iframe_element * element , dom_string * src )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_src(element := input_element; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_027d2b6b63600135"></a>
## `dom_html_iframe_element_set_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Параметр исходного C-объявления. |
| `width` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_iframe_element_set_width ( dom_html_iframe_element * element , dom_string * width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_width(element := input_element; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e59ab68e8ad3d79"></a>
## `dom_html_image_element_get_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_get_align ( dom_html_image_element * image , dom_string * * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_get_align(image := input_image; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_270ae065e89b3a5f"></a>
## `dom_html_image_element_get_alt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `alt` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_get_alt ( dom_html_image_element * image , dom_string * * alt )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_get_alt(image := input_image; alt := input_alt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d67268888aa1406d"></a>
## `dom_html_image_element_get_border`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `border` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_get_border ( dom_html_image_element * image , dom_string * * border )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_get_border(image := input_image; border := input_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5dbd08a5802f8f0"></a>
## `dom_html_image_element_get_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `height` | `dom_ulong *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_get_height ( dom_html_image_element * image , dom_ulong * height )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_get_height(image := input_image; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70628f97947afbf0"></a>
## `dom_html_image_element_get_hspace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `hspace` | `dom_ulong *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_get_hspace ( dom_html_image_element * image , dom_ulong * hspace )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_get_hspace(image := input_image; hspace := input_hspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6bfc9964ffe6aa22"></a>
## `dom_html_image_element_get_is_map`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_image_element *` | object dom_html_image_element |
| `is_map` | `bool *` | Статус |

```c
dom_exception dom_html_image_element_get_is_map ( dom_html_image_element * ele , bool * is_map )
```

Получите свойство is_map.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_get_is_map(ele := input_ele; is_map := input_is_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.c:252](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_image_element.c#L252) · [html_image_element.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L86)


<a id="method-capi_6a9bfbc1f91a6289"></a>
## `dom_html_image_element_get_long_desc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `long_desc` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_get_long_desc ( dom_html_image_element * image , dom_string * * long_desc )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_get_long_desc(image := input_image; long_desc := input_long_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1bcc6c8a1584e411"></a>
## `dom_html_image_element_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_get_name ( dom_html_image_element * image , dom_string * * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_get_name(image := input_image; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7fbd190f9ffd8440"></a>
## `dom_html_image_element_get_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `src` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_get_src ( dom_html_image_element * image , dom_string * * src )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_get_src(image := input_image; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2356923ddb028de1"></a>
## `dom_html_image_element_get_use_map`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `use_map` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_get_use_map ( dom_html_image_element * image , dom_string * * use_map )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_get_use_map(image := input_image; use_map := input_use_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_657f2fa93ffc765c"></a>
## `dom_html_image_element_get_vspace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `vspace` | `dom_ulong *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_get_vspace ( dom_html_image_element * image , dom_ulong * vspace )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_get_vspace(image := input_image; vspace := input_vspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3b29c50e550657ae"></a>
## `dom_html_image_element_get_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `width` | `dom_ulong *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_get_width ( dom_html_image_element * image , dom_ulong * width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_get_width(image := input_image; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e829e32044e877d7"></a>
## `dom_html_image_element_set_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_set_align ( dom_html_image_element * image , dom_string * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_set_align(image := input_image; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_873a69dfdc8a3147"></a>
## `dom_html_image_element_set_alt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `alt` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_set_alt ( dom_html_image_element * image , dom_string * alt )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_set_alt(image := input_image; alt := input_alt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c35775acd8e41df"></a>
## `dom_html_image_element_set_border`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `border` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_set_border ( dom_html_image_element * image , dom_string * border )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_set_border(image := input_image; border := input_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6271f66bb712f65f"></a>
## `dom_html_image_element_set_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `height` | `dom_ulong` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_set_height ( dom_html_image_element * image , dom_ulong height )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_set_height(image := input_image; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f17c7e3146e84d0"></a>
## `dom_html_image_element_set_hspace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `hspace` | `dom_ulong` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_set_hspace ( dom_html_image_element * image , dom_ulong hspace )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_set_hspace(image := input_image; hspace := input_hspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49c47008ed6c8ad9"></a>
## `dom_html_image_element_set_is_map`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_image_element *` | object dom_html_image_element |
| `is_map` | `bool` | Статус |

```c
dom_exception dom_html_image_element_set_is_map ( dom_html_image_element * ele , bool is_map )
```

Установите свойство is_map.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_set_is_map(ele := input_ele; is_map := input_is_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.c:266](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_image_element.c#L266) · [html_image_element.h:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L89)


<a id="method-capi_44fe7d51fb490555"></a>
## `dom_html_image_element_set_long_desc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `long_desc` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_set_long_desc ( dom_html_image_element * image , dom_string * long_desc )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_set_long_desc(image := input_image; long_desc := input_long_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52d897eb37042889"></a>
## `dom_html_image_element_set_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_set_name ( dom_html_image_element * image , dom_string * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_set_name(image := input_image; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c360c6e7ccb9466"></a>
## `dom_html_image_element_set_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `src` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_set_src ( dom_html_image_element * image , dom_string * src )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_set_src(image := input_image; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ba920c62b60384cb"></a>
## `dom_html_image_element_set_use_map`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `use_map` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_set_use_map ( dom_html_image_element * image , dom_string * use_map )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_set_use_map(image := input_image; use_map := input_use_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9fac7d69d80931e"></a>
## `dom_html_image_element_set_vspace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `vspace` | `dom_ulong` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_set_vspace ( dom_html_image_element * image , dom_ulong vspace )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_set_vspace(image := input_image; vspace := input_vspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:77](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bf01553d280e449b"></a>
## `dom_html_image_element_set_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `dom_html_image_element *` | Параметр исходного C-объявления. |
| `width` | `dom_ulong` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_image_element_set_width ( dom_html_image_element * image , dom_ulong width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_image_element_set_width(image := input_image; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55465c380e16d950"></a>
## `dom_html_input_element_blur`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_input_element *` | object формы |

```c
dom_exception dom_html_input_element_blur ( dom_html_input_element * ele )
```

Размытие этого элемента управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_blur(ele := input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:463](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L463) · [html_input_element.h:122](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L122)


<a id="method-capi_f5814ba39534c6c3"></a>
## `dom_html_input_element_click`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_input_element *` | object формы |

```c
dom_exception dom_html_input_element_click ( dom_html_input_element * ele )
```

Нажмите на этот элемент управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_click(ele := input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:523](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L523) · [html_input_element.h:125](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L125)


<a id="method-capi_6786063f49a1ee52"></a>
## `dom_html_input_element_focus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_input_element *` | object формы |

```c
dom_exception dom_html_input_element_focus ( dom_html_input_element * ele )
```

Сосредоточьте этот элемент управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_focus(ele := input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:483](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L483) · [html_input_element.h:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L123)


<a id="method-capi_7ca57ad5a28fb272"></a>
## `dom_html_input_element_get_accept`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `accept` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_accept ( dom_html_input_element * input , dom_string * * accept )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_accept(input := input_input; accept := input_accept)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7153e33a136344b7"></a>
## `dom_html_input_element_get_access_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `access_key` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_access_key ( dom_html_input_element * input , dom_string * * access_key )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_access_key(input := input_input; access_key := input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_390a8211bc3367d0"></a>
## `dom_html_input_element_get_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_align ( dom_html_input_element * input , dom_string * * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_align(input := input_input; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_18f02fae6dd59242"></a>
## `dom_html_input_element_get_alt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `alt` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_alt ( dom_html_input_element * input , dom_string * * alt )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_alt(input := input_input; alt := input_alt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_382893322c54de57"></a>
## `dom_html_input_element_get_checked`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | object dom_html_input_element |
| `checked` | `bool *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_checked ( dom_html_input_element * input , bool * checked )
```

Получить проверенное имущество

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_checked(input := input_input; checked := input_checked)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:159](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L159) · [html_input_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L59)


<a id="method-capi_6d67032cc2a46a01"></a>
## `dom_html_input_element_get_default_checked`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | object dom_html_input_element |
| `default_checked` | `bool *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_default_checked ( dom_html_input_element * input , bool * default_checked )
```

Получите свойство defaultChecked.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_default_checked(input := input_input; default_checked := input_default_checked)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:232](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L232) · [html_input_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L26)


<a id="method-capi_7fda0491e39f2897"></a>
## `dom_html_input_element_get_default_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | object dom_html_input_element |
| `default_value` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_default_value ( dom_html_input_element * input , dom_string * * default_value )
```

Получите свойство defaultValue.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_default_value(input := input_input; default_value := input_default_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:192](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L192) · [html_input_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L20)


<a id="method-capi_2cd56a0038463e07"></a>
## `dom_html_input_element_get_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | object dom_html_input_element |
| `disabled` | `bool *` | Возвращенный статус |

```c
dom_exception dom_html_input_element_get_disabled ( dom_html_input_element * input , bool * disabled )
```

Получить инвалидное имущество

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_disabled(input := input_input; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:103](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L103) · [html_input_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L65)


<a id="method-capi_0d3f24070fdf8bbb"></a>
## `dom_html_input_element_get_form`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `form` | `dom_html_form_element * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_form ( dom_html_input_element * input , dom_html_form_element * * form )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_form(input := input_input; form := input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8b4940db58b1269"></a>
## `dom_html_input_element_get_max_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `max_length` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_max_length ( dom_html_input_element * input , int32_t * max_length )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_max_length(input := input_input; max_length := input_max_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e9c637c65ca4e62b"></a>
## `dom_html_input_element_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_name ( dom_html_input_element * input , dom_string * * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_name(input := input_input; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:77](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ede9d40d39a46322"></a>
## `dom_html_input_element_get_read_only`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | object dom_html_input_element |
| `read_only` | `bool *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_read_only ( dom_html_input_element * input , bool * read_only )
```

Получите свойство readOnly.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_read_only(input := input_input; read_only := input_read_only)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:131](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L131) · [html_input_element.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L83)


<a id="method-capi_ebd2ef10d7ef2f3d"></a>
## `dom_html_input_element_get_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `size` | `dom_ulong *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_size ( dom_html_input_element * input , dom_ulong * size )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_size(input := input_input; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6c7d45c526673c73"></a>
## `dom_html_input_element_get_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `src` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_src ( dom_html_input_element * input , dom_string * * src )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_src(input := input_input; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_722e2265af08847f"></a>
## `dom_html_input_element_get_tab_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `tab_index` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_tab_index ( dom_html_input_element * input , int32_t * tab_index )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_tab_index(input := input_input; tab_index := input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8455057e974dcab1"></a>
## `dom_html_input_element_get_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_type ( dom_html_input_element * input , dom_string * * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_type(input := input_input; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:107](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_401414b6842cf83e"></a>
## `dom_html_input_element_get_use_map`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `use_map` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_use_map ( dom_html_input_element * input , dom_string * * use_map )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_use_map(input := input_input; use_map := input_use_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ef69e3801d2bf568"></a>
## `dom_html_input_element_get_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `value` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_get_value ( dom_html_input_element * input , dom_string * * value )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_get_value(input := input_input; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:116](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L116)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0cdcd96195f1c242"></a>
## `dom_html_input_element_select`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_input_element *` | object формы |

```c
dom_exception dom_html_input_element_select ( dom_html_input_element * ele )
```

Выберите этот элемент управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_select(ele := input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:503](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L503) · [html_input_element.h:124](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L124)


<a id="method-capi_676c5496b7514b67"></a>
## `dom_html_input_element_set_accept`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `accept` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_set_accept ( dom_html_input_element * input , dom_string * accept )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_set_accept(input := input_input; accept := input_accept)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_36d7faa55b8e6f22"></a>
## `dom_html_input_element_set_access_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `access_key` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_set_access_key ( dom_html_input_element * input , dom_string * access_key )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_set_access_key(input := input_input; access_key := input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_482d13d40748a60b"></a>
## `dom_html_input_element_set_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_set_align ( dom_html_input_element * input , dom_string * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_set_align(input := input_input; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d966aa62c648f77"></a>
## `dom_html_input_element_set_alt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `alt` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_set_alt ( dom_html_input_element * input , dom_string * alt )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_set_alt(input := input_input; alt := input_alt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2425e0d08692d18a"></a>
## `dom_html_input_element_set_checked`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | object dom_html_input_element |
| `checked` | `bool` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_set_checked ( dom_html_input_element * input , bool checked )
```

Установить проверенное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_set_checked(input := input_input; checked := input_checked)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:178](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L178) · [html_input_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L62)


<a id="method-capi_2ec129e88aa6052e"></a>
## `dom_html_input_element_set_default_checked`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | object dom_html_input_element |
| `default_checked` | `bool` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_set_default_checked ( dom_html_input_element * input , bool default_checked )
```

Установите свойство defaultChecked.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_set_default_checked(input := input_input; default_checked := input_default_checked)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L247) · [html_input_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L29)


<a id="method-capi_8f4bc41b617746d9"></a>
## `dom_html_input_element_set_default_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | object dom_html_input_element |
| `default_value` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_set_default_value ( dom_html_input_element * input , dom_string * default_value )
```

Установите свойство defaultValue.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_set_default_value(input := input_input; default_value := input_default_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:210](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L210) · [html_input_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L23)


<a id="method-capi_931ef66083aee89a"></a>
## `dom_html_input_element_set_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | object dom_html_input_element |
| `disabled` | `bool` | Статус |

```c
dom_exception dom_html_input_element_set_disabled ( dom_html_input_element * input , bool disabled )
```

Установить отключенное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_set_disabled(input := input_input; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:117](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L117) · [html_input_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L68)


<a id="method-capi_4758bbbf1a5d2fb2"></a>
## `dom_html_input_element_set_max_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `max_length` | `uint32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_set_max_length ( dom_html_input_element * input , uint32_t max_length )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_set_max_length(input := input_input; max_length := input_max_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b902b24ebb479cfd"></a>
## `dom_html_input_element_set_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_set_name ( dom_html_input_element * input , dom_string * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_set_name(input := input_input; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33674863fbfd973e"></a>
## `dom_html_input_element_set_read_only`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | object dom_html_input_element |
| `read_only` | `bool` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_set_read_only ( dom_html_input_element * input , bool read_only )
```

Установите свойство readOnly.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_set_read_only(input := input_input; read_only := input_read_only)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:145](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L145) · [html_input_element.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L86)


<a id="method-capi_d638dec61d6b0114"></a>
## `dom_html_input_element_set_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `size` | `dom_ulong` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_set_size ( dom_html_input_element * input , dom_ulong size )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_set_size(input := input_input; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L92)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b69e9358d3491e7"></a>
## `dom_html_input_element_set_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `src` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_set_src ( dom_html_input_element * input , dom_string * src )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_set_src(input := input_input; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:98](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_801c60260a23a4a3"></a>
## `dom_html_input_element_set_tab_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `tab_index` | `uint32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_set_tab_index ( dom_html_input_element * input , uint32_t tab_index )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_set_tab_index(input := input_input; tab_index := input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b16655879bbcc0ce"></a>
## `dom_html_input_element_set_use_map`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `use_map` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_set_use_map ( dom_html_input_element * input , dom_string * use_map )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_set_use_map(input := input_input; use_map := input_use_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:113](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3eeed90a8ad2a9a5"></a>
## `dom_html_input_element_set_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `dom_html_input_element *` | Параметр исходного C-объявления. |
| `value` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_input_element_set_value ( dom_html_input_element * input , dom_string * value )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_input_element_set_value(input := input_input; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:119](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47daf23bcb4b4c70"></a>
## `dom_html_isindex_element_get_form`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_isindex_element *` | dom_html_isindex_element |
| `form` | `struct dom_html_form_element * *` | Элемент формы |

```c
dom_exception dom_html_isindex_element_get_form ( dom_html_isindex_element * ele , struct dom_html_form_element * * form )
```

Получить элемент формы, содержащий этот элемент

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_isindex_element_get_form(ele := input_ele; form := input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_isindex_element.c:188](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_isindex_element.c#L188) · [html_isindex_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_isindex_element.h#L23)


<a id="method-capi_9293c2578e0adf88"></a>
## `dom_html_isindex_element_get_prompt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_isindex_element *` | Параметр исходного C-объявления. |
| `prompt` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_isindex_element_get_prompt ( dom_html_isindex_element * ele , dom_string * * prompt )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_isindex_element_get_prompt(ele := input_ele; prompt := input_prompt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_isindex_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_isindex_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2f515a745ad74de"></a>
## `dom_html_isindex_element_set_prompt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_isindex_element *` | Параметр исходного C-объявления. |
| `prompt` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_isindex_element_set_prompt ( dom_html_isindex_element * ele , dom_string * prompt )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_isindex_element_set_prompt(ele := input_ele; prompt := input_prompt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_isindex_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_isindex_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8be4cbea49bd8977"></a>
## `dom_html_label_element_get_access_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_label_element *` | Параметр исходного C-объявления. |
| `access_key` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_label_element_get_access_key ( dom_html_label_element * ele , dom_string * * access_key )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_label_element_get_access_key(ele := input_ele; access_key := input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_label_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b42e50bc2d8e7d76"></a>
## `dom_html_label_element_get_form`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_label_element *` | object dom_html_label_element |
| `form` | `dom_html_form_element * *` | Возвращенный object dom_htmlform_element. |

```c
dom_exception dom_html_label_element_get_form ( dom_html_label_element * ele , dom_html_form_element * * form )
```

Получите object dom_html_form_element.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_label_element_get_form(ele := input_ele; form := input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_label_element.c:145](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_label_element.c#L145) · [html_label_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L29)


<a id="method-capi_21dc87df11428144"></a>
## `dom_html_label_element_get_html_for`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_label_element *` | Параметр исходного C-объявления. |
| `html_for` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_label_element_get_html_for ( dom_html_label_element * ele , dom_string * * html_for )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_label_element_get_html_for(ele := input_ele; html_for := input_html_for)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_label_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_726bcc992c9cba30"></a>
## `dom_html_label_element_set_access_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_label_element *` | Параметр исходного C-объявления. |
| `access_key` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_label_element_set_access_key ( dom_html_label_element * ele , dom_string * access_key )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_label_element_set_access_key(ele := input_ele; access_key := input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_label_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9665f8ece46a1e88"></a>
## `dom_html_label_element_set_html_for`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_label_element *` | Параметр исходного C-объявления. |
| `html_for` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_label_element_set_html_for ( dom_html_label_element * ele , dom_string * html_for )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_label_element_set_html_for(ele := input_ele; html_for := input_html_for)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_label_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b409000bba9f9df5"></a>
## `dom_html_legend_element_get_access_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_legend_element *` | Параметр исходного C-объявления. |
| `access_key` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_legend_element_get_access_key ( dom_html_legend_element * element , dom_string * * access_key )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_legend_element_get_access_key(element := input_element; access_key := input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_legend_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e46ffbce9863e02a"></a>
## `dom_html_legend_element_get_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_legend_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_legend_element_get_align ( dom_html_legend_element * element , dom_string * * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_legend_element_get_align(element := input_element; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_legend_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c64015770f9fc4ec"></a>
## `dom_html_legend_element_get_form`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_legend_element *` | object dom_html_legend_element |
| `form` | `dom_html_form_element * *` | Возвращенный object dom_html_form_element. |

```c
dom_exception dom_html_legend_element_get_form ( dom_html_legend_element * ele , dom_html_form_element * * form )
```

Получите object dom_html_form_element.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_legend_element_get_form(ele := input_ele; form := input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_legend_element.c:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_legend_element.c#L89) · [html_legend_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L19)


<a id="method-capi_70b2d557b411a381"></a>
## `dom_html_legend_element_set_access_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_legend_element *` | Параметр исходного C-объявления. |
| `access_key` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_legend_element_set_access_key ( dom_html_legend_element * element , dom_string * access_key )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_legend_element_set_access_key(element := input_element; access_key := input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_legend_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_36d3b3942eee1b96"></a>
## `dom_html_legend_element_set_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_legend_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_legend_element_set_align ( dom_html_legend_element * ele , dom_string * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_legend_element_set_align(ele := input_ele; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_legend_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb6078bd07e44dbf"></a>
## `dom_html_li_element_get_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_li_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_li_element_get_type ( dom_html_li_element * ele , dom_string * * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_li_element_get_type(ele := input_ele; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_li_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_li_element.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0521480ab0582fd7"></a>
## `dom_html_li_element_get_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_li_element *` | object dom_html_li_element |
| `value` | `dom_long *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_li_element_get_value ( dom_html_li_element * ele , dom_long * value )
```

Получить значение свойства

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_li_element_get_value(ele := input_ele; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_li_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_li_element.c#L87) · [html_li_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_li_element.h#L19)


<a id="method-capi_2cab307926b1f108"></a>
## `dom_html_li_element_set_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_li_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_li_element_set_type ( dom_html_li_element * ele , dom_string * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_li_element_set_type(ele := input_ele; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_li_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_li_element.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c1556691d23648a"></a>
## `dom_html_li_element_set_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_li_element *` | object dom_html_li_element |
| `value` | `dom_long` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_li_element_set_value ( dom_html_li_element * ele , dom_long value )
```

Установите значение свойства

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_li_element_set_value(ele := input_ele; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_li_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_li_element.c#L99) · [html_li_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_li_element.h#L22)


<a id="method-capi_ceb51e58f3a0c9b8"></a>
## `dom_html_link_element_get_charset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | Параметр исходного C-объявления. |
| `charset` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_link_element_get_charset ( dom_html_link_element * ele , dom_string * * charset )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_get_charset(ele := input_ele; charset := input_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7da1ed8c9cd5c8e6"></a>
## `dom_html_link_element_get_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | object dom_html_link_element |
| `disabled` | `bool *` | Возвращенный статус |

```c
dom_exception dom_html_link_element_get_disabled ( dom_html_link_element * ele , bool * disabled )
```

Получить инвалидное имущество

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_get_disabled(ele := input_ele; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.c:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_link_element.c#L88) · [html_link_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L17)


<a id="method-capi_2a5d5be5f32e7f01"></a>
## `dom_html_link_element_get_href`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | Параметр исходного C-объявления. |
| `href` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_link_element_get_href ( dom_html_link_element * ele , dom_string * * href )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_get_href(ele := input_ele; href := input_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52919d4f14701941"></a>
## `dom_html_link_element_get_hreflang`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | Параметр исходного C-объявления. |
| `hreflang` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_link_element_get_hreflang ( dom_html_link_element * ele , dom_string * * hreflang )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_get_hreflang(ele := input_ele; hreflang := input_hreflang)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aefe105bb496c3de"></a>
## `dom_html_link_element_get_media`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | Параметр исходного C-объявления. |
| `media` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_link_element_get_media ( dom_html_link_element * ele , dom_string * * media )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_get_media(ele := input_ele; media := input_media)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f480c82c7595279"></a>
## `dom_html_link_element_get_rel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | Параметр исходного C-объявления. |
| `rel` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_link_element_get_rel ( dom_html_link_element * ele , dom_string * * rel )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_get_rel(ele := input_ele; rel := input_rel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_75dbc5adb35feaef"></a>
## `dom_html_link_element_get_rev`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | Параметр исходного C-объявления. |
| `rev` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_link_element_get_rev ( dom_html_link_element * ele , dom_string * * rev )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_get_rev(ele := input_ele; rev := input_rev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c7125f17f4940eab"></a>
## `dom_html_link_element_get_target`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | Параметр исходного C-объявления. |
| `target` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_link_element_get_target ( dom_html_link_element * ele , dom_string * * target )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_get_target(ele := input_ele; target := input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a1ce7a8f921027d"></a>
## `dom_html_link_element_get_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_link_element_get_type ( dom_html_link_element * ele , dom_string * * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_get_type(ele := input_ele; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_abf16f58a7222a2f"></a>
## `dom_html_link_element_set_charset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | Параметр исходного C-объявления. |
| `charset` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_link_element_set_charset ( dom_html_link_element * ele , dom_string * charset )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_set_charset(ele := input_ele; charset := input_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38a255db1e79acb2"></a>
## `dom_html_link_element_set_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | object dom_html_link_element |
| `disabled` | `bool` | Статус |

```c
dom_exception dom_html_link_element_set_disabled ( dom_html_link_element * ele , bool disabled )
```

Установить отключенное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_set_disabled(ele := input_ele; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.c:102](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_link_element.c#L102) · [html_link_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L20)


<a id="method-capi_38a94e49a11de336"></a>
## `dom_html_link_element_set_href`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | Параметр исходного C-объявления. |
| `href` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_link_element_set_href ( dom_html_link_element * ele , dom_string * href )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_set_href(ele := input_ele; href := input_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96ad213cb6e9453a"></a>
## `dom_html_link_element_set_hreflang`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | Параметр исходного C-объявления. |
| `hreflang` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_link_element_set_hreflang ( dom_html_link_element * ele , dom_string * hreflang )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_set_hreflang(ele := input_ele; hreflang := input_hreflang)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f1cd2519116c12fe"></a>
## `dom_html_link_element_set_media`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | Параметр исходного C-объявления. |
| `media` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_link_element_set_media ( dom_html_link_element * ele , dom_string * media )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_set_media(ele := input_ele; media := input_media)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9eb0e54bab615c21"></a>
## `dom_html_link_element_set_rel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | Параметр исходного C-объявления. |
| `rel` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_link_element_set_rel ( dom_html_link_element * ele , dom_string * rel )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_set_rel(ele := input_ele; rel := input_rel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a32e0766f7960cad"></a>
## `dom_html_link_element_set_rev`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | Параметр исходного C-объявления. |
| `rev` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_link_element_set_rev ( dom_html_link_element * ele , dom_string * rev )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_set_rev(ele := input_ele; rev := input_rev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23b282b9bf008455"></a>
## `dom_html_link_element_set_target`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | Параметр исходного C-объявления. |
| `target` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_link_element_set_target ( dom_html_link_element * ele , dom_string * target )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_set_target(ele := input_ele; target := input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_244a6647ebe9ec62"></a>
## `dom_html_link_element_set_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_link_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_link_element_set_type ( dom_html_link_element * ele , dom_string * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_link_element_set_type(ele := input_ele; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d0798b1968b3f98f"></a>
## `dom_html_map_element_get_areas`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_map_element *` | object dom_html_map_element |
| `areas` | `dom_html_collection * *` | Возвращенный object dom_html_collection. |

```c
dom_exception dom_html_map_element_get_areas ( dom_html_map_element * ele , dom_html_collection * * areas )
```

Получить собственность на территории

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_map_element_get_areas(ele := input_ele; areas := input_areas)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_map_element.c:205](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_map_element.c#L205) · [html_map_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L25)


<a id="method-capi_6af88a98190ca9c8"></a>
## `dom_html_map_element_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_map_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_map_element_get_name ( dom_html_map_element * ele , dom_string * * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_map_element_get_name(ele := input_ele; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_map_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cea96c66c5894016"></a>
## `dom_html_map_element_set_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_map_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_map_element_set_name ( dom_html_map_element * ele , dom_string * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_map_element_set_name(ele := input_ele; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_map_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31025f73f526ada3"></a>
## `dom_html_menu_element_get_compact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_menu_element *` | object dom_html_menu_element |
| `compact` | `bool *` | Статус |

```c
dom_exception dom_html_menu_element_get_compact ( dom_html_menu_element * ele , bool * compact )
```

Получите компактное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_menu_element_get_compact(ele := input_ele; compact := input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_menu_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_menu_element.c#L87) · [html_menu_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_menu_element.h#L17)


<a id="method-capi_6b3e802bbe7b39a0"></a>
## `dom_html_menu_element_set_compact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_menu_element *` | object dom_html_menu_element |
| `compact` | `bool` | Статус |

```c
dom_exception dom_html_menu_element_set_compact ( dom_html_menu_element * ele , bool compact )
```

Установите свойство компактности

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_menu_element_set_compact(ele := input_ele; compact := input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_menu_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_menu_element.c#L101) · [html_menu_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_menu_element.h#L20)


<a id="method-capi_5af734f40497c23d"></a>
## `dom_html_meta_element_get_content`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_meta_element *` | Параметр исходного C-объявления. |
| `content` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_meta_element_get_content ( dom_html_meta_element * ele , dom_string * * content )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_meta_element_get_content(ele := input_ele; content := input_content)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_meta_element.h:15](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_004bc4421db0f779"></a>
## `dom_html_meta_element_get_http_equiv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_meta_element *` | Параметр исходного C-объявления. |
| `http_equiv` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_meta_element_get_http_equiv ( dom_html_meta_element * ele , dom_string * * http_equiv )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_meta_element_get_http_equiv(ele := input_ele; http_equiv := input_http_equiv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_meta_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7cbdca6dab67646a"></a>
## `dom_html_meta_element_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_meta_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_meta_element_get_name ( dom_html_meta_element * ele , dom_string * * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_meta_element_get_name(ele := input_ele; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_meta_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eb3171381a113d44"></a>
## `dom_html_meta_element_get_scheme`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_meta_element *` | Параметр исходного C-объявления. |
| `scheme` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_meta_element_get_scheme ( dom_html_meta_element * ele , dom_string * * scheme )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_meta_element_get_scheme(ele := input_ele; scheme := input_scheme)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_meta_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c119d16d02f9cb56"></a>
## `dom_html_meta_element_set_content`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_meta_element *` | Параметр исходного C-объявления. |
| `content` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_meta_element_set_content ( dom_html_meta_element * ele , dom_string * content )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_meta_element_set_content(ele := input_ele; content := input_content)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_meta_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_64cab9d07cabad98"></a>
## `dom_html_meta_element_set_http_equiv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_meta_element *` | Параметр исходного C-объявления. |
| `http_equiv` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_meta_element_set_http_equiv ( dom_html_meta_element * ele , dom_string * http_equiv )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_meta_element_set_http_equiv(ele := input_ele; http_equiv := input_http_equiv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_meta_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_25f46a2611f526b8"></a>
## `dom_html_meta_element_set_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_meta_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_meta_element_set_name ( dom_html_meta_element * ele , dom_string * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_meta_element_set_name(ele := input_ele; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_meta_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6f8d1c4c5877f752"></a>
## `dom_html_meta_element_set_scheme`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_meta_element *` | Параметр исходного C-объявления. |
| `scheme` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_meta_element_set_scheme ( dom_html_meta_element * ele , dom_string * scheme )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_meta_element_set_scheme(ele := input_ele; scheme := input_scheme)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_meta_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_83bb31acadd4ec2f"></a>
## `dom_html_mod_element_get_cite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_mod_element *` | Параметр исходного C-объявления. |
| `cite` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_mod_element_get_cite ( dom_html_mod_element * ele , dom_string * * cite )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_mod_element_get_cite(ele := input_ele; cite := input_cite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_mod_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_mod_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e19d3891d29e9588"></a>
## `dom_html_mod_element_get_date_time`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_mod_element *` | Параметр исходного C-объявления. |
| `date_time` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_mod_element_get_date_time ( dom_html_mod_element * ele , dom_string * * date_time )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_mod_element_get_date_time(ele := input_ele; date_time := input_date_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_mod_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_mod_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b25532eca33301d4"></a>
## `dom_html_mod_element_set_cite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_mod_element *` | Параметр исходного C-объявления. |
| `cite` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_mod_element_set_cite ( dom_html_mod_element * ele , dom_string * cite )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_mod_element_set_cite(ele := input_ele; cite := input_cite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_mod_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_mod_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c34e5c5b5f949d95"></a>
## `dom_html_mod_element_set_date_time`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_mod_element *` | Параметр исходного C-объявления. |
| `date_time` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_mod_element_set_date_time ( dom_html_mod_element * ele , dom_string * date_time )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_mod_element_set_date_time(ele := input_ele; date_time := input_date_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_mod_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_mod_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a2842094c11291b9"></a>
## `dom_html_object_element_get_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_align ( dom_html_object_element * object , dom_string * * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_align(object := input_object; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13be4bffc367081e"></a>
## `dom_html_object_element_get_archive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `archive` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_archive ( dom_html_object_element * object , dom_string * * archive )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_archive(object := input_object; archive := input_archive)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_398c693a057404de"></a>
## `dom_html_object_element_get_border`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `border` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_border ( dom_html_object_element * object , dom_string * * border )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_border(object := input_object; border := input_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55ede9614fdf5094"></a>
## `dom_html_object_element_get_code`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `code` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_code ( dom_html_object_element * object , dom_string * * code )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_code(object := input_object; code := input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_16950719823a6fa2"></a>
## `dom_html_object_element_get_code_base`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `code_base` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_code_base ( dom_html_object_element * object , dom_string * * code_base )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_code_base(object := input_object; code_base := input_code_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_17f4bd675617e476"></a>
## `dom_html_object_element_get_code_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `code_type` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_code_type ( dom_html_object_element * object , dom_string * * code_type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_code_type(object := input_object; code_type := input_code_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2be378bc177468d9"></a>
## `dom_html_object_element_get_content_document`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `content_document` | `dom_document * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_content_document ( dom_html_object_element * object , dom_document * * content_document )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_content_document(object := input_object; content_document := input_content_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:126](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0407533a87107d31"></a>
## `dom_html_object_element_get_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `data` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_data ( dom_html_object_element * object , dom_string * * data )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_data(object := input_object; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5c8ddff79c1b447"></a>
## `dom_html_object_element_get_declare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `declare` | `bool *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_declare ( dom_html_object_element * ele , bool * declare )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_declare(ele := input_ele; declare := input_declare)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63617727dbe9cafd"></a>
## `dom_html_object_element_get_form`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `form` | `dom_html_form_element * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_form ( dom_html_object_element * ele , dom_html_form_element * * form )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_form(ele := input_ele; form := input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a60761464e4e066"></a>
## `dom_html_object_element_get_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `height` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_height ( dom_html_object_element * object , dom_string * * height )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_height(object := input_object; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cfe511fbca34bd21"></a>
## `dom_html_object_element_get_hspace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `hspace` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_hspace ( dom_html_object_element * object , int32_t * hspace )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_hspace(object := input_object; hspace := input_hspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:108](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f512721edaa8532e"></a>
## `dom_html_object_element_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_name ( dom_html_object_element * object , dom_string * * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_name(object := input_object; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c2c26b4e5336b81"></a>
## `dom_html_object_element_get_standby`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `standby` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_standby ( dom_html_object_element * object , dom_string * * standby )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_standby(object := input_object; standby := input_standby)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d49732ad2012a1c5"></a>
## `dom_html_object_element_get_tab_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `tab_index` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_tab_index ( dom_html_object_element * object , int32_t * tab_index )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_tab_index(object := input_object; tab_index := input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:114](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_259e17b97aa8432f"></a>
## `dom_html_object_element_get_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_type ( dom_html_object_element * object , dom_string * * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_type(object := input_object; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fd53723288836a62"></a>
## `dom_html_object_element_get_use_map`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `use_map` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_use_map ( dom_html_object_element * object , dom_string * * use_map )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_use_map(object := input_object; use_map := input_use_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:96](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_545d02f402d0fe8f"></a>
## `dom_html_object_element_get_vspace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `vspace` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_vspace ( dom_html_object_element * object , int32_t * vspace )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_vspace(object := input_object; vspace := input_vspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_320991ecd1590978"></a>
## `dom_html_object_element_get_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `width` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_get_width ( dom_html_object_element * object , dom_string * * width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_get_width(object := input_object; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:102](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_da5db566effda1d8"></a>
## `dom_html_object_element_set_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_align ( dom_html_object_element * object , dom_string * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_align(object := input_object; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4fb71d98ea3ce46"></a>
## `dom_html_object_element_set_archive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `archive` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_archive ( dom_html_object_element * object , dom_string * archive )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_archive(object := input_object; archive := input_archive)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_92469c796b6ff96d"></a>
## `dom_html_object_element_set_border`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `border` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_border ( dom_html_object_element * object , dom_string * border )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_border(object := input_object; border := input_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7215c826d99e40b"></a>
## `dom_html_object_element_set_code`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `code` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_code ( dom_html_object_element * object , dom_string * code )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_code(object := input_object; code := input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47f2b12cf3e0f2c4"></a>
## `dom_html_object_element_set_code_base`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `code_base` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_code_base ( dom_html_object_element * object , dom_string * code_base )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_code_base(object := input_object; code_base := input_code_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8254ee7065b1c4ce"></a>
## `dom_html_object_element_set_code_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `code_type` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_code_type ( dom_html_object_element * object , dom_string * code_type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_code_type(object := input_object; code_type := input_code_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e40494dda87b8690"></a>
## `dom_html_object_element_set_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `data` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_data ( dom_html_object_element * object , dom_string * data )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_data(object := input_object; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_977989ab3a244f45"></a>
## `dom_html_object_element_set_declare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `declare` | `bool` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_declare ( dom_html_object_element * ele , bool declare )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_declare(ele := input_ele; declare := input_declare)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d66c1efe398f7950"></a>
## `dom_html_object_element_set_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `height` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_height ( dom_html_object_element * object , dom_string * height )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_height(object := input_object; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d43ed3cfdb9b044"></a>
## `dom_html_object_element_set_hspace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `hspace` | `uint32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_hspace ( dom_html_object_element * object , uint32_t hspace )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_hspace(object := input_object; hspace := input_hspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff4b325b906e02b8"></a>
## `dom_html_object_element_set_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_name ( dom_html_object_element * object , dom_string * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_name(object := input_object; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:81](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L81)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f72ad3ccabdab38"></a>
## `dom_html_object_element_set_standby`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `standby` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_standby ( dom_html_object_element * object , dom_string * standby )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_standby(object := input_object; standby := input_standby)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46c8aed4972cfabc"></a>
## `dom_html_object_element_set_tab_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `tab_index` | `uint32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_tab_index ( dom_html_object_element * object , uint32_t tab_index )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_tab_index(object := input_object; tab_index := input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:117](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_130cc9f7adec57be"></a>
## `dom_html_object_element_set_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_type ( dom_html_object_element * object , dom_string * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_type(object := input_object; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6cdd4867e13fad46"></a>
## `dom_html_object_element_set_use_map`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `use_map` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_use_map ( dom_html_object_element * object , dom_string * use_map )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_use_map(object := input_object; use_map := input_use_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e894325f432c4106"></a>
## `dom_html_object_element_set_vspace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `vspace` | `uint32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_vspace ( dom_html_object_element * object , uint32_t vspace )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_vspace(object := input_object; vspace := input_vspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_083c827596cc8a08"></a>
## `dom_html_object_element_set_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `dom_html_object_element *` | Параметр исходного C-объявления. |
| `width` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_object_element_set_width ( dom_html_object_element * object , dom_string * width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_object_element_set_width(object := input_object; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:105](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L105)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_627845216757a3d8"></a>
## `dom_html_olist_element_get_compact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_olist_element *` | object dom_html_olist_element |
| `compact` | `bool *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_olist_element_get_compact ( dom_html_olist_element * ele , bool * compact )
```

Получите компактное свойство

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_olist_element_get_compact(ele := input_ele; compact := input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_olist_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_olist_element.c#L87) · [html_olist_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L18)


<a id="method-capi_23a36ed829811be4"></a>
## `dom_html_olist_element_get_start`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_olist_element *` | object dom_html_olist_element |
| `start` | `dom_long *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_olist_element_get_start ( dom_html_olist_element * ele , dom_long * start )
```

Начало Недвижимость

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_olist_element_get_start(ele := input_ele; start := input_start)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_olist_element.c:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_olist_element.c#L111) · [html_olist_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L24)


<a id="method-capi_84c97fa240693846"></a>
## `dom_html_olist_element_get_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_olist_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_olist_element_get_type ( dom_html_olist_element * ele , dom_string * * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_olist_element_get_type(ele := input_ele; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_olist_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8608881e7ec0779b"></a>
## `dom_html_olist_element_set_compact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_olist_element *` | object dom_html_olist_element |
| `compact` | `bool` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_olist_element_set_compact ( dom_html_olist_element * ele , bool compact )
```

Установите компактное свойство

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_olist_element_set_compact(ele := input_ele; compact := input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_olist_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_olist_element.c#L99) · [html_olist_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L21)


<a id="method-capi_8edcbe65c25e0f9e"></a>
## `dom_html_olist_element_set_start`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_olist_element *` | object dom_html_olist_element |
| `start` | `dom_long` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_olist_element_set_start ( dom_html_olist_element * ele , dom_long start )
```

Установите начальное свойство

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_olist_element_set_start(ele := input_ele; start := input_start)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_olist_element.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_olist_element.c#L123) · [html_olist_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L27)


<a id="method-capi_56028b3332958680"></a>
## `dom_html_olist_element_set_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_olist_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_olist_element_set_type ( dom_html_olist_element * ele , dom_string * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_olist_element_set_type(ele := input_ele; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_olist_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2809e42120f79bc3"></a>
## `dom_html_opt_group_element_get_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `opt_group` | `dom_html_opt_group_element *` | object dom_html_opt_group_element |
| `disabled` | `bool *` | Возвращенный статус |

```c
dom_exception dom_html_opt_group_element_get_disabled ( dom_html_opt_group_element * opt_group , bool * disabled )
```

Получить инвалидное имущество

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_opt_group_element_get_disabled(opt_group := input_opt_group; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_opt_group_element.c:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_opt_group_element.c#L90) · [html_opt_group_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L21)


<a id="method-capi_ddccbd493f1616c9"></a>
## `dom_html_opt_group_element_get_form`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `opt_group` | `dom_html_opt_group_element *` | Параметр исходного C-объявления. |
| `form` | `dom_html_form_element * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_opt_group_element_get_form ( dom_html_opt_group_element * opt_group , dom_html_form_element * * form )
```

**Native result:** `dom_exception`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [html_opt_group_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d80d1b6826934ae"></a>
## `dom_html_opt_group_element_get_label`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `opt_group` | `dom_html_opt_group_element *` | Параметр исходного C-объявления. |
| `label` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_opt_group_element_get_label ( dom_html_opt_group_element * opt_group , dom_string * * label )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_opt_group_element_get_label(opt_group := input_opt_group; label := input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_opt_group_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_711d37fbaef524e9"></a>
## `dom_html_opt_group_element_set_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `opt_group` | `dom_html_opt_group_element *` | object dom_html_opt_group_element |
| `disabled` | `bool` | Статус |

```c
dom_exception dom_html_opt_group_element_set_disabled ( dom_html_opt_group_element * opt_group , bool disabled )
```

Установить отключенное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_opt_group_element_set_disabled(opt_group := input_opt_group; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_opt_group_element.c:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_opt_group_element.c#L104) · [html_opt_group_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L24)


<a id="method-capi_0900db0ebfb5e66d"></a>
## `dom_html_opt_group_element_set_label`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `opt_group` | `dom_html_opt_group_element *` | Параметр исходного C-объявления. |
| `label` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_opt_group_element_set_label ( dom_html_opt_group_element * opt_group , dom_string * label )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_opt_group_element_set_label(opt_group := input_opt_group; label := input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_opt_group_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6064da74e61ddc54"></a>
## `dom_html_option_element_get_default_selected`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `option` | `dom_html_option_element *` | object dom_html_option_element |
| `default_selected` | `bool *` | pointer на местоположение для получения значения |

```c
dom_exception dom_html_option_element_get_default_selected ( dom_html_option_element * option , bool * default_selected )
```

Получите свойство defaultSelected.

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_option_element_get_default_selected(option := input_option; default_selected := input_default_selected)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L123) · [html_option_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L21)


<a id="method-capi_953bb1c777e43382"></a>
## `dom_html_option_element_get_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `option` | `dom_html_option_element *` | object dom_html_option_element |
| `disabled` | `bool *` | Возвращенный статус |

```c
dom_exception dom_html_option_element_get_disabled ( dom_html_option_element * option , bool * disabled )
```

Получить инвалидное имущество

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_option_element_get_disabled(option := input_option; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:274](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L274) · [html_option_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L33)


<a id="method-capi_28613e4d7584f674"></a>
## `dom_html_option_element_get_form`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `option` | `dom_html_option_element *` | Параметр исходного C-объявления. |
| `form` | `dom_html_form_element * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_option_element_get_form ( dom_html_option_element * option , dom_html_form_element * * form )
```

Публичные API

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_option_element_get_form(option := input_option; form := input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L93) · [html_option_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L18)


<a id="method-capi_c5a177184d7d8e78"></a>
## `dom_html_option_element_get_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `option` | `dom_html_option_element *` | object dom_html_option_element |
| `index` | `int32_t *` | pointer для получения index, начинающегося с нуля |

```c
dom_exception dom_html_option_element_get_index ( dom_html_option_element * option , int32_t * index )
```

Получите index этой опции в ее родительском элементе.

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_option_element_get_index(option := input_option; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:248](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L248) · [html_option_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L30)


<a id="method-capi_f37746753c57f07e"></a>
## `dom_html_option_element_get_label`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `option` | `dom_html_option_element *` | object dom_html_option_element |
| `label` | `dom_string * *` | pointer на место для получения метки |

```c
dom_exception dom_html_option_element_get_label ( dom_html_option_element * option , dom_string * * label )
```

Получить свойство метки

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_option_element_get_label(option := input_option; label := input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:302](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L302) · [html_option_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L39)


<a id="method-capi_6e42eb4232eee980"></a>
## `dom_html_option_element_get_selected`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `option` | `dom_html_option_element *` | object dom_html_option_element |
| `selected` | `bool *` | Возвращенный статус |

```c
dom_exception dom_html_option_element_get_selected ( dom_html_option_element * option , bool * selected )
```

Получить выбранную недвижимость

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_option_element_get_selected(option := input_option; selected := input_selected)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:338](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L338) · [html_option_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L45)


<a id="method-capi_fc27b625ad228843"></a>
## `dom_html_option_element_get_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `option` | `dom_html_option_element *` | object dom_html_option_element |
| `text` | `dom_string * *` | pointer на место для получения текста |

```c
dom_exception dom_html_option_element_get_text ( dom_html_option_element * option , dom_string * * text )
```

Получить текст, содержащийся в опции

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_option_element_get_text(option := input_option; text := input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:234](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L234) · [html_option_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L27)


<a id="method-capi_ebb5b5fc905c9d34"></a>
## `dom_html_option_element_get_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `option` | `dom_html_option_element *` | object dom_html_option_element |
| `value` | `dom_string * *` | pointer на местоположение для получения значения свойства |

```c
dom_exception dom_html_option_element_get_value ( dom_html_option_element * option , dom_string * * value )
```

Получить свойство значения

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_option_element_get_value(option := input_option; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:366](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L366) · [html_option_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L51)


<a id="method-capi_df040ba60c044e13"></a>
## `dom_html_option_element_set_default_selected`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `option` | `dom_html_option_element *` | object dom_html_option_element |
| `default_selected` | `bool` | Новая стоимость недвижимости |

```c
dom_exception dom_html_option_element_set_default_selected ( dom_html_option_element * option , bool default_selected )
```

Установите свойство defaultSelected.

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_option_element_set_default_selected(option := input_option; default_selected := input_default_selected)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:138](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L138) · [html_option_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L24)


<a id="method-capi_fd1ee1bc775e5e4f"></a>
## `dom_html_option_element_set_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `option` | `dom_html_option_element *` | object dom_html_option_element |
| `disabled` | `bool` | Статус |

```c
dom_exception dom_html_option_element_set_disabled ( dom_html_option_element * option , bool disabled )
```

Установить отключенное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_option_element_set_disabled(option := input_option; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:288](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L288) · [html_option_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L36)


<a id="method-capi_a4eee432c9262df7"></a>
## `dom_html_option_element_set_label`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `option` | `dom_html_option_element *` | object dom_html_option_element |
| `label` | `dom_string *` | Значение метки |

```c
dom_exception dom_html_option_element_set_label ( dom_html_option_element * option , dom_string * label )
```

Установите свойство метки

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_option_element_set_label(option := input_option; label := input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:320](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L320) · [html_option_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L42)


<a id="method-capi_19b85361600d53a0"></a>
## `dom_html_option_element_set_selected`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `option` | `dom_html_option_element *` | object dom_html_option_element |
| `selected` | `bool` | Статус |

```c
dom_exception dom_html_option_element_set_selected ( dom_html_option_element * option , bool selected )
```

Установить выбранное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_option_element_set_selected(option := input_option; selected := input_selected)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:352](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L352) · [html_option_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L48)


<a id="method-capi_3e97334399bfadd4"></a>
## `dom_html_option_element_set_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `option` | `dom_html_option_element *` | object dom_html_option_element |
| `value` | `dom_string *` | Стоимость недвижимости |

```c
dom_exception dom_html_option_element_set_value ( dom_html_option_element * option , dom_string * value )
```

Установите свойство значения

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_option_element_set_value(option := input_option; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:395](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L395) · [html_option_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L54)


<a id="method-capi_b9cd26c0e24f905c"></a>
## `dom_html_options_collection_get_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `col` | `dom_html_options_collection *` | object dom_html_options_collection |
| `len` | `uint32_t *` | Возвращаемая длина этой коллекции |

```c
dom_exception dom_html_options_collection_get_length ( dom_html_options_collection * col , uint32_t * len )
```

Получите длину этого dom_html_options_collection

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_options_collection_get_length(col := input_col; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_options_collection.c:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L90) · [html_options_collection.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L18)


<a id="method-capi_efc58562932d9a07"></a>
## `dom_html_options_collection_item`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `col` | `dom_html_options_collection *` | object dom_html_options_collection |
| `index` | `uint32_t` | Индексный номер, основанный на нуле |
| `node` | `struct dom_node * *` | Возвращенный object узла |

```c
dom_exception dom_html_options_collection_item ( dom_html_options_collection * col , uint32_t index , struct dom_node * * node )
```

Получить узел с определенным index

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_options_collection_item(col := input_col; index := input_index; node := input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_options_collection.c:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L120) · [html_options_collection.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L22)


<a id="method-capi_01728e8500111ac8"></a>
## `dom_html_options_collection_named_item`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `col` | `dom_html_options_collection *` | Коллекция |
| `name` | `dom_string *` | Имя целевого узла |
| `node` | `struct dom_node * *` | Возвращенный object узла |

```c
dom_exception dom_html_options_collection_named_item ( dom_html_options_collection * col , dom_string * name , struct dom_node * * node )
```

Получить узел в коллекции по имени

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_options_collection_named_item(col := input_col; name := input_name; node := input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_options_collection.c:134](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L134) · [html_options_collection.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L25)


<a id="method-capi_d182eee94abb5bfe"></a>
## `dom_html_options_collection_ref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `col` | `dom_html_options_collection *` | Параметр исходного C-объявления. |

```c
void dom_html_options_collection_ref ( dom_html_options_collection * col )
```

Запросить ссылку на эту коллекцию

col object коллекции

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_options_collection_ref(col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_options_collection.c:214](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L214) · [html_options_collection.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L29)


<a id="method-capi_f2f4baafd8a6c2be"></a>
## `dom_html_options_collection_set_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `col` | `dom_html_options_collection *` | object dom_html_options_collection |
| `len` | `uint32_t` | Длина этой коллекции, которая будет установлена |

```c
dom_exception dom_html_options_collection_set_length ( dom_html_options_collection * col , uint32_t len )
```

Установите длину этого dom_html_options_collection

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_options_collection_set_length(col := input_col; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_options_collection.c:103](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L103) · [html_options_collection.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L20)


<a id="method-capi_1c8e692e399103c1"></a>
## `dom_html_options_collection_unref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `col` | `dom_html_options_collection *` | Параметр исходного C-объявления. |

```c
void dom_html_options_collection_unref ( dom_html_options_collection * col )
```

Выпустите ссылку на эту коллекцию

col object коллекции

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_options_collection_unref(col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_options_collection.c:227](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L227) · [html_options_collection.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L30)


<a id="method-capi_d331d9a9e74d1387"></a>
## `dom_html_paragraph_element_get_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_paragraph_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_paragraph_element_get_align ( dom_html_paragraph_element * element , dom_string * * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_paragraph_element_get_align(element := input_element; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_paragraph_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_paragraph_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24853993c2922203"></a>
## `dom_html_paragraph_element_set_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_paragraph_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_paragraph_element_set_align ( dom_html_paragraph_element * element , dom_string * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_paragraph_element_set_align(element := input_element; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_paragraph_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_paragraph_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_686bb1682e00f2a2"></a>
## `dom_html_param_element_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_param_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_param_element_get_name ( dom_html_param_element * element , dom_string * * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_param_element_get_name(element := input_element; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_param_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5e9f4f3c793d490"></a>
## `dom_html_param_element_get_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_param_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_param_element_get_type ( dom_html_param_element * element , dom_string * * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_param_element_get_type(element := input_element; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_param_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff15db6b376d8f6f"></a>
## `dom_html_param_element_get_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_param_element *` | Параметр исходного C-объявления. |
| `value` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_param_element_get_value ( dom_html_param_element * ele , dom_string * * value )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_param_element_get_value(ele := input_ele; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_param_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e7bd58ba8e5fd4af"></a>
## `dom_html_param_element_get_value_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_param_element *` | Параметр исходного C-объявления. |
| `value_type` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_param_element_get_value_type ( dom_html_param_element * ele , dom_string * * value_type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_param_element_get_value_type(ele := input_ele; value_type := input_value_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_param_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1fa0071ee2ee6958"></a>
## `dom_html_param_element_set_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_param_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_param_element_set_name ( dom_html_param_element * element , dom_string * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_param_element_set_name(element := input_element; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_param_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4a15f00f5a709c0"></a>
## `dom_html_param_element_set_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_param_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_param_element_set_type ( dom_html_param_element * ele , dom_string * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_param_element_set_type(ele := input_ele; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_param_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d0c4450e4a2e349"></a>
## `dom_html_param_element_set_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_param_element *` | Параметр исходного C-объявления. |
| `value` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_param_element_set_value ( dom_html_param_element * ele , dom_string * value )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_param_element_set_value(ele := input_ele; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_param_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_248a8758a30142cf"></a>
## `dom_html_param_element_set_value_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_param_element *` | Параметр исходного C-объявления. |
| `value_type` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_param_element_set_value_type ( dom_html_param_element * ele , dom_string * value_type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_param_element_set_value_type(ele := input_ele; value_type := input_value_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_param_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_59e9bc499e30e9f1"></a>
## `dom_html_pre_element_get_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_pre_element *` | object dom_html_pre_element |
| `width` | `dom_long *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_pre_element_get_width ( dom_html_pre_element * element , dom_long * width )
```

Получить свойство ширины

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_pre_element_get_width(element := input_element; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_pre_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_pre_element.c#L87) · [html_pre_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_pre_element.h#L19)


<a id="method-capi_8e8e71714324d2a8"></a>
## `dom_html_pre_element_set_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_pre_element *` | object dom_html_pre_element |
| `width` | `dom_long` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_pre_element_set_width ( dom_html_pre_element * element , dom_long width )
```

Установите свойство ширины

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_pre_element_set_width(element := input_element; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_pre_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_pre_element.c#L99) · [html_pre_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_pre_element.h#L22)


<a id="method-capi_bf03b70c1c4007fe"></a>
## `dom_html_quote_element_get_cite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_quote_element *` | Параметр исходного C-объявления. |
| `cite` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_quote_element_get_cite ( dom_html_quote_element * element , dom_string * * cite )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_quote_element_get_cite(element := input_element; cite := input_cite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_quote_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_quote_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e34944334faae38"></a>
## `dom_html_quote_element_set_cite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_quote_element *` | Параметр исходного C-объявления. |
| `cite` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_quote_element_set_cite ( dom_html_quote_element * element , dom_string * cite )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_quote_element_set_cite(element := input_element; cite := input_cite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_quote_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_quote_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14d70a3053cc4998"></a>
## `dom_html_script_element_get_async`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_script_element *` | object dom_html_script_element |
| `async` | `bool *` | Если скрипт асинхронный |

```c
dom_exception dom_html_script_element_get_async ( dom_html_script_element * ele , bool * async )
```

Получить асинхронное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_get_async(ele := input_ele; async := input_async)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.c:223](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L223) · [html_script_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L39)


<a id="method-capi_140eb60c24f406d1"></a>
## `dom_html_script_element_get_charset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_script_element *` | Параметр исходного C-объявления. |
| `charset` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_script_element_get_charset ( dom_html_script_element * ele , dom_string * * charset )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_get_charset(ele := input_ele; charset := input_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d91acd652e37defc"></a>
## `dom_html_script_element_get_defer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_script_element *` | object dom_html_script_element |
| `defer` | `bool *` | Статус |

```c
dom_exception dom_html_script_element_get_defer ( dom_html_script_element * ele , bool * defer )
```

Получить свойство отсрочки

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_get_defer(ele := input_ele; defer := input_defer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.c:195](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L195) · [html_script_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L33)


<a id="method-capi_50e8ebaebb4186e0"></a>
## `dom_html_script_element_get_event`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_script_element *` | Параметр исходного C-объявления. |
| `event` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_script_element_get_event ( dom_html_script_element * element , dom_string * * event )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_get_event(element := input_element; event := input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0bebd2df0553fb1a"></a>
## `dom_html_script_element_get_flags`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_script_element *` | object dom_html_script_element |
| `flags` | `dom_html_script_element_flags *` | Где заполнять flag |

```c
dom_exception dom_html_script_element_get_flags ( dom_html_script_element * ele , dom_html_script_element_flags * flags )
```

Чтение flag внутреннего узла

**Результат:** DOM_NO_ERR об успехе

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_get_flags(ele := input_ele; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.c:279](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L279) · [html_script_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L27)


<a id="method-capi_2efbf7ca99e61e2e"></a>
## `dom_html_script_element_get_html_for`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_script_element *` | Параметр исходного C-объявления. |
| `html_for` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_script_element_get_html_for ( dom_html_script_element * element , dom_string * * html_for )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_get_html_for(element := input_element; html_for := input_html_for)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c1a785346584cae6"></a>
## `dom_html_script_element_get_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_script_element *` | Параметр исходного C-объявления. |
| `src` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_script_element_get_src ( dom_html_script_element * ele , dom_string * * src )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_get_src(ele := input_ele; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a18aef44e8a5188b"></a>
## `dom_html_script_element_get_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_script_element *` | object dom_html_script_element |
| `text` | `dom_string * *` | Возвращенный object dom_string. |

```c
dom_exception dom_html_script_element_get_text ( dom_html_script_element * element , dom_string * * text )
```

Получить свойство текста

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_get_text(element := input_element; text := input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.c:251](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L251) · [html_script_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L45)


<a id="method-capi_35b32f9fbc35b974"></a>
## `dom_html_script_element_get_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_script_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_script_element_get_type ( dom_html_script_element * ele , dom_string * * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_get_type(ele := input_ele; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d7db2515ec738fa"></a>
## `dom_html_script_element_set_async`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_script_element *` | object dom_html_script_element |
| `async` | `bool` | Если скрипт асинхронный |

```c
dom_exception dom_html_script_element_set_async ( dom_html_script_element * ele , bool async )
```

Установите свойство async

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_set_async(ele := input_ele; async := input_async)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.c:237](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L237) · [html_script_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L42)


<a id="method-capi_31d803238e17a5d8"></a>
## `dom_html_script_element_set_charset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_script_element *` | Параметр исходного C-объявления. |
| `charset` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_script_element_set_charset ( dom_html_script_element * ele , dom_string * charset )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_set_charset(ele := input_ele; charset := input_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12478cd0f63b29a0"></a>
## `dom_html_script_element_set_defer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_script_element *` | object dom_html_script_element |
| `defer` | `bool` | Статус |

```c
dom_exception dom_html_script_element_set_defer ( dom_html_script_element * ele , bool defer )
```

Установите свойство отсрочки

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_set_defer(ele := input_ele; defer := input_defer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.c:209](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L209) · [html_script_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L36)


<a id="method-capi_09a5bb87eae0c804"></a>
## `dom_html_script_element_set_event`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_script_element *` | Параметр исходного C-объявления. |
| `event` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_script_element_set_event ( dom_html_script_element * ele , dom_string * event )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_set_event(ele := input_ele; event := input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13bcd835af4136e3"></a>
## `dom_html_script_element_set_flags`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_script_element *` | object dom_html_script_element |
| `flags` | `dom_html_script_element_flags` | flag, которые нужно сохранить |

```c
dom_exception dom_html_script_element_set_flags ( dom_html_script_element * ele , dom_html_script_element_flags flags )
```

Установите flag внутреннего узла

**Результат:** DOM_NO_ERR об успехе

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_set_flags(ele := input_ele; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.c:298](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L298) · [html_script_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L30)


<a id="method-capi_d8ec4c56e86144ff"></a>
## `dom_html_script_element_set_html_for`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_script_element *` | Параметр исходного C-объявления. |
| `html_for` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_script_element_set_html_for ( dom_html_script_element * element , dom_string * html_for )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_set_html_for(element := input_element; html_for := input_html_for)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e9d73bd2799da372"></a>
## `dom_html_script_element_set_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_script_element *` | Параметр исходного C-объявления. |
| `src` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_script_element_set_src ( dom_html_script_element * ele , dom_string * src )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_set_src(ele := input_ele; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ed7a68525e8bfe1b"></a>
## `dom_html_script_element_set_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_script_element *` | object dom_html_script_element |
| `text` | `dom_string *` | Значение dom_string, которое необходимо установить. |

```c
dom_exception dom_html_script_element_set_text ( dom_html_script_element * element , dom_string * text )
```

Установите свойство текста

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_set_text(element := input_element; text := input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.c:265](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L265) · [html_script_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L48)


<a id="method-capi_8035f33ac346d87f"></a>
## `dom_html_script_element_set_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_script_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_script_element_set_type ( dom_html_script_element * ele , dom_string * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_script_element_set_type(ele := input_ele; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ae2fef6cdc3bf79b"></a>
## `dom_html_select_element_blur`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `struct dom_html_select_element *` | Элемент для размытия |

```c
dom_exception dom_html_select_element_blur ( struct dom_html_select_element * ele )
```

Размытие этого элемента управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_blur(ele := input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:687](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L687) · [html_select_element.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L84)


<a id="method-capi_bff1061d97c5f181"></a>
## `dom_html_select_element_focus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `struct dom_html_select_element *` | Элемент для фокусировки |

```c
dom_exception dom_html_select_element_focus ( struct dom_html_select_element * ele )
```

Сосредоточьте этот элемент управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_focus(ele := input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:707](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L707) · [html_select_element.h:85](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L85)


<a id="method-capi_f6e2d958cf0e1ec0"></a>
## `dom_html_select_element_get_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | object элемента |
| `disabled` | `bool *` | Возвращенный статус |

```c
dom_exception dom_html_select_element_get_disabled ( dom_html_select_element * ele , bool * disabled )
```

Отключен ли этот элемент

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_get_disabled(ele := input_ele; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:490](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L490) · [html_select_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L50)


<a id="method-capi_2700b8990220d450"></a>
## `dom_html_select_element_get_form`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | object dom_html_select_element |
| `form` | `dom_html_form_element * *` | pointer на место для получения формы |

```c
dom_exception dom_html_select_element_get_form ( dom_html_select_element * ele , dom_html_form_element * * form )
```

Получить форму, связанную с выбором

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_get_form(ele := input_ele; form := input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:458](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L458) · [html_select_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L40)


<a id="method-capi_7dab384888552642"></a>
## `dom_html_select_element_get_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | object элемента |
| `len` | `uint32_t *` | Возвращенный Лен |

```c
dom_exception dom_html_select_element_get_length ( dom_html_select_element * ele , uint32_t * len )
```

Получить количество опций в этом элементе выбора

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_get_length(ele := input_ele; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:416](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L416) · [html_select_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L35)


<a id="method-capi_8a40ba97213a57e3"></a>
## `dom_html_select_element_get_multiple`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | object элемента |
| `multiple` | `bool *` | Возвращенный статус |

```c
dom_exception dom_html_select_element_get_multiple ( dom_html_select_element * ele , bool * multiple )
```

Может ли этот элемент быть выбран несколько раз

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_get_multiple(ele := input_ele; multiple := input_multiple)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:518](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L518) · [html_select_element.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L55)


<a id="method-capi_dbd2c5732153f61c"></a>
## `dom_html_select_element_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | Элемент выбора |
| `name` | `dom_string * *` | pointer на местоположение для получения имени |

```c
dom_exception dom_html_select_element_get_name ( dom_html_select_element * ele , dom_string * * name )
```

Получить свойство имени

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_get_name(ele := input_ele; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:546](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L546) · [html_select_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L60)


<a id="method-capi_2db8606d1ad09627"></a>
## `dom_html_select_element_get_selected_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | object элемента |
| `index` | `int32_t *` | Возвращенный index |

```c
dom_exception dom_html_select_element_get_selected_index ( dom_html_select_element * ele , int32_t * index )
```

Получить порядковый index выбранного варианта

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_get_selected_index(ele := input_ele; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:199](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L199) · [html_select_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L25)


<a id="method-capi_2f7aac0e6793d12e"></a>
## `dom_html_select_element_get_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | Элемент выбора |
| `size` | `int32_t *` | pointer на местоположение для получения размера |

```c
dom_exception dom_html_select_element_get_size ( dom_html_select_element * ele , int32_t * size )
```

Получить свойство размера

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_get_size(ele := input_ele; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:579](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L579) · [html_select_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L65)


<a id="method-capi_9c3174129deb0c8f"></a>
## `dom_html_select_element_get_tab_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | Элемент выбора |
| `tab_index` | `int32_t *` | pointer на место для получения index вкладки |

```c
dom_exception dom_html_select_element_get_tab_index ( dom_html_select_element * ele , int32_t * tab_index )
```

Получить свойство tabindex

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_get_tab_index(ele := input_ele; tab_index := input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:607](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L607) · [html_select_element.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L70)


<a id="method-capi_e4f5fb370fb547a6"></a>
## `dom_html_select_element_get_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | Элемент выбора |
| `type` | `dom_string * *` | pointer на местоположение для получения type |

```c
dom_exception dom_html_select_element_get_type ( dom_html_select_element * ele , dom_string * * type )
```

Получить type управления выбором

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_get_type(ele := input_ele; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:173](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L173) · [html_select_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L22)


<a id="method-capi_7b009e187169dd64"></a>
## `dom_html_select_element_get_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | Элемент выбора |
| `value` | `dom_string * *` | pointer на местоположение для получения значения |

```c
dom_exception dom_html_select_element_get_value ( dom_html_select_element * ele , dom_string * * value )
```

Получить значение этого элемента управления формой

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_get_value(ele := input_ele; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:296](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L296) · [html_select_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L30)


<a id="method-capi_f1c90ccabe7672af"></a>
## `dom_html_select_element_remove`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | Параметр исходного C-объявления. |
| `index` | `int32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_select_element_remove ( dom_html_select_element * ele , int32_t index )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_remove(ele := input_ele; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_313f2d68462bba87"></a>
## `dom_html_select_element_set_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | object элемента |
| `disabled` | `bool` | Статус отключен |

```c
dom_exception dom_html_select_element_set_disabled ( dom_html_select_element * ele , bool disabled )
```

Установить отключенный статус этого элемента

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_set_disabled(ele := input_ele; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:504](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L504) · [html_select_element.h:52](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L52)


<a id="method-capi_9459654aa2d4df38"></a>
## `dom_html_select_element_set_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | object элемента |
| `len` | `uint32_t` | Новый Лен |

```c
dom_exception dom_html_select_element_set_length ( dom_html_select_element * ele , uint32_t len )
```

Установите количество опций в этом элементе выбора

**Результат:** DOM_NOT_SUPPORTED_ERR.

todo: как быть с установкой длины object дочерних опций?

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_set_length(ele := input_ele; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:440](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L440) · [html_select_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L37)


<a id="method-capi_aca48347373e92de"></a>
## `dom_html_select_element_set_multiple`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | object элемента |
| `multiple` | `bool` | Статус |

```c
dom_exception dom_html_select_element_set_multiple ( dom_html_select_element * ele , bool multiple )
```

Установите, может ли этот элемент быть выбран несколько раз.

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_set_multiple(ele := input_ele; multiple := input_multiple)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:532](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L532) · [html_select_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L57)


<a id="method-capi_013cd27fd0d87091"></a>
## `dom_html_select_element_set_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | Элемент выбора |
| `name` | `dom_string *` | Новое имя |

```c
dom_exception dom_html_select_element_set_name ( dom_html_select_element * ele , dom_string * name )
```

Установите свойство имени

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_set_name(ele := input_ele; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:562](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L562) · [html_select_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L62)


<a id="method-capi_687b7f7b915f167a"></a>
## `dom_html_select_element_set_selected_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | object элемента |
| `index` | `int32_t` | Новый index |

```c
dom_exception dom_html_select_element_set_selected_index ( dom_html_select_element * ele , int32_t index )
```

Установить порядковый index выбранной опции

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_set_selected_index(ele := input_ele; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:257](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L257) · [html_select_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L27)


<a id="method-capi_3d4d14ddae1d214d"></a>
## `dom_html_select_element_set_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | Элемент выбора |
| `size` | `int32_t` | Новый размер |

```c
dom_exception dom_html_select_element_set_size ( dom_html_select_element * ele , int32_t size )
```

Установите свойство размера

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_set_size(ele := input_ele; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:593](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L593) · [html_select_element.h:67](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L67)


<a id="method-capi_50893561f482bab5"></a>
## `dom_html_select_element_set_tab_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | Элемент выбора |
| `tab_index` | `int32_t` | index новой вкладки |

```c
dom_exception dom_html_select_element_set_tab_index ( dom_html_select_element * ele , int32_t tab_index )
```

Установите свойство tabindex

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_set_tab_index(ele := input_ele; tab_index := input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:621](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L621) · [html_select_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L72)


<a id="method-capi_63bb3f731f5c16d9"></a>
## `dom_html_select_element_set_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_select_element *` | Элемент выбора |
| `value` | `dom_string *` | Новое значение |

```c
dom_exception dom_html_select_element_set_value ( dom_html_select_element * ele , dom_string * value )
```

Установите значение этого элемента управления формой

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_select_element_set_value(ele := input_ele; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:356](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L356) · [html_select_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L32)


<a id="method-capi_a953227ae1c3ade5"></a>
## `dom_html_style_element_get_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_style_element *` | object dom_html_style_element |
| `disabled` | `bool *` | Возвращенный статус |

```c
dom_exception dom_html_style_element_get_disabled ( dom_html_style_element * ele , bool * disabled )
```

Получить инвалидное имущество

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_style_element_get_disabled(ele := input_ele; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_style_element.c:186](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_style_element.c#L186) · [html_style_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L17)


<a id="method-capi_ee8e0c707531e0a7"></a>
## `dom_html_style_element_get_media`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_style_element *` | Параметр исходного C-объявления. |
| `media` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_style_element_get_media ( dom_html_style_element * ele , dom_string * * media )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_style_element_get_media(ele := input_ele; media := input_media)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_style_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6dbfc8a4ece276c1"></a>
## `dom_html_style_element_get_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_style_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_style_element_get_type ( dom_html_style_element * ele , dom_string * * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_style_element_get_type(ele := input_ele; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_style_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a126254fad832068"></a>
## `dom_html_style_element_set_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_style_element *` | object dom_html_style_element |
| `disabled` | `bool` | Статус |

```c
dom_exception dom_html_style_element_set_disabled ( dom_html_style_element * ele , bool disabled )
```

Установить отключенное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_style_element_set_disabled(ele := input_ele; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_style_element.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_style_element.c#L200) · [html_style_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L20)


<a id="method-capi_83a5eb617cd907ac"></a>
## `dom_html_style_element_set_media`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_style_element *` | Параметр исходного C-объявления. |
| `media` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_style_element_set_media ( dom_html_style_element * ele , dom_string * media )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_style_element_set_media(ele := input_ele; media := input_media)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_style_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89ed5f2db4086f3c"></a>
## `dom_html_style_element_set_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_style_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_style_element_set_type ( dom_html_style_element * ele , dom_string * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_style_element_set_type(ele := input_ele; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_style_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_92c26a22fb15da4d"></a>
## `dom_html_table_caption_element_get_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_caption_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_caption_element_get_align ( dom_html_table_caption_element * element , dom_string * * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_caption_element_get_align(element := input_element; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecaption_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecaption_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_37ceaa49e088f954"></a>
## `dom_html_table_caption_element_set_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_caption_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_caption_element_set_align ( dom_html_table_caption_element * element , dom_string * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_caption_element_set_align(element := input_element; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecaption_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecaption_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7d350bfe7d4102a"></a>
## `dom_html_table_cell_element_get_abbr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `abbr` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_get_abbr ( dom_html_table_cell_element * table_cell , dom_string * * abbr )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_abbr(table_cell := input_table_cell; abbr := input_abbr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4cdfb9873347d45"></a>
## `dom_html_table_cell_element_get_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_get_align ( dom_html_table_cell_element * table_cell , dom_string * * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_align(table_cell := input_table_cell; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bfe2b16d7c54f89e"></a>
## `dom_html_table_cell_element_get_axis`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `axis` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_get_axis ( dom_html_table_cell_element * table_cell , dom_string * * axis )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_axis(table_cell := input_table_cell; axis := input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_17590f593e60a8ce"></a>
## `dom_html_table_cell_element_get_bg_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `bg_color` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_get_bg_color ( dom_html_table_cell_element * table_cell , dom_string * * bg_color )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_bg_color(table_cell := input_table_cell; bg_color := input_bg_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_36bb363bc8925b74"></a>
## `dom_html_table_cell_element_get_cell_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | object dom_html_table_cell_element |
| `cell_index` | `dom_long *` | Статус |

```c
dom_exception dom_html_table_cell_element_get_cell_index ( dom_html_table_cell_element * table_cell , dom_long * cell_index )
```

Получите свойство cell_index.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_cell_index(table_cell := input_table_cell; cell_index := input_cell_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L200) · [html_tablecell_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L20)


<a id="method-capi_7f868f00aa2d40fb"></a>
## `dom_html_table_cell_element_get_ch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `ch` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_get_ch ( dom_html_table_cell_element * table_cell , dom_string * * ch )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_ch(table_cell := input_table_cell; ch := input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bfce7067d6a52461"></a>
## `dom_html_table_cell_element_get_ch_off`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `ch_off` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_get_ch_off ( dom_html_table_cell_element * table_cell , dom_string * * ch_off )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_ch_off(table_cell := input_table_cell; ch_off := input_ch_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_123dd34c02f75b50"></a>
## `dom_html_table_cell_element_get_col_span`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | object dom_html_table_cell_element |
| `col_span` | `dom_ulong *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_get_col_span ( dom_html_table_cell_element * table_cell , dom_ulong * col_span )
```

Получите свойство col_span.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_col_span(table_cell := input_table_cell; col_span := input_col_span)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.c:259](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L259) · [html_tablecell_element.h:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L89)


<a id="method-capi_cde79d56d0761f98"></a>
## `dom_html_table_cell_element_get_headers`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `headers` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_get_headers ( dom_html_table_cell_element * table_cell , dom_string * * headers )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_headers(table_cell := input_table_cell; headers := input_headers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_54a6e7774694bb5b"></a>
## `dom_html_table_cell_element_get_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `height` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_get_height ( dom_html_table_cell_element * table_cell , dom_string * * height )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_height(table_cell := input_table_cell; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8f0d2eda9a8362ba"></a>
## `dom_html_table_cell_element_get_no_wrap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_table_cell_element *` | object dom_html_table_cell_element |
| `no_wrap` | `bool *` | Статус |

```c
dom_exception dom_html_table_cell_element_get_no_wrap ( dom_html_table_cell_element * ele , bool * no_wrap )
```

Получите свойство no_wrap.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_no_wrap(ele := input_ele; no_wrap := input_no_wrap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.c:315](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L315) · [html_tablecell_element.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L101)


<a id="method-capi_2b2ddcda1f3bd3ea"></a>
## `dom_html_table_cell_element_get_row_span`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | object dom_html_table_cell_element |
| `row_span` | `dom_ulong *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_get_row_span ( dom_html_table_cell_element * table_cell , dom_ulong * row_span )
```

Получите свойство row_span.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_row_span(table_cell := input_table_cell; row_span := input_row_span)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.c:287](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L287) · [html_tablecell_element.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L95)


<a id="method-capi_81c0fa5bb5b7616e"></a>
## `dom_html_table_cell_element_get_scope`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `scope` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_get_scope ( dom_html_table_cell_element * table_cell , dom_string * * scope )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_scope(table_cell := input_table_cell; scope := input_scope)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_951da6b1e9efd2ef"></a>
## `dom_html_table_cell_element_get_v_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `v_align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_get_v_align ( dom_html_table_cell_element * table_cell , dom_string * * v_align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_v_align(table_cell := input_table_cell; v_align := input_v_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:77](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_86a09224c66186af"></a>
## `dom_html_table_cell_element_get_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `width` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_get_width ( dom_html_table_cell_element * table_cell , dom_string * * width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_width(table_cell := input_table_cell; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_16251a62351470e8"></a>
## `dom_html_table_cell_element_set_abbr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `abbr` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_set_abbr ( dom_html_table_cell_element * table_cell , dom_string * abbr )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_abbr(table_cell := input_table_cell; abbr := input_abbr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_761932a50f00ae73"></a>
## `dom_html_table_cell_element_set_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_set_align ( dom_html_table_cell_element * table_cell , dom_string * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_align(table_cell := input_table_cell; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b363352cd55f243"></a>
## `dom_html_table_cell_element_set_axis`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `axis` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_set_axis ( dom_html_table_cell_element * table_cell , dom_string * axis )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_axis(table_cell := input_table_cell; axis := input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd55cbd896cf7ec8"></a>
## `dom_html_table_cell_element_set_bg_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `bg_color` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_set_bg_color ( dom_html_table_cell_element * table_cell , dom_string * bg_color )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_bg_color(table_cell := input_table_cell; bg_color := input_bg_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c10295c2f1675b29"></a>
## `dom_html_table_cell_element_set_ch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `ch` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_set_ch ( dom_html_table_cell_element * table_cell , dom_string * ch )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_ch(table_cell := input_table_cell; ch := input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13906546941367b8"></a>
## `dom_html_table_cell_element_set_ch_off`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `ch_off` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_set_ch_off ( dom_html_table_cell_element * table_cell , dom_string * ch_off )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_ch_off(table_cell := input_table_cell; ch_off := input_ch_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_159b4f81ac0ba10a"></a>
## `dom_html_table_cell_element_set_col_span`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | object dom_html_table_cell_element |
| `col_span` | `dom_ulong` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_set_col_span ( dom_html_table_cell_element * table_cell , dom_ulong col_span )
```

Установите свойство col_span.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_col_span(table_cell := input_table_cell; col_span := input_col_span)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.c:273](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L273) · [html_tablecell_element.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L92)


<a id="method-capi_370080f7cec285e7"></a>
## `dom_html_table_cell_element_set_headers`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `headers` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_set_headers ( dom_html_table_cell_element * table_cell , dom_string * headers )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_headers(table_cell := input_table_cell; headers := input_headers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e85be3f2f20ce6e9"></a>
## `dom_html_table_cell_element_set_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `height` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_set_height ( dom_html_table_cell_element * table_cell , dom_string * height )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_height(table_cell := input_table_cell; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf6e827514eb137c"></a>
## `dom_html_table_cell_element_set_no_wrap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_table_cell_element *` | object dom_html_table_cell_element |
| `no_wrap` | `bool` | Статус |

```c
dom_exception dom_html_table_cell_element_set_no_wrap ( dom_html_table_cell_element * ele , bool no_wrap )
```

Установите свойство no_wrap.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_no_wrap(ele := input_ele; no_wrap := input_no_wrap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.c:329](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L329) · [html_tablecell_element.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L104)


<a id="method-capi_be8b498e7419e589"></a>
## `dom_html_table_cell_element_set_row_span`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | object dom_html_table_cell_element |
| `row_span` | `dom_ulong` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_set_row_span ( dom_html_table_cell_element * table_cell , dom_ulong row_span )
```

Установите свойство row_span.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_row_span(table_cell := input_table_cell; row_span := input_row_span)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.c:301](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L301) · [html_tablecell_element.h:98](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L98)


<a id="method-capi_df498e9ac430510c"></a>
## `dom_html_table_cell_element_set_scope`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `scope` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_set_scope ( dom_html_table_cell_element * table_cell , dom_string * scope )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_scope(table_cell := input_table_cell; scope := input_scope)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8297dd3719a733f4"></a>
## `dom_html_table_cell_element_set_v_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `v_align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_set_v_align ( dom_html_table_cell_element * table_cell , dom_string * v_align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_v_align(table_cell := input_table_cell; v_align := input_v_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c29e0f4cf591fcf"></a>
## `dom_html_table_cell_element_set_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Параметр исходного C-объявления. |
| `width` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_cell_element_set_width ( dom_html_table_cell_element * table_cell , dom_string * width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_width(table_cell := input_table_cell; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf086ae0d6395a37"></a>
## `dom_html_table_col_element_get_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_col_element_get_align ( dom_html_table_col_element * table_col , dom_string * * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_col_element_get_align(table_col := input_table_col; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c188e2f953473ffa"></a>
## `dom_html_table_col_element_get_ch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Параметр исходного C-объявления. |
| `ch` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_col_element_get_ch ( dom_html_table_col_element * table_col , dom_string * * ch )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_col_element_get_ch(table_col := input_table_col; ch := input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d1a97c9144dca986"></a>
## `dom_html_table_col_element_get_ch_off`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Параметр исходного C-объявления. |
| `ch_off` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_col_element_get_ch_off ( dom_html_table_col_element * table_col , dom_string * * ch_off )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_col_element_get_ch_off(table_col := input_table_col; ch_off := input_ch_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4be38122f1e9ea17"></a>
## `dom_html_table_col_element_get_span`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | object dom_html_table_col_element |
| `span` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_col_element_get_span ( dom_html_table_col_element * table_col , int32_t * span )
```

Получить свойство ширины

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_col_element_get_span(table_col := input_table_col; span := input_span)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecol_element.c#L87) · [html_tablecol_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L48)


<a id="method-capi_34a9e439966816da"></a>
## `dom_html_table_col_element_get_v_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Параметр исходного C-объявления. |
| `v_align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_col_element_get_v_align ( dom_html_table_col_element * table_col , dom_string * * v_align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_col_element_get_v_align(table_col := input_table_col; v_align := input_v_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08845ddee151fd97"></a>
## `dom_html_table_col_element_get_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Параметр исходного C-объявления. |
| `width` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_col_element_get_width ( dom_html_table_col_element * table_col , dom_string * * width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_col_element_get_width(table_col := input_table_col; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24f7aa8afa3d9984"></a>
## `dom_html_table_col_element_set_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_col_element_set_align ( dom_html_table_col_element * table_col , dom_string * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_col_element_set_align(table_col := input_table_col; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7138dffad50a6383"></a>
## `dom_html_table_col_element_set_ch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Параметр исходного C-объявления. |
| `ch` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_col_element_set_ch ( dom_html_table_col_element * table_col , dom_string * ch )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_col_element_set_ch(table_col := input_table_col; ch := input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b1e2d6f4ee2d606"></a>
## `dom_html_table_col_element_set_ch_off`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Параметр исходного C-объявления. |
| `ch_off` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_col_element_set_ch_off ( dom_html_table_col_element * table_col , dom_string * ch_off )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_col_element_set_ch_off(table_col := input_table_col; ch_off := input_ch_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35be6466d55cf723"></a>
## `dom_html_table_col_element_set_span`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | object dom_html_table_col_element |
| `span` | `uint32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_col_element_set_span ( dom_html_table_col_element * table_col , uint32_t span )
```

Установите свойство ширины

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_col_element_set_span(table_col := input_table_col; span := input_span)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecol_element.c#L99) · [html_tablecol_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L51)


<a id="method-capi_7ae555027d82ab74"></a>
## `dom_html_table_col_element_set_v_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Параметр исходного C-объявления. |
| `v_align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_col_element_set_v_align ( dom_html_table_col_element * table_col , dom_string * v_align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_col_element_set_v_align(table_col := input_table_col; v_align := input_v_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ee5c98835baa2ed1"></a>
## `dom_html_table_col_element_set_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Параметр исходного C-объявления. |
| `width` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_col_element_set_width ( dom_html_table_col_element * table_col , dom_string * width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_col_element_set_width(table_col := input_table_col; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_187f090cba1fc744"></a>
## `dom_html_table_element_create_caption`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_element *` | object dom_html_table_element |
| `caption` | `dom_html_element * *` | Статус |

```c
dom_exception dom_html_table_element_create_caption ( dom_html_table_element * element , dom_html_element * * caption )
```

Получить или создать заголовок таблицы

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_create_caption(element := input_element; caption := input_caption)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:445](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L445) · [html_table_element.h:100](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L100)


<a id="method-capi_cb193551fd4a003f"></a>
## `dom_html_table_element_create_t_foot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_element *` | object dom_html_table_element |
| `t_foot` | `dom_html_element * *` | Статус |

```c
dom_exception dom_html_table_element_create_t_foot ( dom_html_table_element * element , dom_html_element * * t_foot )
```

Получите или создайте ножку стола

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_create_t_foot(element := input_element; t_foot := input_t_foot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:518](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L518) · [html_table_element.h:114](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L114)


<a id="method-capi_0f8b6e8b5e9792ac"></a>
## `dom_html_table_element_create_t_head`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_element *` | object dom_html_table_element |
| `t_head` | `dom_html_element * *` | Статус |

```c
dom_exception dom_html_table_element_create_t_head ( dom_html_table_element * element , dom_html_element * * t_head )
```

Получить или создать заголовок таблицы

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_create_t_head(element := input_element; t_head := input_t_head)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:594](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L594) · [html_table_element.h:107](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L107)


<a id="method-capi_bc91010144783839"></a>
## `dom_html_table_element_delete_caption`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_element *` | object dom_html_table_element |

```c
dom_exception dom_html_table_element_delete_caption ( dom_html_table_element * element )
```

Удалить заголовок таблицы, если он существует.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_delete_caption(element := input_element)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:491](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L491) · [html_table_element.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L104)


<a id="method-capi_087ff465031dc21e"></a>
## `dom_html_table_element_delete_row`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_element *` | object dom_html_table_element |
| `index` | `int32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_delete_row ( dom_html_table_element * element , int32_t index )
```

Удалить заголовок таблицы, если он существует.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_delete_row(element := input_element; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:903](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L903) · [html_table_element.h:125](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L125)


<a id="method-capi_980c7403605c795e"></a>
## `dom_html_table_element_delete_t_foot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_element *` | object dom_html_table_element |

```c
dom_exception dom_html_table_element_delete_t_foot ( dom_html_table_element * element )
```

Удалить таблицу Foot, если она существует.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_delete_t_foot(element := input_element)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:567](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L567) · [html_table_element.h:118](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L118)


<a id="method-capi_4e0dc51d82d56e0c"></a>
## `dom_html_table_element_delete_t_head`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_element *` | object dom_html_table_element |

```c
dom_exception dom_html_table_element_delete_t_head ( dom_html_table_element * element )
```

Удалить заголовок таблицы, если он существует.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_delete_t_head(element := input_element)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:644](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L644) · [html_table_element.h:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L111)


<a id="method-capi_b473a89a2c0656dc"></a>
## `dom_html_table_element_get_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_get_align ( dom_html_table_element * table , dom_string * * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_get_align(table := input_table; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa1a17cafd19030d"></a>
## `dom_html_table_element_get_bg_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `bg_color` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_get_bg_color ( dom_html_table_element * table , dom_string * * bg_color )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_get_bg_color(table := input_table; bg_color := input_bg_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:52](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_90388615679fec09"></a>
## `dom_html_table_element_get_border`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `border` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_get_border ( dom_html_table_element * table , dom_string * * border )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_get_border(table := input_table; border := input_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:58](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d1da6617797d345"></a>
## `dom_html_table_element_get_caption`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_element *` | object dom_html_table_element |
| `caption` | `dom_html_table_caption_element * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_get_caption ( dom_html_table_element * element , dom_html_table_caption_element * * caption )
```

Получить заголовок Атрибут

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_get_caption(element := input_element; caption := input_caption)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L200) · [html_table_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L22)


<a id="method-capi_9fd8d3487d0075ad"></a>
## `dom_html_table_element_get_cell_padding`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `cell_padding` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_get_cell_padding ( dom_html_table_element * table , dom_string * * cell_padding )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_get_cell_padding(table := input_table; cell_padding := input_cell_padding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e271bbf4f3079bac"></a>
## `dom_html_table_element_get_cell_spacing`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `cell_spacing` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_get_cell_spacing ( dom_html_table_element * table , dom_string * * cell_spacing )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_get_cell_spacing(table := input_table; cell_spacing := input_cell_spacing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0bd4003bc448b5b9"></a>
## `dom_html_table_element_get_frame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `frame` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_get_frame ( dom_html_table_element * table , dom_string * * frame )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_get_frame(table := input_table; frame := input_frame)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35a323ac58e0482d"></a>
## `dom_html_table_element_get_rows`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_element *` | object dom_html_table_element |
| `rows` | `dom_html_collection * *` | Статус |

```c
dom_exception dom_html_table_element_get_rows ( dom_html_table_element * element , dom_html_collection * * rows )
```

Получить коллекцию строк

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_get_rows(element := input_element; rows := input_rows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:394](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L394) · [html_table_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L40)


<a id="method-capi_db010afe0722d046"></a>
## `dom_html_table_element_get_rules`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `rules` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_get_rules ( dom_html_table_element * table , dom_string * * rules )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_get_rules(table := input_table; rules := input_rules)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a2c8a5712c40c54"></a>
## `dom_html_table_element_get_summary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `summary` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_get_summary ( dom_html_table_element * table , dom_string * * summary )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_get_summary(table := input_table; summary := input_summary)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a372078298c5183"></a>
## `dom_html_table_element_get_t_bodies`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_element *` | object dom_html_table_element |
| `t_bodies` | `dom_html_collection * *` | Статус |

```c
dom_exception dom_html_table_element_get_t_bodies ( dom_html_table_element * element , dom_html_collection * * t_bodies )
```

Получите коллекцию tBodies.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_get_t_bodies(element := input_element; t_bodies := input_t_bodies)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:428](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L428) · [html_table_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L43)


<a id="method-capi_3c9bc747b814e911"></a>
## `dom_html_table_element_get_t_foot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_element *` | object dom_html_table_element |
| `t_foot` | `dom_html_table_section_element * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_get_t_foot ( dom_html_table_element * element , dom_html_table_section_element * * t_foot )
```

Получите атрибут t_foot.

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_get_t_foot(element := input_element; t_foot := input_t_foot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:317](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L317) · [html_table_element.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L34)


<a id="method-capi_ffcb674566d17226"></a>
## `dom_html_table_element_get_t_head`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_element *` | object dom_html_table_element |
| `t_head` | `dom_html_table_section_element * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_get_t_head ( dom_html_table_element * element , dom_html_table_section_element * * t_head )
```

Получите атрибут t_head.

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_get_t_head(element := input_element; t_head := input_t_head)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:259](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L259) · [html_table_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L28)


<a id="method-capi_1f627f46348f578d"></a>
## `dom_html_table_element_get_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `width` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_get_width ( dom_html_table_element * table , dom_string * * width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_get_width(table := input_table; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:94](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff26a79e893e6a8b"></a>
## `dom_html_table_element_insert_row`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_element *` | object dom_html_table_element |
| `index` | `int32_t` | index для вставки строки |
| `row_out` | `dom_html_element * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_insert_row ( dom_html_table_element * element , int32_t index , dom_html_element * * row_out )
```

Вставьте новую строку в таблицу

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_insert_row(element := input_element; index := input_index; row_out := input_row_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:730](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L730) · [html_table_element.h:121](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L121)


<a id="method-capi_9a401d3645173c02"></a>
## `dom_html_table_element_set_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_set_align ( dom_html_table_element * table , dom_string * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_set_align(table := input_table; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f174fe0a00aa70e8"></a>
## `dom_html_table_element_set_bg_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `bg_color` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_set_bg_color ( dom_html_table_element * table , dom_string * bg_color )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_set_bg_color(table := input_table; bg_color := input_bg_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aa170241b3748787"></a>
## `dom_html_table_element_set_border`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `border` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_set_border ( dom_html_table_element * table , dom_string * border )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_set_border(table := input_table; border := input_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e7f265a2a9f1dc4"></a>
## `dom_html_table_element_set_caption`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_element *` | object dom_html_table_element object dom_html_table_element |
| `caption` | `dom_html_table_caption_element *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_set_caption ( dom_html_table_element * element , dom_html_table_caption_element * caption )
```

Установите атрибут заголовка

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_set_caption(element := input_element; caption := input_caption)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:227](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L227) · [html_table_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L25)


<a id="method-capi_e081becaa0e2ce3b"></a>
## `dom_html_table_element_set_cell_padding`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `cell_padding` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_set_cell_padding ( dom_html_table_element * table , dom_string * cell_padding )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_set_cell_padding(table := input_table; cell_padding := input_cell_padding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:67](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e7c9642e4723831b"></a>
## `dom_html_table_element_set_cell_spacing`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `cell_spacing` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_set_cell_spacing ( dom_html_table_element * table , dom_string * cell_spacing )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_set_cell_spacing(table := input_table; cell_spacing := input_cell_spacing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34592fcfe5e17ddf"></a>
## `dom_html_table_element_set_frame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `frame` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_set_frame ( dom_html_table_element * table , dom_string * frame )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_set_frame(table := input_table; frame := input_frame)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cb8e3b130c8d8b36"></a>
## `dom_html_table_element_set_rules`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `rules` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_set_rules ( dom_html_table_element * table , dom_string * rules )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_set_rules(table := input_table; rules := input_rules)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:85](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8eda634145b9bc91"></a>
## `dom_html_table_element_set_summary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `summary` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_set_summary ( dom_html_table_element * table , dom_string * summary )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_set_summary(table := input_table; summary := input_summary)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d850e5c0c7eb62e"></a>
## `dom_html_table_element_set_t_foot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_element *` | object dom_html_table_element |
| `t_foot` | `dom_html_table_section_element *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_set_t_foot ( dom_html_table_element * element , dom_html_table_section_element * t_foot )
```

Установите атрибут t_foot.

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_set_t_foot(element := input_element; t_foot := input_t_foot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:344](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L344) · [html_table_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L37)


<a id="method-capi_0e37df86724cf993"></a>
## `dom_html_table_element_set_t_head`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_element *` | object dom_html_table_element object dom_html_table_element |
| `t_head` | `dom_html_table_section_element *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_set_t_head ( dom_html_table_element * element , dom_html_table_section_element * t_head )
```

Установите атрибут t_head.

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_set_t_head(element := input_element; t_head := input_t_head)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:285](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L285) · [html_table_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L31)


<a id="method-capi_b730a65f92bf55cb"></a>
## `dom_html_table_element_set_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_element *` | Параметр исходного C-объявления. |
| `width` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_element_set_width ( dom_html_table_element * table , dom_string * width )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_element_set_width(table := input_table; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:97](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efa90f303973d442"></a>
## `dom_html_table_row_element_delete_cell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_row_element *` | object dom_html_table_row_element |
| `index` | `int32_t` | index узла ячейки, который необходимо удалить. |

```c
dom_exception dom_html_table_row_element_delete_cell ( dom_html_table_row_element * element , int32_t index )
```

Удалить ячейку по заданному index

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_row_element_delete_cell(element := input_element; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.c:426](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L426) · [html_tablerow_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L60)


<a id="method-capi_2703fab552c3eea1"></a>
## `dom_html_table_row_element_get_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_row_element_get_align ( dom_html_table_row_element * table , dom_string * * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_row_element_get_align(table := input_table; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c424fe25c67c51b"></a>
## `dom_html_table_row_element_get_bg_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Параметр исходного C-объявления. |
| `bg_color` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_row_element_get_bg_color ( dom_html_table_row_element * table , dom_string * * bg_color )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_row_element_get_bg_color(table := input_table; bg_color := input_bg_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_163e0611e5cfed46"></a>
## `dom_html_table_row_element_get_cells`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_row_element *` | object dom_html_table_element |
| `cells` | `dom_html_collection * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_row_element_get_cells ( dom_html_table_row_element * element , dom_html_collection * * cells )
```

Получить коллекцию Cells

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_row_element_get_cells(element := input_element; cells := input_cells)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.c:343](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L343) · [html_tablerow_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L56)


<a id="method-capi_973a6ba63d42786e"></a>
## `dom_html_table_row_element_get_ch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Параметр исходного C-объявления. |
| `ch` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_row_element_get_ch ( dom_html_table_row_element * table , dom_string * * ch )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_row_element_get_ch(table := input_table; ch := input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d69ec8086a80cf5"></a>
## `dom_html_table_row_element_get_ch_off`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Параметр исходного C-объявления. |
| `ch_off` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_row_element_get_ch_off ( dom_html_table_row_element * table , dom_string * * ch_off )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_row_element_get_ch_off(table := input_table; ch_off := input_ch_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50a83641e22ef8f6"></a>
## `dom_html_table_row_element_get_row_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Параметр исходного C-объявления. |
| `index` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_row_element_get_row_index ( dom_html_table_row_element * table , int32_t * index )
```

Получить index строки в логическом порядке

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_row_element_get_row_index(table := input_table; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.c:196](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L196) · [html_tablerow_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L50)


<a id="method-capi_30c67cd5cb2e7ed8"></a>
## `dom_html_table_row_element_get_section_row_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_row` | `dom_html_table_row_element *` | Параметр исходного C-объявления. |
| `section_row_index` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_row_element_get_section_row_index ( dom_html_table_row_element * table_row , int32_t * section_row_index )
```

Получить index строки в ее разделе

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_row_element_get_section_row_index(table_row := input_table_row; section_row_index := input_section_row_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.c:293](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L293) · [html_tablerow_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L53)


<a id="method-capi_5c15b3d51787e78c"></a>
## `dom_html_table_row_element_get_v_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Параметр исходного C-объявления. |
| `v_align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_row_element_get_v_align ( dom_html_table_row_element * table , dom_string * * v_align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_row_element_get_v_align(table := input_table; v_align := input_v_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cddb5d3527342110"></a>
## `dom_html_table_row_element_insert_cell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_row_element *` | object dom_html_table_row_element |
| `index` | `int32_t` | index узла ячейки, который необходимо вставить. |
| `cell` | `dom_html_element * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_row_element_insert_cell ( dom_html_table_row_element * element , int32_t index , dom_html_element * * cell )
```

Вставить ячейку перед данным index

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_row_element_insert_cell(element := input_element; index := input_index; cell := input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.c:359](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L359) · [html_tablerow_element.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L64)


<a id="method-capi_39e3b69f1ab564c9"></a>
## `dom_html_table_row_element_set_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_row_element_set_align ( dom_html_table_row_element * table , dom_string * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_row_element_set_align(table := input_table; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23a87d7bcefc3f20"></a>
## `dom_html_table_row_element_set_bg_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Параметр исходного C-объявления. |
| `bg_color` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_row_element_set_bg_color ( dom_html_table_row_element * table , dom_string * bg_color )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_row_element_set_bg_color(table := input_table; bg_color := input_bg_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6089a2411282165e"></a>
## `dom_html_table_row_element_set_ch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Параметр исходного C-объявления. |
| `ch` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_row_element_set_ch ( dom_html_table_row_element * table , dom_string * ch )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_row_element_set_ch(table := input_table; ch := input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cde6fcf4f5237469"></a>
## `dom_html_table_row_element_set_ch_off`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Параметр исходного C-объявления. |
| `ch_off` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_row_element_set_ch_off ( dom_html_table_row_element * table , dom_string * ch_off )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_row_element_set_ch_off(table := input_table; ch_off := input_ch_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3a978eaa11178fc"></a>
## `dom_html_table_row_element_set_v_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Параметр исходного C-объявления. |
| `v_align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_row_element_set_v_align ( dom_html_table_row_element * table , dom_string * v_align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_row_element_set_v_align(table := input_table; v_align := input_v_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e3d4fee4b93ab51"></a>
## `dom_html_table_section_element_delete_row`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_section_element *` | object dom_html_table_section_element |
| `index` | `int32_t` | index узла строки, который необходимо удалить. |

```c
dom_exception dom_html_table_section_element_delete_row ( dom_html_table_section_element * element , int32_t index )
```

Удалить строку по заданному index

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_section_element_delete_row(element := input_element; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.c:290](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablesection_element.c#L290) · [html_tablesection_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L54)


<a id="method-capi_20d7c17124f43f22"></a>
## `dom_html_table_section_element_get_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_section_element_get_align ( dom_html_table_section_element * table_section , dom_string * * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_section_element_get_align(table_section := input_table_section; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_986b151785d76786"></a>
## `dom_html_table_section_element_get_ch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | Параметр исходного C-объявления. |
| `ch` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_section_element_get_ch ( dom_html_table_section_element * table_section , dom_string * * ch )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_section_element_get_ch(table_section := input_table_section; ch := input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_43d5d72ddba8fd81"></a>
## `dom_html_table_section_element_get_ch_off`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | Параметр исходного C-объявления. |
| `ch_off` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_section_element_get_ch_off ( dom_html_table_section_element * table_section , dom_string * * ch_off )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_section_element_get_ch_off(table_section := input_table_section; ch_off := input_ch_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93dd0a21d9ba0bc3"></a>
## `dom_html_table_section_element_get_rows`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | object dom_html_table_section_element |
| `rows` | `dom_html_collection * *` | Статус |

```c
dom_exception dom_html_table_section_element_get_rows ( dom_html_table_section_element * table_section , dom_html_collection * * rows )
```

Получить коллекцию строк

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_section_element_get_rows(table_section := input_table_section; rows := input_rows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.c:207](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablesection_element.c#L207) · [html_tablesection_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L47)


<a id="method-capi_8062387995cf464d"></a>
## `dom_html_table_section_element_get_v_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | Параметр исходного C-объявления. |
| `v_align` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_section_element_get_v_align ( dom_html_table_section_element * table_section , dom_string * * v_align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_section_element_get_v_align(table_section := input_table_section; v_align := input_v_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e43615b82e8308ca"></a>
## `dom_html_table_section_element_insert_row`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `element` | `dom_html_table_section_element *` | object dom_html_table_section_element |
| `index` | `int32_t` | index узла строки, который необходимо вставить. |
| `new_row` | `dom_html_element * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_section_element_insert_row ( dom_html_table_section_element * element , int32_t index , dom_html_element * * new_row )
```

Вставить строку перед данным index

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_section_element_insert_row(element := input_element; index := input_index; new_row := input_new_row)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.c:223](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablesection_element.c#L223) · [html_tablesection_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L50)


<a id="method-capi_bfed6a2cdfc1bd76"></a>
## `dom_html_table_section_element_set_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | Параметр исходного C-объявления. |
| `align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_section_element_set_align ( dom_html_table_section_element * table_section , dom_string * align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_section_element_set_align(table_section := input_table_section; align := input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73da1feecc841468"></a>
## `dom_html_table_section_element_set_ch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | Параметр исходного C-объявления. |
| `ch` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_section_element_set_ch ( dom_html_table_section_element * table_section , dom_string * ch )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_section_element_set_ch(table_section := input_table_section; ch := input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_97d0256dbb2d8e24"></a>
## `dom_html_table_section_element_set_ch_off`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | Параметр исходного C-объявления. |
| `ch_off` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_section_element_set_ch_off ( dom_html_table_section_element * table_section , dom_string * ch_off )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_section_element_set_ch_off(table_section := input_table_section; ch_off := input_ch_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8f6ec26b6fe286b"></a>
## `dom_html_table_section_element_set_v_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | Параметр исходного C-объявления. |
| `v_align` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_table_section_element_set_v_align ( dom_html_table_section_element * table_section , dom_string * v_align )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_table_section_element_set_v_align(table_section := input_table_section; v_align := input_v_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5834803e39f58b3d"></a>
## `dom_html_text_area_element_blur`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_text_area_element *` | object формы |

```c
dom_exception dom_html_text_area_element_blur ( dom_html_text_area_element * ele )
```

Размытие этого элемента управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_blur(ele := input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:464](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L464) · [html_text_area_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L78)


<a id="method-capi_58fa931c5f79750b"></a>
## `dom_html_text_area_element_focus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_text_area_element *` | object формы |

```c
dom_exception dom_html_text_area_element_focus ( dom_html_text_area_element * ele )
```

Сосредоточьте этот элемент управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_focus(ele := input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:484](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L484) · [html_text_area_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L79)


<a id="method-capi_3a4c98494b4f54d1"></a>
## `dom_html_text_area_element_get_access_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Параметр исходного C-объявления. |
| `access_key` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_get_access_key ( dom_html_text_area_element * text_area , dom_string * * access_key )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_access_key(text_area := input_text_area; access_key := input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5b12ee2bdf69728"></a>
## `dom_html_text_area_element_get_cols`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Параметр исходного C-объявления. |
| `cols` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_get_cols ( dom_html_text_area_element * text_area , int32_t * cols )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_cols(text_area := input_text_area; cols := input_cols)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e6ccc14cba74d18b"></a>
## `dom_html_text_area_element_get_default_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | object dom_html_text_area_element |
| `default_value` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_get_default_value ( dom_html_text_area_element * text_area , dom_string * * default_value )
```

Получите свойство defaultValue.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_default_value(text_area := input_text_area; default_value := input_default_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:164](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L164) · [html_text_area_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L18)


<a id="method-capi_849548b24122d699"></a>
## `dom_html_text_area_element_get_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | object dom_html_text_area_element |
| `disabled` | `bool *` | Возвращенный статус |

```c
dom_exception dom_html_text_area_element_get_disabled ( dom_html_text_area_element * text_area , bool * disabled )
```

Получить инвалидное имущество

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_disabled(text_area := input_text_area; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:108](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L108) · [html_text_area_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L33)


<a id="method-capi_e0f4f75a52870ea2"></a>
## `dom_html_text_area_element_get_form`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Параметр исходного C-объявления. |
| `form` | `dom_html_form_element * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_get_form ( dom_html_text_area_element * text_area , dom_html_form_element * * form )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_form(text_area := input_text_area; form := input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2aadcf3288c98bc1"></a>
## `dom_html_text_area_element_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_get_name ( dom_html_text_area_element * text_area , dom_string * * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_name(text_area := input_text_area; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1dffd820ec8353b1"></a>
## `dom_html_text_area_element_get_read_only`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | object dom_html_text_area_element |
| `read_only` | `bool *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_get_read_only ( dom_html_text_area_element * text_area , bool * read_only )
```

Получите свойство readOnly.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_read_only(text_area := input_text_area; read_only := input_read_only)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:136](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L136) · [html_text_area_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L57)


<a id="method-capi_f87ca8e1ec325103"></a>
## `dom_html_text_area_element_get_rows`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Параметр исходного C-объявления. |
| `rows` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_get_rows ( dom_html_text_area_element * text_area , int32_t * rows )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_rows(text_area := input_text_area; rows := input_rows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a15595e2059bbaa"></a>
## `dom_html_text_area_element_get_tab_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Параметр исходного C-объявления. |
| `tab_index` | `int32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_get_tab_index ( dom_html_text_area_element * text_area , int32_t * tab_index )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_tab_index(text_area := input_text_area; tab_index := input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff68915e4fa87800"></a>
## `dom_html_text_area_element_get_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_get_type ( dom_html_text_area_element * text_area , dom_string * * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_type(text_area := input_text_area; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08a066ac532aea5a"></a>
## `dom_html_text_area_element_get_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | object dom_html_text_area_element |
| `value` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_get_value ( dom_html_text_area_element * text_area , dom_string * * value )
```

Получить свойство значения

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_value(text_area := input_text_area; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:214](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L214) · [html_text_area_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L72)


<a id="method-capi_d1ba941f6b32a98c"></a>
## `dom_html_text_area_element_select`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_text_area_element *` | object формы |

```c
dom_exception dom_html_text_area_element_select ( dom_html_text_area_element * ele )
```

Выберите этот элемент управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_select(ele := input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:504](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L504) · [html_text_area_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L80)


<a id="method-capi_3ced66a9ef5ea515"></a>
## `dom_html_text_area_element_set_access_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Параметр исходного C-объявления. |
| `access_key` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_set_access_key ( dom_html_text_area_element * text_area , dom_string * access_key )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_access_key(text_area := input_text_area; access_key := input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2671760ae9a61793"></a>
## `dom_html_text_area_element_set_cols`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Параметр исходного C-объявления. |
| `cols` | `uint32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_set_cols ( dom_html_text_area_element * text_area , uint32_t cols )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_cols(text_area := input_text_area; cols := input_cols)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ebf24f00a2147ff0"></a>
## `dom_html_text_area_element_set_default_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | object dom_html_text_area_element |
| `default_value` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_set_default_value ( dom_html_text_area_element * text_area , dom_string * default_value )
```

Установите свойство defaultValue.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_default_value(text_area := input_text_area; default_value := input_default_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:192](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L192) · [html_text_area_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L21)


<a id="method-capi_db061440ab21df20"></a>
## `dom_html_text_area_element_set_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | object dom_html_text_area_element |
| `disabled` | `bool` | Статус |

```c
dom_exception dom_html_text_area_element_set_disabled ( dom_html_text_area_element * text_area , bool disabled )
```

Установить отключенное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_disabled(text_area := input_text_area; disabled := input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:122](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L122) · [html_text_area_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L36)


<a id="method-capi_f5fd45fda6412908"></a>
## `dom_html_text_area_element_set_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Параметр исходного C-объявления. |
| `name` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_set_name ( dom_html_text_area_element * text_area , dom_string * name )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_name(text_area := input_text_area; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9063d959d5bb97d8"></a>
## `dom_html_text_area_element_set_read_only`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | object dom_html_text_area_element |
| `read_only` | `bool` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_set_read_only ( dom_html_text_area_element * text_area , bool read_only )
```

Установите свойство readOnly.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_read_only(text_area := input_text_area; read_only := input_read_only)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L150) · [html_text_area_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L60)


<a id="method-capi_49fdcdefee9fc2d4"></a>
## `dom_html_text_area_element_set_rows`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Параметр исходного C-объявления. |
| `rows` | `uint32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_set_rows ( dom_html_text_area_element * text_area , uint32_t rows )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_rows(text_area := input_text_area; rows := input_rows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b867f43a4314063"></a>
## `dom_html_text_area_element_set_tab_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Параметр исходного C-объявления. |
| `tab_index` | `uint32_t` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_set_tab_index ( dom_html_text_area_element * text_area , uint32_t tab_index )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_tab_index(text_area := input_text_area; tab_index := input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1193afdccb8e0d41"></a>
## `dom_html_text_area_element_set_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | object dom_html_text_area_element |
| `value` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_text_area_element_set_value ( dom_html_text_area_element * text_area , dom_string * value )
```

Установите свойство значения

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_value(text_area := input_text_area; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L247) · [html_text_area_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L75)


<a id="method-capi_69e11e43ba218a39"></a>
## `dom_html_title_element_get_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_title_element *` | Титульный элемент |
| `text` | `dom_string * *` | Возвращенный текст |

```c
dom_exception dom_html_title_element_get_text ( dom_html_title_element * ele , dom_string * * text )
```

Получить текст заголовка

**Результат:** DOM_NO_ERR в случае успеха, присваивается dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_title_element_get_text(ele := input_ele; text := input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_title_element.c:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_title_element.c#L150) · [html_title_element.h:16](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_title_element.h#L16)


<a id="method-capi_7bc11c7bdbc4f44a"></a>
## `dom_html_title_element_set_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_title_element *` | Титульный элемент |
| `text` | `dom_string *` | Текстовые данные, которые будут установлены |

```c
dom_exception dom_html_title_element_set_text ( dom_html_title_element * ele , dom_string * text )
```

Установить текст заголовка

**Результат:** DOM_NO_ERR в случае успеха, присваивается dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_title_element_set_text(ele := input_ele; text := input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_title_element.c:163](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_title_element.c#L163) · [html_title_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_title_element.h#L19)


<a id="method-capi_5a21269799c0bc0f"></a>
## `dom_html_u_list_element_get_compact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_u_list_element *` | object dom_html_u_list_element |
| `compact` | `bool *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_u_list_element_get_compact ( dom_html_u_list_element * ele , bool * compact )
```

Получите компактное свойство

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_u_list_element_get_compact(ele := input_ele; compact := input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_ulist_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_ulist_element.c#L87) · [html_ulist_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_ulist_element.h#L17)


<a id="method-capi_0b4dad24fbf5bdd1"></a>
## `dom_html_u_list_element_get_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_u_list_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_u_list_element_get_type ( dom_html_u_list_element * ele , dom_string * * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_u_list_element_get_type(ele := input_ele; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_ulist_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_ulist_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_421dbc6c33a34347"></a>
## `dom_html_u_list_element_set_compact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_u_list_element *` | object dom_html_u_list_element |
| `compact` | `bool` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_u_list_element_set_compact ( dom_html_u_list_element * ele , bool compact )
```

Установите компактное свойство

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_u_list_element_set_compact(ele := input_ele; compact := input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_ulist_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_ulist_element.c#L99) · [html_ulist_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_ulist_element.h#L20)


<a id="method-capi_99a536cc6e6a2cc9"></a>
## `dom_html_u_list_element_set_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `dom_html_u_list_element *` | Параметр исходного C-объявления. |
| `type` | `dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_html_u_list_element_set_type ( dom_html_u_list_element * ele , dom_string * type )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_html_u_list_element_set_type(ele := input_ele; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_ulist_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_ulist_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3c8fe2ca89d9eb33"></a>
## `dom_hubbub_fragment_parser_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `params` | `dom_hubbub_parser_params *` | parameter создания binding |
| `document` | `dom_document *` | pointer на место получения документа. |
| `parser` | `dom_hubbub_parser * *` | pointer на местоположение для получения instance. |
| `fragment` | `dom_document_fragment * *` | Параметр исходного C-объявления. |

```c
dom_hubbub_error dom_hubbub_fragment_parser_create ( dom_hubbub_parser_params * params , dom_document * document , dom_hubbub_parser * * parser , dom_document_fragment * * fragment )
```

Создайте instance parser Hubbub для фрагмента документа.

Создайте instance parser Hubbub

**Результат:** error code

**Форма вызова:**

```lm2
document\dom\libdom\dom_hubbub_fragment_parser_create(params := input_params; document := input_document; parser := input_parser; fragment := input_fragment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [parser.c:868](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L868) · [parser.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L73) · [parser.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L74)


<a id="method-capi_ab9d6a0f807683ea"></a>
## `dom_hubbub_parser_completed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `dom_hubbub_parser *` | object parser |

```c
dom_hubbub_error dom_hubbub_parser_completed ( dom_hubbub_parser * parser )
```

Сообщите parser, что поток данных пуст.

Уведомить parser о завершении синтаксического анализа

**Результат:** DOM_HUBBUB_OK в случае успеха, DOM_HUBBUB_HUBBUB_ERR | <hubbub_error> on сбой базового parser DOMHUBBUB_UNKNOWN | <lwc_error>        on сбой libwapcaplet

**Форма вызова:**

```lm2
document\dom\libdom\dom_hubbub_parser_completed(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [parser.c:1031](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L1031) · [parser.h:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L90) · [parser.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L91)


<a id="method-capi_22dd82d4acca2ccb"></a>
## `dom_hubbub_parser_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `params` | `dom_hubbub_parser_params *` | parameter создания binding |
| `parser` | `dom_hubbub_parser * *` | pointer на местоположение для получения instance. |
| `document` | `dom_document * *` | pointer на место получения документа. |

```c
dom_hubbub_error dom_hubbub_parser_create ( dom_hubbub_parser_params * params , dom_hubbub_parser * * parser , dom_document * * document )
```

Создайте instance parser Hubbub

**Результат:** error code

**Форма вызова:**

```lm2
document\dom\libdom\dom_hubbub_parser_create(params := input_params; parser := input_parser; document := input_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [parser.c:741](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L741) · [parser.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L68) · [parser.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L69)


<a id="method-capi_0df3eae5fc69d9d3"></a>
## `dom_hubbub_parser_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `dom_hubbub_parser *` | object parser Hubbub |

```c
void dom_hubbub_parser_destroy ( dom_hubbub_parser * parser )
```

Уничтожить instance parser Hubbub

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_hubbub_parser_destroy(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [parser.c:992](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L992) · [parser.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L79) · [parser.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L80)


<a id="method-capi_bf9fbe7b242b8392"></a>
## `dom_hubbub_parser_get_encoding`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `dom_hubbub_parser *` | object parser |
| `source` | `dom_hubbub_encoding_source *` | encoding_source |

```c
const char * dom_hubbub_parser_get_encoding ( dom_hubbub_parser * parser , dom_hubbub_encoding_source * source )
```

Получить кодировку документа

Получить кодировку

**Результат:** имя кодировки

**Форма вызова:**

```lm2
document\dom\libdom\dom_hubbub_parser_get_encoding(parser := input_parser; source := input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [parser.c:1055](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L1055) · [parser.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L93) · [parser.h:94](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L94)


<a id="method-capi_c371a6fadd00e001"></a>
## `dom_hubbub_parser_insert_chunk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `dom_hubbub_parser *` | Параметр исходного C-объявления. |
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `length` | `size_t` | Параметр исходного C-объявления. |

```c
dom_hubbub_error dom_hubbub_parser_insert_chunk ( dom_hubbub_parser * parser , const uint8_t * data , size_t length )
```

вставить данные в stream анализа, но не анализировать его

**Native result:** `dom_hubbub_error`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_hubbub_parser_insert_chunk(parser := input_parser; data := input_data; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [parser.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L86) · [parser.h:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L87)


<a id="method-capi_b50c667beada9fea"></a>
## `dom_hubbub_parser_parse_chunk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `dom_hubbub_parser *` | object parser |
| `data` | `const uint8_t *` | Данные для анализа |
| `len` | `size_t` | Длина данных, подлежащих анализу |

```c
dom_hubbub_error dom_hubbub_parser_parse_chunk ( dom_hubbub_parser * parser , const uint8_t * data , size_t len )
```

Разобрать фрагмент данных

Анализ данных с помощью parser Hubbub

**Результат:** DOM_HUBBUB_OK при успехе, DOM_HUBBUB_HUBBUB_ERR | <hubbub_error>  при сбое

**Форма вызова:**

```lm2
document\dom\libdom\dom_hubbub_parser_parse_chunk(parser := input_parser; data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [parser.c:1010](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L1010) · [parser.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L82) · [parser.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L83)


<a id="method-capi_20f78fe091e31cbc"></a>
## `dom_hubbub_parser_pause`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `dom_hubbub_parser *` | object parser |
| `pause` | `bool` | Состояние паузы, которое необходимо установить. |

```c
dom_hubbub_error dom_hubbub_parser_pause ( dom_hubbub_parser * parser , bool pause )
```

Установите состояние паузы анализа.

**Результат:** DOM_HUBBUB_OK при успехе, DOM_HUBBUB_HUBBUB_ERR | <hubbub_error>  при сбое

**Форма вызова:**

```lm2
document\dom\libdom\dom_hubbub_parser_pause(parser := input_parser; pause := input_pause)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [parser.h:97](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L97) · [parser.h:105](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L105)


<a id="method-capi_f40c68b8b1831ab1"></a>
## `dom_implementation_create_document`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `impl_type` | `uint32_t` | type object документа, который необходимо создать |
| `namespace` | `const char *` | namespace URI элемента документа. |
| `qname` | `const char *` | Полное имя элемента документа |
| `doctype` | `struct dom_document_type *` | type документа, который нужно создать |
| `daf` | `dom_events_default_action_fetcher` | Параметр исходного C-объявления. |
| `daf_ctx` | `void *` | Параметр исходного C-объявления. |
| `doc` | `struct dom_document * *` | pointer на местоположение для получения результата |

```c
dom_exception dom_implementation_create_document ( uint32_t impl_type , const char * namespace , const char * qname , struct dom_document_type * doctype , dom_events_default_action_fetcher daf , void * daf_ctx , struct dom_document * * doc )
```

Создать узел документа

**Результат:** DOM_NO_ERR в случае успеха, DOM_INVALID_CHARACTER_ERR, если ::qname недействителен, DOM_NAMESPACE_ERR, если ::qname имеет неправильный формат, или если ::qname имеет префикс и ::namespace — NULL, или если ::qname — NULL и ::namespace — не NULL, или если ::qname имеет префикс "xml" и ::namespace не "http://www.w3.org/XML/1998/namespace", или если ::impl не поддерживает функцию "XML" и ::namespace не NULL,
DOM_WRONG_DOCUMENT_ERR    if ::doctype уже используется в документе или если он не был создан ::impl, DOM_NOT_SUPPORTED_ERR, если ::impl не поддерживает эту функцию "XML" и язык, представленный через Document, не поддерживают namespace XML.

На документ будет сделана ссылка, поэтому клиенту не нужно делать это явно. Клиент должен отменить ссылку на документ после завершения работы с ним.

**Форма вызова:**

```lm2
document\dom\libdom\dom_implementation_create_document(impl_type := input_impl_type; namespace := input_namespace; qname := input_qname; doctype := input_doctype; daf := input_daf; daf_ctx := input_daf_ctx; doc := input_doc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [implementation.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/implementation.c#L123) · [implementation.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/implementation.h#L41)


<a id="method-capi_4488c29556c01d7a"></a>
## `dom_implementation_create_document_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `qname` | `const char *` | Полное имя type документа |
| `public_id` | `const char *` | Открытый идентификатор внешнего подмножества |
| `system_id` | `const char *` | Идентификатор системы внешнего подмножества |
| `doctype` | `struct dom_document_type * *` | pointer на местоположение для получения результата |

```c
dom_exception dom_implementation_create_document_type ( const char * qname , const char * public_id , const char * system_id , struct dom_document_type * * doctype )
```

Создайте узел type документа

**Результат:** DOM_NO_ERR в случае успеха, DOM_INVALID_CHARACTER_ERR, если ::qname недействителен, DOM_NAMESPACE_ERR, если ::qname имеет неправильный формат, DOM_NOT_SUPPORTED_ERR, если ::impl не поддерживает функцию "XML", а язык, предоставляемый через Document, не поддерживает namespace XML.

Будет ссылка на тип документа, поэтому клиенту не нужно делать это явно. Клиент должен отменить ссылку на тип документа после завершения работы с ним.

**Форма вызова:**

```lm2
document\dom\libdom\dom_implementation_create_document_type(qname := input_qname; public_id := input_public_id; system_id := input_system_id; doctype := input_doctype)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [implementation.c:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/implementation.c#L41) · [implementation.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/implementation.h#L36)


<a id="method-capi_a9a5c73b94d1466f"></a>
## `dom_implementation_get_feature`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `feature` | `const char *` | Запрошенная функция |
| `version` | `const char *` | Номер версии функции |
| `object` | `void * *` | pointer местоположения для получения object |

```c
dom_exception dom_implementation_get_feature ( const char * feature , const char * version , void * * object )
```

Получить специализированный object, реализующий указанную функцию и версию.

**Результат:** DOM_NO_ERR.

Любая memory, выделенная этим вызовом, должна быть выделена с использованием предоставленной function (де)распределения memory.

**Форма вызова:**

```lm2
document\dom\libdom\dom_implementation_get_feature(feature := input_feature; version := input_version; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [implementation.c:274](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/implementation.c#L274) · [implementation.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/implementation.h#L49)


<a id="method-capi_57c64d260f55ed06"></a>
## `dom_implementation_has_feature`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `feature` | `const char *` | Функция для проверки |
| `version` | `const char *` | Номер версии функции, которую необходимо проверить. |
| `result` | `bool *` | pointer на местоположение для получения результата |

```c
dom_exception dom_implementation_has_feature ( const char * feature , const char * version , bool * result )
```

Проверьте, реализует ли реализация DOM определенную функцию и версию.

**Результат:** DOM_NO_ERR.

**Форма вызова:**

```lm2
document\dom\libdom\dom_implementation_has_feature(feature := input_feature; version := input_version; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [implementation.c:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/implementation.c#L21) · [implementation.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/implementation.h#L32)


<a id="method-capi_a47c62e8957481e9"></a>
## `dom_namednodemap_get_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `map` | `struct dom_namednodemap *` | Параметр исходного C-объявления. |
| `length` | `dom_ulong *` | Параметр исходного C-объявления. |

```c
dom_exception dom_namednodemap_get_length ( struct dom_namednodemap * map , dom_ulong * length )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_namednodemap_get_length(map := input_map; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [namednodemap.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/namednodemap.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_67b8bb3e99d85297"></a>
## `dom_namednodemap_ref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `map` | `struct dom_namednodemap *` | Параметр исходного C-объявления. |

```c
void dom_namednodemap_ref ( struct dom_namednodemap * map )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_namednodemap_ref(map := input_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [namednodemap.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/namednodemap.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f7ff4f9866357609"></a>
## `dom_namednodemap_unref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `map` | `struct dom_namednodemap *` | Параметр исходного C-объявления. |

```c
void dom_namednodemap_unref ( struct dom_namednodemap * map )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_namednodemap_unref(map := input_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [namednodemap.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/namednodemap.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e1105d10562346f1"></a>
## `dom_namespace_finalise`

### Аргументы

Без аргументов.

```c
extern dom_exception dom_namespace_finalise ( void )
```

Дополнительная function очистки namespace, вызываемая клиентом

Завершение компонента namespace

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова:**

```lm2
document\dom\libdom\dom_namespace_finalise()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [namespace.c:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/utils/namespace.c#L80) · [dom.h:121](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/dom.h#L121) · [dom.h:122](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/dom.h#L122)


<a id="method-capi_571e8ede95aa0197"></a>
## `dom_node_append_child`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `new_child` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `struct dom_node * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_append_child ( struct dom_node * node , struct dom_node * new_child , struct dom_node * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_append_child(node := input_node; new_child := input_new_child; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:368](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L368)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b36efe0bf5e2dcb2"></a>
## `dom_node_clone_node`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `deep` | `bool` | Параметр исходного C-объявления. |
| `result` | `struct dom_node * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_clone_node ( struct dom_node * node , bool deep , struct dom_node * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_clone_node(node := input_node; deep := input_deep; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:389](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L389)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56d8e780256e6cb9"></a>
## `dom_node_compare_document_position`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `other` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `uint16_t *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_compare_document_position ( struct dom_node * node , struct dom_node * other , uint16_t * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_compare_document_position(node := input_node; other := input_other; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:466](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L466)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d040cdf9138fd55"></a>
## `dom_node_get_attributes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `struct dom_namednodemap * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_attributes ( struct dom_node * node , struct dom_namednodemap * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_attributes(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:310](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L310)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_57e039b328d099c5"></a>
## `dom_node_get_base`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_base ( struct dom_node * node , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_base(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:458](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L458)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_080387c3722b13e5"></a>
## `dom_node_get_child_nodes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `struct dom_nodelist * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_child_nodes ( struct dom_node * node , struct dom_nodelist * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_child_nodes(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:260](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L260)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa8f78be67036c4d"></a>
## `dom_node_get_feature`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `feature` | `dom_string *` | Параметр исходного C-объявления. |
| `version` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `void * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_feature ( struct dom_node * node , dom_string * feature , dom_string * version , void * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_feature(node := input_node; feature := input_feature; version := input_version; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:548](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L548)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0cb5052cd6af8d82"></a>
## `dom_node_get_first_child`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `dom_node * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_first_child ( struct dom_node * node , dom_node * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_first_child(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:269](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L269)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ab493a2295c1daad"></a>
## `dom_node_get_last_child`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `dom_node * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_last_child ( struct dom_node * node , dom_node * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_last_child(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:279](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L279)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b6d881c26fa5589"></a>
## `dom_node_get_local_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_local_name ( struct dom_node * node , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_local_name(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:441](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L441)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e71047728b35284c"></a>
## `dom_node_get_namespace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_namespace ( struct dom_node * node , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_namespace(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:417](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L417)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_093a9868c9a72bb2"></a>
## `dom_node_get_next_sibling`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `dom_node * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_next_sibling ( struct dom_node * node , dom_node * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_next_sibling(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L300)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_210eafb45f91a1c5"></a>
## `dom_node_get_node_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_node_name ( struct dom_node * node , dom_string * * result )
```

Все остальное виртуально.

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_node_name(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:213](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L213) · [node.h:215](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L215)


<a id="method-capi_73715297532b9ccf"></a>
## `dom_node_get_node_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `dom_node_type *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_node_type ( struct dom_node * node , dom_node_type * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_node_type(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:241](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L241)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa3cabe12f7f5788"></a>
## `dom_node_get_node_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_node_value ( struct dom_node * node , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_node_value(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:223](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L223)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b110d6b32efc671e"></a>
## `dom_node_get_owner_document`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `struct dom_document * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_owner_document ( struct dom_node * node , struct dom_document * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_owner_document(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:319](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L319)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5a25f8615153a5fe"></a>
## `dom_node_get_parent_node`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `dom_node * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_parent_node ( struct dom_node * node , dom_node * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_parent_node(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:250](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L250)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ee5cc551640cbcc"></a>
## `dom_node_get_prefix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_prefix ( struct dom_node * node , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_prefix(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:425](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L425)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f8d9980dde4276ee"></a>
## `dom_node_get_previous_sibling`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `dom_node * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_previous_sibling ( struct dom_node * node , dom_node * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_previous_sibling(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:289](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L289)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8c3e80beea1d95b"></a>
## `dom_node_get_text_content`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_text_content ( struct dom_node * node , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_text_content(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:479](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L479)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0693377e376b43fe"></a>
## `dom_node_get_user_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `const struct dom_node *` | Параметр исходного C-объявления. |
| `key` | `const dom_string *` | Параметр исходного C-объявления. |
| `result` | `void * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_get_user_data ( const struct dom_node * node , const dom_string * key , void * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_get_user_data(node := input_node; key := input_key; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:570](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L570)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c606949e6cd29336"></a>
## `dom_node_has_attributes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `bool *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_has_attributes ( struct dom_node * node , bool * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_has_attributes(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:449](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L449)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08e217eec0ca2921"></a>
## `dom_node_has_child_nodes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `bool *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_has_child_nodes ( struct dom_node * node , bool * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_has_child_nodes(node := input_node; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:380](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L380)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38b714e2c2f613c0"></a>
## `dom_node_insert_before`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `new_child` | `struct dom_node *` | Параметр исходного C-объявления. |
| `ref_child` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `struct dom_node * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_insert_before ( struct dom_node * node , struct dom_node * new_child , struct dom_node * ref_child , struct dom_node * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_insert_before(node := input_node; new_child := input_new_child; ref_child := input_ref_child; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:328](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L328)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6256046e78004e45"></a>
## `dom_node_is_default_namespace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `namespace` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `bool *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_is_default_namespace ( struct dom_node * node , dom_string * namespace , bool * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_is_default_namespace(node := input_node; namespace := input_namespace; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:517](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L517)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d2b6275dd0e2497"></a>
## `dom_node_is_equal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `other` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `bool *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_is_equal ( struct dom_node * node , struct dom_node * other , bool * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_is_equal(node := input_node; other := input_other; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:537](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L537)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b39dfce6d99f001d"></a>
## `dom_node_is_same`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `other` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `bool *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_is_same ( struct dom_node * node , struct dom_node * other , bool * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_is_same(node := input_node; other := input_other; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:497](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L497)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c168c97ae03f719"></a>
## `dom_node_is_supported`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `feature` | `dom_string *` | Параметр исходного C-объявления. |
| `version` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `bool *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_is_supported ( struct dom_node * node , dom_string * feature , dom_string * version , bool * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_is_supported(node := input_node; feature := input_feature; version := input_version; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:406](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L406)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a94184cedc083eb4"></a>
## `dom_node_lookup_namespace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `prefix` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_lookup_namespace ( struct dom_node * node , dom_string * prefix , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_lookup_namespace(node := input_node; prefix := input_prefix; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:528](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L528)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b974f96c24c5b2f"></a>
## `dom_node_lookup_prefix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `namespace` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_lookup_prefix ( struct dom_node * node , dom_string * namespace , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_lookup_prefix(node := input_node; namespace := input_namespace; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:508](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L508)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2fbd6617412bfa2e"></a>
## `dom_node_normalize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_normalize ( struct dom_node * node )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_normalize(node := input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:399](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L399)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_823b3836420dc3d7"></a>
## `dom_node_ref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `dom_node *` | Параметр исходного C-объявления. |

```c
static inline dom_node * dom_node_ref ( dom_node * node )
```

method ref/unref определяют

**Native result:** `dom_node *`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_ref(node := input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:176](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L176) · [node.h:178](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L178)


<a id="method-capi_19e327571e16c6d6"></a>
## `dom_node_remove_child`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `old_child` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `struct dom_node * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_remove_child ( struct dom_node * node , struct dom_node * old_child , struct dom_node * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_remove_child(node := input_node; old_child := input_old_child; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:356](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L356)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e02c5e957c94f6c1"></a>
## `dom_node_replace_child`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `new_child` | `struct dom_node *` | Параметр исходного C-объявления. |
| `old_child` | `struct dom_node *` | Параметр исходного C-объявления. |
| `result` | `struct dom_node * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_replace_child ( struct dom_node * node , struct dom_node * new_child , struct dom_node * old_child , struct dom_node * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_replace_child(node := input_node; new_child := input_new_child; old_child := input_old_child; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:342](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L342)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_88cb3652d4196b50"></a>
## `dom_node_set_node_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `value` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_set_node_value ( struct dom_node * node , dom_string * value )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_set_node_value(node := input_node; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:232](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L232)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fdd8d890e9ca551b"></a>
## `dom_node_set_prefix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `prefix` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_set_prefix ( struct dom_node * node , dom_string * prefix )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_set_prefix(node := input_node; prefix := input_prefix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:433](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L433)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55e6c234f11bfffb"></a>
## `dom_node_set_text_content`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `content` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_set_text_content ( struct dom_node * node , dom_string * content )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_set_text_content(node := input_node; content := input_content)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:488](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L488)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_97fea49bd15a7131"></a>
## `dom_node_set_user_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `struct dom_node *` | Параметр исходного C-объявления. |
| `key` | `dom_string *` | Параметр исходного C-объявления. |
| `data` | `void *` | Параметр исходного C-объявления. |
| `handler` | `dom_user_data_handler` | Параметр исходного C-объявления. |
| `result` | `void * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_set_user_data ( struct dom_node * node , dom_string * key , void * data , dom_user_data_handler handler , void * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_set_user_data(node := input_node; key := input_key; data := input_data; handler := input_handler; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:558](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L558)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ade14346b2c68f1a"></a>
## `dom_node_try_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `dom_node *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_node_try_destroy ( dom_node * node )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_try_destroy(node := input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:188](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L188)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38cef618b3afd847"></a>
## `dom_node_unref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `dom_node *` | Параметр исходного C-объявления. |

```c
static inline void dom_node_unref ( dom_node * node )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_node_unref(node := input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:195](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L195)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b5511ea8dacd187f"></a>
## `dom_nodelist_get_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `struct dom_nodelist *` | Параметр исходного C-объявления. |
| `length` | `uint32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_nodelist_get_length ( struct dom_nodelist * list , uint32_t * length )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_nodelist_get_length(list := input_list; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nodelist.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/nodelist.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4acd69265d3223a8"></a>
## `dom_nodelist_ref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `struct dom_nodelist *` | Параметр исходного C-объявления. |

```c
void dom_nodelist_ref ( struct dom_nodelist * list )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_nodelist_ref(list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nodelist.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/nodelist.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aa536c721f5306ff"></a>
## `dom_nodelist_unref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `struct dom_nodelist *` | Параметр исходного C-объявления. |

```c
void dom_nodelist_unref ( struct dom_nodelist * list )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_nodelist_unref(list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nodelist.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/nodelist.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d1441c5225c1e03f"></a>
## `dom_string_at`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `dom_string *` | Параметр исходного C-объявления. |
| `index` | `uint32_t` | Позиция персонажа |
| `ch` | `uint32_t *` | Символ UCS4 |

```c
dom_exception dom_string_at ( dom_string * str , uint32_t index , uint32_t * ch )
```

Получите символ UCS-4  по index позиции, index должен быть в [0, длина), а длину можно получить, вызвав dom_string_length.

Получите символ UCS4 по index позиции.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_at(str := input_str; index := input_index; ch := input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:486](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L486) · [string.h:81](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L81) · [string.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L84)


<a id="method-capi_faf6f2a2f9a6c60e"></a>
## `dom_string_byte_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const dom_string *` | object dom_string |

```c
size_t dom_string_byte_length ( const dom_string * str )
```

Получите длину этого dom_string в byte.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_byte_length(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:906](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L906) · [string.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L78) · [string.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L79)


<a id="method-capi_f84968ec22e590a1"></a>
## `dom_string_caseless_isequal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s1` | `const dom_string *` | Первая string для сравнения |
| `s2` | `const dom_string *` | Вторая string для сравнения |

```c
bool dom_string_caseless_isequal ( const dom_string * s1 , const dom_string * s2 )
```

Без учета регистра сравнить две string DOM

**Результат:** true, если string совпадают, в противном случае — false

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_caseless_isequal(s1 := input_s1; s2 := input_s2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L247) · [string.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L55) · [string.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L56)


<a id="method-capi_d6c081f872517652"></a>
## `dom_string_caseless_lwc_isequal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s1` | `const dom_string *` | Первая string для сравнения |
| `s2` | `lwc_string *` | Вторая string для сравнения |

```c
bool dom_string_caseless_lwc_isequal ( const dom_string * s1 , lwc_string * s2 )
```

Сравнение string DOM и lwc_string без учета регистра

Без учета регистра сравнить string DOM с lwc_string

**Результат:** true, если string совпадают, в противном случае — false

Возвращает false, если любой из них равен NULL.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_caseless_lwc_isequal(s1 := input_s1; s2 := input_s2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:335](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L335) · [string.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L60) · [string.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L61)


<a id="method-capi_af30744b5e0f119f"></a>
## `dom_string_concat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s1` | `dom_string *` | Первая string |
| `s2` | `dom_string *` | Вторая string |
| `result` | `dom_string * *` | pointer на местоположение для получения результата |

```c
dom_exception dom_string_concat ( dom_string * s1 , dom_string * s2 , dom_string * * result )
```

Объединить две string dom

**Результат:** DOM_NO_ERR при успехе, DOM_NO_MEM_ERR при нехватке memory.

На возвращенную string будет сделана ссылка. Клиент должен разыменовать его, как только закончит с ним.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_concat(s1 := input_s1; s2 := input_s2; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:533](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L533) · [string.h:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L87) · [string.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L88)


<a id="method-capi_cc2e0c17fd035f7c"></a>
## `dom_string_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `const uint8_t *` | pointer на string символов |
| `len` | `size_t` | Длина string символов в byte |
| `str` | `dom_string * *` | pointer на местоположение для получения результата |

```c
dom_exception dom_string_create ( const uint8_t * ptr , size_t len , dom_string * * str )
```

Создайте string DOM из string символов.

**Результат:** DOM_NO_ERR при успехе, DOM_NO_MEM_ERR при нехватке memory.

На возвращаемую string уже будет ссылка, поэтому нет необходимости явно ссылаться на нее.

Переданная string символов будет скопирована для использования возвращенной string DOM.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_create(ptr := input_ptr; len := input_len; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L75) · [string.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L43) · [string.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L44)


<a id="method-capi_cdab38d0e4071443"></a>
## `dom_string_create_interned`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `const uint8_t *` | pointer на string символов |
| `len` | `size_t` | Длина string символов в byte |
| `str` | `dom_string * *` | pointer на местоположение для получения результата |

```c
dom_exception dom_string_create_interned ( const uint8_t * ptr , size_t len , dom_string * * str )
```

Создайте внутреннюю string DOM из string символов.

**Результат:** DOM_NO_ERR при успехе, DOM_NO_MEM_ERR при нехватке memory.

На возвращаемую string уже будет ссылка, поэтому нет необходимости явно ссылаться на нее.

Переданная string символов будет скопирована для использования возвращенной string DOM.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_create_interned(ptr := input_ptr; len := input_len; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L123) · [string.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L46)


<a id="method-capi_e3d8eec69efbb889"></a>
## `dom_string_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const dom_string *` | object dom_string |

```c
const char * dom_string_data ( const dom_string * str )
```

Получите необработанные данные символов dom_string.

**Результат:** pointer string C

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_data(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:887](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L887) · [string.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L71) · [string.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L76)


<a id="method-capi_bc4cc39fb54a9833"></a>
## `dom_string_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `dom_string *` | Параметр исходного C-объявления. |

```c
void dom_string_destroy ( dom_string * str )
```

Уничтожить string DOM.

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_destroy(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L32) · [string.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L33)


<a id="method-capi_d7c906152f506317"></a>
## `dom_string_hash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `dom_string *` | string для вычисления хеша |

```c
uint32_t dom_string_hash ( dom_string * str )
```

Вычислить хеш-значение из string dom

**Результат:** Хэш-значение, связанное со string

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_hash(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:844](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L844) · [string.h:113](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L113) · [string.h:114](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L114)


<a id="method-capi_07ca2307c14f2321"></a>
## `dom_string_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `dom_string *` | string для поиска |
| `chr` | `uint32_t` | Значение UCS4, которое нужно искать |

```c
uint32_t dom_string_index ( dom_string * str , uint32_t chr )
```

Получить index первого вхождения символа в string dom

**Результат:** index найденного символа или -1, если он не найден.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_index(str := input_str; chr := input_chr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:384](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L384) · [string.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L63) · [string.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L64)


<a id="method-capi_113604229fad01e0"></a>
## `dom_string_insert`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `target` | `dom_string *` | pointer на string для вставки |
| `source` | `dom_string *` | pointer на string для вставки |
| `offset` | `uint32_t` | offset символов в месте вставки |
| `result` | `dom_string * *` | pointer на местоположение для получения результата |

```c
dom_exception dom_string_insert ( dom_string * target , dom_string * source , uint32_t offset , dom_string * * result )
```

Вставьте данные в string dom в заданном месте.

**Результат:** DOM_NO_ERR в случае успеха, DOM_NO_MEM_ERR в случае исчерпания memory, DOM_INDEX_SIZE_ERR, если ::offset > len(::target).

У возвращаемой string будет увеличено количество ссылок. Клиент должен разыменовать его, как только закончит с ним.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_insert(target := input_target; source := input_source; offset := input_offset; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:647](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L647) · [string.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L95) · [string.h:96](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L96)


<a id="method-capi_95246c1e7b569256"></a>
## `dom_string_intern`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `dom_string *` | dom_string будет интернирован. |
| `lwcstr` | `struct lwc_string_s * *` | Результат lwc_string |

```c
dom_exception dom_string_intern ( dom_string * str , struct lwc_string_s * * lwcstr )
```

Получить внутреннее представление string dom

Сделать dom_string интернированным

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_intern(str := input_str; lwcstr := input_lwcstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:166](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L166) · [string.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L49) · [string.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L50)


<a id="method-capi_456e4765f59dd6fd"></a>
## `dom_string_isequal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s1` | `const dom_string *` | Первая string для сравнения |
| `s2` | `const dom_string *` | Вторая string для сравнения |

```c
bool dom_string_isequal ( const dom_string * s1 , const dom_string * s2 )
```

Чувствительно к регистру сравнить две string DOM

**Результат:** true, если string совпадают, в противном случае — false

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_isequal(s1 := input_s1; s2 := input_s2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L200) · [string.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L53) · [string.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L54)


<a id="method-capi_5d0f532024de640c"></a>
## `dom_string_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `dom_string *` | string для измерения длины |

```c
uint32_t dom_string_length ( dom_string * str )
```

Получить длину в символах string dom

**Результат:** Длина string, в символах

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_length(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:463](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L463) · [string.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L68) · [string.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L69)


<a id="method-capi_f696c731d25c8f1e"></a>
## `dom_string_lwc_isequal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s1` | `const dom_string *` | Первая string для сравнения |
| `s2` | `lwc_string *` | Вторая string для сравнения |

```c
bool dom_string_lwc_isequal ( const dom_string * s1 , lwc_string * s2 )
```

Чувствительно к регистру сравнивайте string DOM и lwc_string.

Чувствительно к регистру сравнивайте string DOM со string lwc_string.

**Результат:** true, если string совпадают, в противном случае — false

Возвращает false, если любой из них равен NULL.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_lwc_isequal(s1 := input_s1; s2 := input_s2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L300) · [string.h:58](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L58) · [string.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L59)


<a id="method-capi_00e39f5757f8ffa0"></a>
## `dom_string_ref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline dom_string * dom_string_ref ( dom_string * str )
```

Заявить ссылку на string DOM

**Native result:** `dom_string *`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_ref(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L24) · [string.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L25)


<a id="method-capi_e879e4f0e423a822"></a>
## `dom_string_replace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `target` | `dom_string *` | pointer на string, в которой необходимо заменить раздел |
| `source` | `dom_string *` | pointer на string замены |
| `i1` | `uint32_t` | index символа начала заменяемого региона |
| `i2` | `uint32_t` | index символа конца региона для замены |
| `result` | `dom_string * *` | pointer на местоположение для получения результата |

```c
dom_exception dom_string_replace ( dom_string * target , dom_string * source , uint32_t i1 , uint32_t i2 , dom_string * * result )
```

Заменить часть string dom

**Результат:** DOM_NO_ERR в случае успеха, DOM_NO_MEM_ERR в случае исчерпания memory.

У возвращаемой string будет увеличено количество ссылок. Клиент должен разыменовать его, как только закончит с ним.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_replace(target := input_target; source := input_source; i1 := input_i1; i2 := input_i2; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:741](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L741) · [string.h:100](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L100) · [string.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L101)


<a id="method-capi_2777e29a91c328b2"></a>
## `dom_string_rindex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `dom_string *` | string для поиска |
| `chr` | `uint32_t` | Значение UCS4, которое нужно искать |

```c
uint32_t dom_string_rindex ( dom_string * str , uint32_t chr )
```

Получить index последнего вхождения символа в string dom

**Результат:** index найденного символа или -1, если он не найден.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_rindex(str := input_str; chr := input_chr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:421](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L421) · [string.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L65) · [string.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L66)


<a id="method-capi_02a86612b8add1fc"></a>
## `dom_string_substr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `dom_string *` | string, из которой нужно извлечь |
| `i1` | `uint32_t` | index символа начала подстроки |
| `i2` | `uint32_t` | index символа конца подстроки |
| `result` | `dom_string * *` | pointer на местоположение для получения результата |

```c
dom_exception dom_string_substr ( dom_string * str , uint32_t i1 , uint32_t i2 , dom_string * * result )
```

Извлечь подстроку из string dom

**Результат:** DOM_NO_ERR при успехе, DOM_NO_MEM_ERR при нехватке memory.

У возвращаемой string будет увеличено количество ссылок. Клиент должен разыменовать его, как только закончит с ним.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_substr(str := input_str; i1 := input_i1; i2 := input_i2; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:588](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L588) · [string.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L91) · [string.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L92)


<a id="method-capi_0f06760317d0337b"></a>
## `dom_string_tolower`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `source` | `dom_string *` | Параметр исходного C-объявления. |
| `ascii_only` | `bool` | Преобразовывать ли только [a-z] в [A-Z] |
| `lower` | `dom_string * *` | pointer результата для string в нижнем регистре.  Звонящий владеет реф. |

```c
dom_exception dom_string_tolower ( dom_string * source , bool ascii_only , dom_string * * lower )
```

Создать строчную версию данной string

Преобразовать данную string в нижний регистр

**Результат:** DOM_NO_ERR об успехе.

примечание: прямо сейчас вернет DOM_NOT_SUPPORTED_ERR, если ascii_only имеет значение false.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_tolower(source := input_source; ascii_only := input_ascii_only; lower := input_lower)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:966](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L966) · [string.h:109](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L109) · [string.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L110)


<a id="method-capi_48bd23621b97dfda"></a>
## `dom_string_toupper`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `source` | `dom_string *` | Параметр исходного C-объявления. |
| `ascii_only` | `bool` | Преобразовывать ли только [a-z] в [A-Z] |
| `upper` | `dom_string * *` | pointer результата для string в верхнем регистре.  Звонящий владеет реф. |

```c
dom_exception dom_string_toupper ( dom_string * source , bool ascii_only , dom_string * * upper )
```

Создать версию заданной string в верхнем регистре

Преобразовать данную string в верхний регистр

**Результат:** DOM_NO_ERR об успехе.

примечание: прямо сейчас вернет DOM_NOT_SUPPORTED_ERR, если ascii_only имеет значение false.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_toupper(source := input_source; ascii_only := input_ascii_only; upper := input_upper)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:920](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L920) · [string.h:105](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L105) · [string.h:106](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L106)


<a id="method-capi_fa4f38dd0dab1857"></a>
## `dom_string_unref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `dom_string *` | Параметр исходного C-объявления. |

```c
static inline void dom_string_unref ( dom_string * str )
```

Освободите ссылку на string DOM.

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_string_unref(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L35) · [string.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L36)


<a id="method-capi_3f378121215aeb05"></a>
## `dom_text_get_is_element_content_whitespace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text` | `struct dom_text *` | Параметр исходного C-объявления. |
| `result` | `bool *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_text_get_is_element_content_whitespace ( struct dom_text * text , bool * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_text_get_is_element_content_whitespace(text := input_text; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [text.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/text.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c86af1b45672283"></a>
## `dom_text_get_whole_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text` | `struct dom_text *` | Параметр исходного C-объявления. |
| `result` | `dom_string * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_text_get_whole_text ( struct dom_text * text , dom_string * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_text_get_whole_text(text := input_text; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [text.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/text.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8d42cd875f5abd9"></a>
## `dom_text_replace_whole_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text` | `struct dom_text *` | Параметр исходного C-объявления. |
| `content` | `dom_string *` | Параметр исходного C-объявления. |
| `result` | `struct dom_text * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_text_replace_whole_text ( struct dom_text * text , dom_string * content , struct dom_text * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_text_replace_whole_text(text := input_text; content := input_content; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [text.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/text.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d04e245d860c7aed"></a>
## `dom_text_split_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text` | `struct dom_text *` | Параметр исходного C-объявления. |
| `offset` | `uint32_t` | Параметр исходного C-объявления. |
| `result` | `struct dom_text * *` | Параметр исходного C-объявления. |

```c
static inline dom_exception dom_text_split_text ( struct dom_text * text , uint32_t offset , struct dom_text * * result )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_text_split_text(text := input_text; offset := input_offset; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [text.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/text.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3345fb6d84dfe3b"></a>
## `dom_tokenlist_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `struct dom_tokenlist *` | Параметр исходного C-объявления. |
| `value` | `struct dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_tokenlist_add ( struct dom_tokenlist * list , struct dom_string * value )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_tokenlist_add(list := input_list; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e428d7161f9f2d4"></a>
## `dom_tokenlist_contains`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `struct dom_tokenlist *` | Параметр исходного C-объявления. |
| `value` | `struct dom_string *` | Параметр исходного C-объявления. |
| `contains` | `bool *` | Параметр исходного C-объявления. |

```c
dom_exception dom_tokenlist_contains ( struct dom_tokenlist * list , struct dom_string * value , bool * contains )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_tokenlist_contains(list := input_list; value := input_value; contains := input_contains)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9686a29f5088d874"></a>
## `dom_tokenlist_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ele` | `struct dom_element *` | Параметр исходного C-объявления. |
| `attr` | `struct dom_string *` | Параметр исходного C-объявления. |
| `list` | `dom_tokenlist * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_tokenlist_create ( struct dom_element * ele , struct dom_string * attr , dom_tokenlist * * list )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_tokenlist_create(ele := input_ele; attr := input_attr; list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_83bfb8584b05765b"></a>
## `dom_tokenlist_get_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `struct dom_tokenlist *` | Параметр исходного C-объявления. |
| `length` | `uint32_t *` | Параметр исходного C-объявления. |

```c
dom_exception dom_tokenlist_get_length ( struct dom_tokenlist * list , uint32_t * length )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_tokenlist_get_length(list := input_list; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b730f70316d7ff2d"></a>
## `dom_tokenlist_get_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `struct dom_tokenlist *` | Параметр исходного C-объявления. |
| `value` | `struct dom_string * *` | Параметр исходного C-объявления. |

```c
dom_exception dom_tokenlist_get_value ( struct dom_tokenlist * list , struct dom_string * * value )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_tokenlist_get_value(list := input_list; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_530eef5206da1e52"></a>
## `dom_tokenlist_ref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `struct dom_tokenlist *` | Параметр исходного C-объявления. |

```c
void dom_tokenlist_ref ( struct dom_tokenlist * list )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_tokenlist_ref(list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ac9ab0a116bb9364"></a>
## `dom_tokenlist_remove`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `struct dom_tokenlist *` | Параметр исходного C-объявления. |
| `value` | `struct dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_tokenlist_remove ( struct dom_tokenlist * list , struct dom_string * value )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_tokenlist_remove(list := input_list; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d5388a42dd20bc23"></a>
## `dom_tokenlist_set_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `struct dom_tokenlist *` | Параметр исходного C-объявления. |
| `value` | `struct dom_string *` | Параметр исходного C-объявления. |

```c
dom_exception dom_tokenlist_set_value ( struct dom_tokenlist * list , struct dom_string * value )
```

**Native result:** `dom_exception`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_tokenlist_set_value(list := input_list; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14d39661644dd59e"></a>
## `dom_tokenlist_unref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `struct dom_tokenlist *` | Параметр исходного C-объявления. |

```c
void dom_tokenlist_unref ( struct dom_tokenlist * list )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_tokenlist_unref(list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_76fc9df448c63c6b"></a>
## `dom_xml_parser_completed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `dom_xml_parser *` | instance анализатора XML для уведомления |

```c
dom_xml_error dom_xml_parser_completed ( dom_xml_parser * parser )
```

Сообщите parser, что поток данных пуст.

**Результат:** DOM_XML_OK об успехе, DOM_XML_EXTERNAL_ERR | ошибка экспата при сбое

Это заставит все оставшиеся данные пройти через parser.

**Форма вызова:**

```lm2
document\dom\libdom\dom_xml_parser_completed(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat_xmlparser.c:598](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L598) · [xmlparser.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L31) · [xmlparser.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L32)


<a id="method-capi_0540ac296697a9b0"></a>
## `dom_xml_parser_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `const char *` | Исходная кодировка или NULL |
| `int_enc` | `const char *` | Желаемая кодировка buffer документа (UTF-8  или UTF-16) |
| `msg` | `dom_msg` | function информационного сообщения |
| `mctx` | `void *` | pointer на личные данные клиента |
| `document` | `dom_document * *` | Документ DOM |

```c
dom_xml_parser * dom_xml_parser_create ( const char * enc , const char * int_enc , dom_msg msg , void * mctx , dom_document * * document )
```

Создайте instance parser XML.

**Результат:** pointer на instance или NULL при исчерпании memory.

int_enc игнорируется, поскольку он сделан из пчел.

**Форма вызова:**

```lm2
document\dom\libdom\dom_xml_parser_create(enc := input_enc; int_enc := input_int_enc; msg := input_msg; mctx := input_mctx; document := input_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat_xmlparser.c:466](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L466) · [xmlparser.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L20) · [xmlparser.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L21)


<a id="method-capi_0b769c88be061e49"></a>
## `dom_xml_parser_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `dom_xml_parser *` | instance parser, который нужно уничтожить |

```c
void dom_xml_parser_destroy ( dom_xml_parser * parser )
```

Уничтожить instance parser XML.

**Native result:** `void`.

**Форма вызова:**

```lm2
document\dom\libdom\dom_xml_parser_destroy(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat_xmlparser.c:560](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L560) · [xmlparser.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L24) · [xmlparser.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L25)


<a id="method-capi_44c49a2d77b62056"></a>
## `dom_xml_parser_parse_chunk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `dom_xml_parser *` | instance анализатора XML, используемый для анализа. |
| `data` | `uint8_t *` | pointer на фрагмент данных |
| `len` | `size_t` | Длина фрагмента данных в byte |

```c
dom_xml_error dom_xml_parser_parse_chunk ( dom_xml_parser * parser , uint8_t * data , size_t len )
```

Разобрать фрагмент данных

**Результат:** DOM_XML_OK об успехе, DOM_XML_EXTERNAL_ERR | ошибка экспата при сбое

**Форма вызова:**

```lm2
document\dom\libdom\dom_xml_parser_parse_chunk(parser := input_parser; data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat_xmlparser.c:575](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L575) · [xmlparser.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L27) · [xmlparser.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L28)


<a id="method-capi_8a40613bca4daeaf"></a>
## `libdom_treewalk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mask` | `enum dom_walk_enable` | [in] mask стадий, для которых необходимо включить callback. |
| `cb` | `dom_walk_cb` | [in] callback клиента. |
| `root` | `dom_node *` | [in] Узел, с которого нужно начать прогулку. |
| `pw` | `void *` | [in] Личные данные клиента. |

```c
dom_exception libdom_treewalk ( enum dom_walk_enable mask , dom_walk_cb cb , dom_node * root , void * pw )
```

Пройдите по поддереву DOM.

экспортированный интерфейс описан в include/dom/walk.h

**Результат:** false для досрочного прекращения ходьбы, в противном случае — true.

**Форма вызова:**

```lm2
document\dom\libdom\libdom_treewalk(mask := input_mask; cb := input_cb; root := input_root; pw := input_pw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [walk.c:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/utils/walk.c#L49) · [walk.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/walk.h#L50) · [walk.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/walk.h#L59)
