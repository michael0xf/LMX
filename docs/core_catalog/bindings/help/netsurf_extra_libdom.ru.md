# netsurf_extra:libdom — справка по методам

Закреплённая версия исходников: `0.4.2`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_0dbb77b8862760f5"></a>
## `dom__html_select_element_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `select` | `@dom_html_select_element` | — |
| `ele` | `@struct_dom_html_element` | — |
| `before` | `@struct_dom_html_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom__html_select_element_add ( dom_html_select_element * select , struct dom_html_element * ele , struct dom_html_element * before )
```

function

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom__html_select_element_add`](../document.lm2#L32753):**

```lm2
document\dom\libdom\dom__html_select_element_add(input_select input_ele input_before)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:636](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L636) · [html_select_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L75) · [html_select_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L76)


<a id="method-capi_30e61df7138c4ddc"></a>
## `dom__html_select_element_get_options`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | object элемента |
| `col` | `@@struct_dom_html_options_collection` | Возвращенный object коллекции |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom__html_select_element_get_options ( dom_html_select_element * ele , struct dom_html_options_collection * * col )
```

Коллекция элементов OPTION этого элемента

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom__html_select_element_get_options`](../document.lm2#L32738):**

```lm2
document\dom\libdom\dom__html_select_element_get_options(input_ele input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:476](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L476) · [html_select_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L43)


<a id="method-capi_26eda91c0dfe246a"></a>
## `dom_attr_get_bool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@dom_attr` | object атрибута |
| `value` | `@native_bool` | Возвращаемое значение |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_attr_get_bool ( dom_attr * a , bool * value )
```

Получите значение bool этого атрибута.

**Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является атрибутом bool.

**Форма вызова [`dom_attr_get_bool`](../document.lm2#L27576):**

```lm2
document\dom\libdom\dom_attr_get_bool(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.c:332](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L332) · [attr.h:142](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L142)


<a id="method-capi_3d8a68f74dfa1983"></a>
## `dom_attr_get_integer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@dom_attr` | object атрибута |
| `value` | `@uint32_t` | Возвращаемое значение |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_attr_get_integer ( dom_attr * a , uint32_t * value )
```

Получить integer значение этого атрибута

**Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является integer атрибутом.

**Форма вызова [`dom_attr_get_integer`](../document.lm2#L27590):**

```lm2
document\dom\libdom\dom_attr_get_integer(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.c:198](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L198) · [attr.h:138](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L138)


<a id="method-capi_e566f430eee3ffd6"></a>
## `dom_attr_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@struct_dom_attr` | — |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_attr_get_name ( struct dom_attr * attr , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_attr_get_name`](../document.lm2#L34679):**

```lm2
document\dom\libdom\dom_attr_get_name(input_attr input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c3e374991e68880"></a>
## `dom_attr_get_owner_element`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@struct_dom_attr` | — |
| `result` | `@@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_attr_get_owner_element ( struct dom_attr * attr , struct dom_element * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_attr_get_owner_element`](../document.lm2#L34698):**

```lm2
document\dom\libdom\dom_attr_get_owner_element(input_attr input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L86) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_95c13a912ab02a0f"></a>
## `dom_attr_get_schema_type_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@struct_dom_attr` | — |
| `result` | `@@struct_dom_type_info` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_attr_get_schema_type_info ( struct dom_attr * attr , struct dom_type_info * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_attr_get_schema_type_info`](../document.lm2#L34710):**

```lm2
document\dom\libdom\dom_attr_get_schema_type_info(input_attr input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3c5182171d499ee1"></a>
## `dom_attr_get_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@dom_attr` | object атрибута |
| `value` | `@ushort` | Возвращаемое значение |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_attr_get_short ( dom_attr * a , unsigned short * value )
```

Получить короткое значение этого атрибута

**Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является коротким атрибутом.

**Форма вызова [`dom_attr_get_short`](../document.lm2#L27604):**

```lm2
document\dom\libdom\dom_attr_get_short(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.c:265](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L265) · [attr.h:140](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L140)


<a id="method-capi_6862d2f09e1f662a"></a>
## `dom_attr_get_specified`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@struct_dom_attr` | — |
| `result` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_attr_get_specified ( struct dom_attr * attr , bool * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_attr_get_specified`](../document.lm2#L34661):**

```lm2
document\dom\libdom\dom_attr_get_specified(input_attr input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_122ba09db486eb7e"></a>
## `dom_attr_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@dom_attr` | Узел атрибута |

**Тип результата LMX:** `dom_attr_type`.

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

**Форма вызова [`dom_attr_get_type`](../document.lm2#L36446):**

```lm2
document\dom\libdom\dom_attr_get_type(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.c:187](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L187) · [attr.h:113](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L113) · [attr.h:137](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L137)


<a id="method-capi_db536aeacf2af203"></a>
## `dom_attr_get_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@struct_dom_attr` | — |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_attr_get_value ( struct dom_attr * attr , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_attr_get_value`](../document.lm2#L34685):**

```lm2
document\dom\libdom\dom_attr_get_value(input_attr input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_091c9d78e3d5f3a2"></a>
## `dom_attr_is_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@struct_dom_attr` | — |
| `result` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_attr_is_id ( struct dom_attr * attr , bool * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_attr_is_id`](../document.lm2#L34667):**

```lm2
document\dom\libdom\dom_attr_is_id(input_attr input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1845c03f8e4e9029"></a>
## `dom_attr_mark_readonly`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@dom_attr` | Атрибут |

```c
void dom_attr_mark_readonly ( dom_attr * a )
```

Сделать узел атрибута доступным только для чтения

Установите узел как атрибут только для чтения.

**Нативный результат:** `void`.

**Форма вызова [`dom_attr_mark_readonly`](../document.lm2#L36455):**

```lm2
document\dom\libdom\dom_attr_mark_readonly(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.c:399](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L399) · [attr.h:144](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L144) · [attr.h:145](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L145)


<a id="method-capi_9769bedb3c881030"></a>
## `dom_attr_set_bool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@dom_attr` | object атрибута |
| `value` | `native_bool` | Новое значение |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_attr_set_bool ( dom_attr * a , bool value )
```

Установите значение bool этого атрибута.

**Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является атрибутом bool, DOM_NO_MODIFICATION_ALLOWED_ERR, если ::a доступен только для чтения.

**Форма вызова [`dom_attr_set_bool`](../document.lm2#L27562):**

```lm2
document\dom\libdom\dom_attr_set_bool(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.c:351](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L351) · [attr.h:143](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L143)


<a id="method-capi_492120e30e7467f5"></a>
## `dom_attr_set_integer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@dom_attr` | object атрибута |
| `value` | `uint32_t` | Новое значение |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_attr_set_integer ( dom_attr * a , uint32_t value )
```

Установите integer значение этого атрибута

**Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является integer атрибутом, DOM_NO_MODIFICATION_ALLOWED_ERR, если ::a доступен только для чтения.

**Форма вызова [`dom_attr_set_integer`](../document.lm2#L27619):**

```lm2
document\dom\libdom\dom_attr_set_integer(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.c:217](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L217) · [attr.h:139](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L139)


<a id="method-capi_06a654ef9aee50c1"></a>
## `dom_attr_set_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@dom_attr` | object атрибута |
| `value` | `ushort` | Новое значение |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_attr_set_short ( dom_attr * a , unsigned short value )
```

Установите короткое значение этого атрибута

**Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является коротким атрибутом, DOM_NO_MODIFICATION_ALLOWED_ERR, если ::a доступен только для чтения.

**Форма вызова [`dom_attr_set_short`](../document.lm2#L27634):**

```lm2
document\dom\libdom\dom_attr_set_short(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.c:284](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L284) · [attr.h:141](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L141)


<a id="method-capi_c632eba367b2900d"></a>
## `dom_attr_set_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@struct_dom_attr` | — |
| `value` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_attr_set_value ( struct dom_attr * attr , dom_string * value )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_attr_set_value`](../document.lm2#L34649):**

```lm2
document\dom\libdom\dom_attr_set_value(input_attr input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [attr.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d6d073720039507"></a>
## `dom_characterdata_append_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cdata` | `@struct_dom_characterdata` | — |
| `data` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_characterdata_append_data ( struct dom_characterdata * cdata , dom_string * data )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_characterdata_append_data`](../document.lm2#L34722):**

```lm2
document\dom\libdom\dom_characterdata_append_data(input_cdata input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [characterdata.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_94f5e5c5ccb9a247"></a>
## `dom_characterdata_delete_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cdata` | `@struct_dom_characterdata` | — |
| `offset` | `uint32_t` | — |
| `count` | `uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_characterdata_delete_data ( struct dom_characterdata * cdata , uint32_t offset , uint32_t count )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_characterdata_delete_data`](../document.lm2#L34780):**

```lm2
document\dom\libdom\dom_characterdata_delete_data(input_cdata input_offset input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [characterdata.h:107](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0af4432eb7753e86"></a>
## `dom_characterdata_get_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cdata` | `@struct_dom_characterdata` | — |
| `data` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_characterdata_get_data ( struct dom_characterdata * cdata , dom_string * * data )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_characterdata_get_data`](../document.lm2#L34752):**

```lm2
document\dom\libdom\dom_characterdata_get_data(input_cdata input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [characterdata.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1194f2b573e84593"></a>
## `dom_characterdata_get_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cdata` | `@struct_dom_characterdata` | — |
| `length` | `@dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_characterdata_get_length ( struct dom_characterdata * cdata , dom_ulong * length )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_characterdata_get_length`](../document.lm2#L34740):**

```lm2
document\dom\libdom\dom_characterdata_get_length(input_cdata input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [characterdata.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d64ac7982c61ce89"></a>
## `dom_characterdata_insert_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cdata` | `@struct_dom_characterdata` | — |
| `offset` | `uint32_t` | — |
| `data` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_characterdata_insert_data ( struct dom_characterdata * cdata , uint32_t offset , dom_string * data )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_characterdata_insert_data`](../document.lm2#L34766):**

```lm2
document\dom\libdom\dom_characterdata_insert_data(input_cdata input_offset input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [characterdata.h:97](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f46d35ec78ba941"></a>
## `dom_characterdata_replace_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cdata` | `@struct_dom_characterdata` | — |
| `offset` | `uint32_t` | — |
| `count` | `uint32_t` | — |
| `data` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_characterdata_replace_data ( struct dom_characterdata * cdata , uint32_t offset , uint32_t count , dom_string * data )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_characterdata_replace_data`](../document.lm2#L34796):**

```lm2
document\dom\libdom\dom_characterdata_replace_data(input_cdata input_offset input_count input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [characterdata.h:118](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e0c709e54be2d98"></a>
## `dom_characterdata_set_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cdata` | `@struct_dom_characterdata` | — |
| `data` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_characterdata_set_data ( struct dom_characterdata * cdata , dom_string * data )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_characterdata_set_data`](../document.lm2#L34728):**

```lm2
document\dom\libdom\dom_characterdata_set_data(input_cdata input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [characterdata.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5678a36a5da6eeb7"></a>
## `dom_characterdata_substring_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cdata` | `@struct_dom_characterdata` | — |
| `offset` | `uint32_t` | — |
| `count` | `uint32_t` | — |
| `data` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_characterdata_substring_data ( struct dom_characterdata * cdata , uint32_t offset , uint32_t count , dom_string * * data )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_characterdata_substring_data`](../document.lm2#L34812):**

```lm2
document\dom\libdom\dom_characterdata_substring_data(input_cdata input_offset input_count input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [characterdata.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f653a5e9efb81b41"></a>
## `dom_document_adopt_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_adopt_node ( struct dom_document * doc , struct dom_node * node , struct dom_node * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_adopt_node`](../document.lm2#L35229):**

```lm2
document\dom\libdom\dom_document_adopt_node(input_doc input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:415](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L415) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_ddc4f6b345b30f69"></a>
## `dom_document_create_attribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `name` | `@dom_string` | — |
| `result` | `@@struct_dom_attr` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_create_attribute ( struct dom_document * doc , dom_string * name , struct dom_attr * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_create_attribute`](../document.lm2#L34946):**

```lm2
document\dom\libdom\dom_document_create_attribute(input_doc input_name input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:230](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L230) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_a2028d0e47ba53fb"></a>
## `dom_document_create_attribute_ns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `namespace` | `@dom_string` | — |
| `qname` | `@dom_string` | — |
| `result` | `@@struct_dom_attr` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_create_attribute_ns ( struct dom_document * doc , dom_string * namespace , dom_string * qname , struct dom_attr * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_create_attribute_ns`](../document.lm2#L34896):**

```lm2
document\dom\libdom\dom_document_create_attribute_ns(input_doc input_namespace input_qname input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:288](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L288) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_8bd5fdfe3b73597a"></a>
## `dom_document_create_cdata_section`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `data` | `@dom_string` | — |
| `result` | `@@struct_dom_cdata_section` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_create_cdata_section ( struct dom_document * doc , dom_string * data , struct dom_cdata_section * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_create_cdata_section`](../document.lm2#L34961):**

```lm2
document\dom\libdom\dom_document_create_cdata_section(input_doc input_data input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:205](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L205) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_98fc7a2ee51d86b5"></a>
## `dom_document_create_comment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `data` | `@dom_string` | — |
| `result` | `@@struct_dom_comment` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_create_comment ( struct dom_document * doc , dom_string * data , struct dom_comment * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_create_comment`](../document.lm2#L34976):**

```lm2
document\dom\libdom\dom_document_create_comment(input_doc input_data input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:194](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L194) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_9b60990a77d2353f"></a>
## `dom_document_create_document_fragment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `result` | `@@struct_dom_document_fragment` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_create_document_fragment ( struct dom_document * doc , struct dom_document_fragment * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_create_document_fragment`](../document.lm2#L35145):**

```lm2
document\dom\libdom\dom_document_create_document_fragment(input_doc input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:172](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L172) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_1851bbb85c0840cf"></a>
## `dom_document_create_element`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `tag_name` | `@dom_string` | — |
| `result` | `@@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_create_element ( struct dom_document * doc , dom_string * tag_name , struct dom_element * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_create_element`](../document.lm2#L35007):**

```lm2
document\dom\libdom\dom_document_create_element(input_doc input_tag_name input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:161](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L161) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_f247e4be0e7e1059"></a>
## `dom_document_create_element_ns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `namespace` | `@dom_string` | — |
| `qname` | `@dom_string` | — |
| `result` | `@@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_create_element_ns ( struct dom_document * doc , dom_string * namespace , dom_string * qname , struct dom_element * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_create_element_ns`](../document.lm2#L34914):**

```lm2
document\dom\libdom\dom_document_create_element_ns(input_doc input_namespace input_qname input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:275](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L275) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_4263f8b82ae56667"></a>
## `dom_document_create_entity_reference`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `name` | `@dom_string` | — |
| `result` | `@@struct_dom_entity_reference` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_create_entity_reference ( struct dom_document * doc , dom_string * name , struct dom_entity_reference * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_create_entity_reference`](../document.lm2#L35022):**

```lm2
document\dom\libdom\dom_document_create_entity_reference(input_doc input_name input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:241](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L241) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_2d6e868d2ac76a12"></a>
## `dom_document_create_processing_instruction`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `target` | `@dom_string` | — |
| `data` | `@dom_string` | — |
| `result` | `@@struct_dom_processing_instruction` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_create_processing_instruction ( struct dom_document * doc , dom_string * target , dom_string * data , struct dom_processing_instruction * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_create_processing_instruction`](../document.lm2#L34879):**

```lm2
document\dom\libdom\dom_document_create_processing_instruction(input_doc input_target input_data input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:216](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L216) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_71d1970be4014ea5"></a>
## `dom_document_create_text_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `data` | `@dom_string` | — |
| `result` | `@@struct_dom_text` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_create_text_node ( struct dom_document * doc , dom_string * data , struct dom_text * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_create_text_node`](../document.lm2#L35052):**

```lm2
document\dom\libdom\dom_document_create_text_node(input_doc input_data input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:183](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L183) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_0fada98327dd9abe"></a>
## `dom_document_get_doctype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `result` | `@@struct_dom_document_type` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_get_doctype ( struct dom_document * doc , struct dom_document_type * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_get_doctype`](../document.lm2#L35158):**

```lm2
document\dom\libdom\dom_document_get_doctype(input_doc input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:133](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L133) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_1bf897f0e0832027"></a>
## `dom_document_get_document_element`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `result` | `@@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_get_document_element ( struct dom_document * doc , struct dom_element * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_get_document_element`](../document.lm2#L35172):**

```lm2
document\dom\libdom\dom_document_get_document_element(input_doc input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:151](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L151) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_c9ee7995830edae0"></a>
## `dom_document_get_dom_config`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `result` | `@@struct_dom_configuration` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_get_dom_config ( struct dom_document * doc , struct dom_configuration * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_get_dom_config`](../document.lm2#L35132):**

```lm2
document\dom\libdom\dom_document_get_dom_config(input_doc input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:424](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L424) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_c598ba829fec7a78"></a>
## `dom_document_get_element_by_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `id` | `@dom_string` | — |
| `result` | `@@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_get_element_by_id ( struct dom_document * doc , dom_string * id , struct dom_element * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_get_element_by_id`](../document.lm2#L34992):**

```lm2
document\dom\libdom\dom_document_get_element_by_id(input_doc input_id input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:312](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L312) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_3678ac13be0273d7"></a>
## `dom_document_get_elements_by_tag_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `tagname` | `@dom_string` | — |
| `result` | `@@struct_dom_nodelist` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_get_elements_by_tag_name ( struct dom_document * doc , dom_string * tagname , struct dom_nodelist * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_get_elements_by_tag_name`](../document.lm2#L35037):**

```lm2
document\dom\libdom\dom_document_get_elements_by_tag_name(input_doc input_tagname input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:253](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L253) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_1b33e7599c79e20e"></a>
## `dom_document_get_elements_by_tag_name_ns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `namespace` | `@dom_string` | — |
| `localname` | `@dom_string` | — |
| `result` | `@@struct_dom_nodelist` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_get_elements_by_tag_name_ns ( struct dom_document * doc , dom_string * namespace , dom_string * localname , struct dom_nodelist * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_get_elements_by_tag_name_ns`](../document.lm2#L34931):**

```lm2
document\dom\libdom\dom_document_get_elements_by_tag_name_ns(input_doc input_namespace input_localname input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L300) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_cae7e7e37a15303e"></a>
## `dom_document_get_implementation`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `result` | `@@dom_implementation` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_get_implementation ( struct dom_document * doc , dom_implementation * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_get_implementation`](../document.lm2#L35085):**

```lm2
document\dom\libdom\dom_document_get_implementation(input_doc input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:142](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L142) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_6e4bf9ae39c65aa6"></a>
## `dom_document_get_input_encoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_get_input_encoding ( struct dom_document * doc , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_get_input_encoding`](../document.lm2#L35098):**

```lm2
document\dom\libdom\dom_document_get_input_encoding(input_doc input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:323](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L323) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_a1ebfcbe4a5ad8a3"></a>
## `dom_document_get_quirks_mode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `result` | `@dom_document_quirks_mode` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_get_quirks_mode ( dom_document * doc , dom_document_quirks_mode * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_get_quirks_mode`](../document.lm2#L27660):**

```lm2
document\dom\libdom\dom_document_get_quirks_mode(input_doc input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:453](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L453) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_6efa0295ddc79b0e"></a>
## `dom_document_get_strict_error_checking`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `result` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_get_strict_error_checking ( struct dom_document * doc , bool * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_get_strict_error_checking`](../document.lm2#L35065):**

```lm2
document\dom\libdom\dom_document_get_strict_error_checking(input_doc input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:377](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L377) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_255d1a837001c499"></a>
## `dom_document_get_uri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_get_uri ( struct dom_document * doc , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_get_uri`](../document.lm2#L35105):**

```lm2
document\dom\libdom\dom_document_get_uri(input_doc input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:397](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L397) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_b67da83fdb406b51"></a>
## `dom_document_get_xml_encoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_get_xml_encoding ( struct dom_document * doc , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_get_xml_encoding`](../document.lm2#L35112):**

```lm2
document\dom\libdom\dom_document_get_xml_encoding(input_doc input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:332](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L332) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_b8400e25db2c1d57"></a>
## `dom_document_get_xml_standalone`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `result` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_get_xml_standalone ( struct dom_document * doc , bool * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_get_xml_standalone`](../document.lm2#L35072):**

```lm2
document\dom\libdom\dom_document_get_xml_standalone(input_doc input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:341](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L341) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_67077679e279ca23"></a>
## `dom_document_get_xml_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_get_xml_version ( struct dom_document * doc , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_get_xml_version`](../document.lm2#L35119):**

```lm2
document\dom\libdom\dom_document_get_xml_version(input_doc input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:359](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L359) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_7204e295937a1fcf"></a>
## `dom_document_import_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `deep` | `native_bool` | — |
| `result` | `@@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_import_node ( struct dom_document * doc , struct dom_node * node , bool deep , struct dom_node * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_import_node`](../document.lm2#L35191):**

```lm2
document\dom\libdom\dom_document_import_node(input_doc input_node input_deep input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:265](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L265) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_ebbf5e7047cfd6d0"></a>
## `dom_document_normalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_normalize ( struct dom_document * doc )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_normalize`](../document.lm2#L36771):**

```lm2
document\dom\libdom\dom_document_normalize(input_doc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:433](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L433) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_b157ca2889c79eee"></a>
## `dom_document_rename_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `namespace` | `@dom_string` | — |
| `qname` | `@dom_string` | — |
| `result` | `@@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_rename_node ( struct dom_document * doc , struct dom_node * node , dom_string * namespace , dom_string * qname , struct dom_node * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_rename_node`](../document.lm2#L35212):**

```lm2
document\dom\libdom\dom_document_rename_node(input_doc input_node input_namespace input_qname input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:440](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L440) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_d9925e1343040494"></a>
## `dom_document_set_quirks_mode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `quirks` | `dom_document_quirks_mode` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_set_quirks_mode ( dom_document * doc , dom_document_quirks_mode quirks )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_set_quirks_mode`](../document.lm2#L27647):**

```lm2
document\dom\libdom\dom_document_set_quirks_mode(input_doc input_quirks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:462](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L462) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_e118e5a4d721a82e"></a>
## `dom_document_set_strict_error_checking`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `strict` | `native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_set_strict_error_checking ( struct dom_document * doc , bool strict )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_set_strict_error_checking`](../document.lm2#L34837):**

```lm2
document\dom\libdom\dom_document_set_strict_error_checking(input_doc input_strict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:387](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L387) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_d4ea939e7bf0e3f1"></a>
## `dom_document_set_uri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `uri` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_set_uri ( struct dom_document * doc , dom_string * uri )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_set_uri`](../document.lm2#L34850):**

```lm2
document\dom\libdom\dom_document_set_uri(input_doc input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:406](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L406) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_a3d47652c366015f"></a>
## `dom_document_set_xml_standalone`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `standalone` | `native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_set_xml_standalone ( struct dom_document * doc , bool standalone )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_set_xml_standalone`](../document.lm2#L34825):**

```lm2
document\dom\libdom\dom_document_set_xml_standalone(input_doc input_standalone)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:350](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L350) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_2a7ceae207b74be8"></a>
## `dom_document_set_xml_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |
| `version` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_set_xml_version ( struct dom_document * doc , dom_string * version )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_set_xml_version`](../document.lm2#L34862):**

```lm2
document\dom\libdom\dom_document_set_xml_version(input_doc input_version)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document.h:368](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L368) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_2cc7b6e4246aa76e"></a>
## `dom_document_type_get_entities`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc_type` | `@struct_dom_document_type` | — |
| `result` | `@@struct_dom_namednodemap` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_type_get_entities ( struct dom_document_type * doc_type , struct dom_namednodemap * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_type_get_entities`](../document.lm2#L35271):**

```lm2
document\dom\libdom\dom_document_type_get_entities(input_doc_type input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document_type.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ed9678d10db7a547"></a>
## `dom_document_type_get_internal_subset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc_type` | `@struct_dom_document_type` | — |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_type_get_internal_subset ( struct dom_document_type * doc_type , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_type_get_internal_subset`](../document.lm2#L35241):**

```lm2
document\dom\libdom\dom_document_type_get_internal_subset(input_doc_type input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document_type.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e3dc42a6f6df72fa"></a>
## `dom_document_type_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc_type` | `@struct_dom_document_type` | — |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_type_get_name ( struct dom_document_type * doc_type , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_type_get_name`](../document.lm2#L35247):**

```lm2
document\dom\libdom\dom_document_type_get_name(input_doc_type input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document_type.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a73cc3ddfe24f92d"></a>
## `dom_document_type_get_notations`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc_type` | `@struct_dom_document_type` | — |
| `result` | `@@struct_dom_namednodemap` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_type_get_notations ( struct dom_document_type * doc_type , struct dom_namednodemap * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_type_get_notations`](../document.lm2#L35277):**

```lm2
document\dom\libdom\dom_document_type_get_notations(input_doc_type input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document_type.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5833d6487a7f1125"></a>
## `dom_document_type_get_public_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc_type` | `@struct_dom_document_type` | — |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_type_get_public_id ( struct dom_document_type * doc_type , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_type_get_public_id`](../document.lm2#L35253):**

```lm2
document\dom\libdom\dom_document_type_get_public_id(input_doc_type input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document_type.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ee51f25d9647870c"></a>
## `dom_document_type_get_system_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc_type` | `@struct_dom_document_type` | — |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_document_type_get_system_id ( struct dom_document_type * doc_type , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_document_type_get_system_id`](../document.lm2#L35259):**

```lm2
document\dom\libdom\dom_document_type_get_system_id(input_doc_type input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [document_type.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63b27f49a256f409"></a>
## `dom_element_get_attribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `name` | `@dom_string` | — |
| `value` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_get_attribute ( struct dom_element * element , dom_string * name , dom_string * * value )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_get_attribute`](../document.lm2#L35466):**

```lm2
document\dom\libdom\dom_element_get_attribute(input_element input_name input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L110) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_506af204a507df65"></a>
## `dom_element_get_attribute_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `name` | `@dom_string` | — |
| `result` | `@@struct_dom_attr` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_get_attribute_node ( struct dom_element * element , dom_string * name , struct dom_attr * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_get_attribute_node`](../document.lm2#L35481):**

```lm2
document\dom\libdom\dom_element_get_attribute_node(input_element input_name input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:139](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L139) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_a779cd9203e83f6d"></a>
## `dom_element_get_attribute_node_ns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `namespace` | `@dom_string` | — |
| `localname` | `@dom_string` | — |
| `result` | `@@struct_dom_attr` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_get_attribute_node_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , struct dom_attr * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_get_attribute_node_ns`](../document.lm2#L35419):**

```lm2
document\dom\libdom\dom_element_get_attribute_node_ns(input_element input_namespace input_localname input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:224](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L224) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_bb9371a2e72ae775"></a>
## `dom_element_get_attribute_ns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `namespace` | `@dom_string` | — |
| `localname` | `@dom_string` | — |
| `value` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_get_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , dom_string * * value )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_get_attribute_ns`](../document.lm2#L35402):**

```lm2
document\dom\libdom\dom_element_get_attribute_ns(input_element input_namespace input_localname input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:186](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L186) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_97674c07cd1f7721"></a>
## `dom_element_get_classes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `classes` | `@@@lwc_string` | — |
| `n_classes` | `@uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_get_classes ( struct dom_element * element , lwc_string * * * classes , uint32_t * n_classes )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_get_classes`](../document.lm2#L35539):**

```lm2
document\dom\libdom\dom_element_get_classes(input_element input_classes input_n_classes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:327](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L327) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_e7d4e7f1bedd051d"></a>
## `dom_element_get_elements_by_tag_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `name` | `@dom_string` | — |
| `result` | `@@struct_dom_nodelist` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_get_elements_by_tag_name ( struct dom_element * element , dom_string * name , struct dom_nodelist * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_get_elements_by_tag_name`](../document.lm2#L35496):**

```lm2
document\dom\libdom\dom_element_get_elements_by_tag_name(input_element input_name input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:174](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L174) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_178471c2c100863d"></a>
## `dom_element_get_elements_by_tag_name_ns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `namespace` | `@dom_string` | — |
| `localname` | `@dom_string` | — |
| `result` | `@@struct_dom_nodelist` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_get_elements_by_tag_name_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , struct dom_nodelist * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_get_elements_by_tag_name_ns`](../document.lm2#L35436):**

```lm2
document\dom\libdom\dom_element_get_elements_by_tag_name_ns(input_element input_namespace input_localname input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:249](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L249) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_55fff20364cef41d"></a>
## `dom_element_get_schema_type_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `result` | `@@struct_dom_type_info` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_get_schema_type_info ( struct dom_element * element , struct dom_type_info * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_get_schema_type_info`](../document.lm2#L35552):**

```lm2
document\dom\libdom\dom_element_get_schema_type_info(input_element input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:282](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L282) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_f891be09c8fdb3a9"></a>
## `dom_element_get_tag_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `name` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_get_tag_name ( struct dom_element * element , dom_string * * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_get_tag_name`](../document.lm2#L35524):**

```lm2
document\dom\libdom\dom_element_get_tag_name(input_element input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L101) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_1e133bc47d52fd59"></a>
## `dom_element_has_attribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `name` | `@dom_string` | — |
| `result` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_has_attribute ( struct dom_element * element , dom_string * name , bool * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_has_attribute`](../document.lm2#L35451):**

```lm2
document\dom\libdom\dom_element_has_attribute(input_element input_name input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:261](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L261) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_2a1592bf093689cb"></a>
## `dom_element_has_attribute_ns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `namespace` | `@dom_string` | — |
| `localname` | `@dom_string` | — |
| `result` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_has_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , bool * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_has_attribute_ns`](../document.lm2#L35385):**

```lm2
document\dom\libdom\dom_element_has_attribute_ns(input_element input_namespace input_localname input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:271](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L271) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_d6bc549fae862c4b"></a>
## `dom_element_has_class`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `name` | `@lwc_string` | — |
| `match` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_has_class ( struct dom_element * element , lwc_string * name , bool * match )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_has_class`](../document.lm2#L35511):**

```lm2
document\dom\libdom\dom_element_has_class(input_element input_name input_match)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:338](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L338) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_fab0ecfb28b3dca3"></a>
## `dom_element_named_ancestor_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_element` | Элемент, который следует учитывать |
| `name` | `@lwc_string` | Имя узла для поиска |
| `ancestor` | `@@dom_element` | pointer на место получения узла. |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_element_named_ancestor_node ( dom_element * element , lwc_string * name , dom_element * * ancestor )
```

function для реализации некоторых callback выбора libcss. Обратите внимание, что они не принимают ссылку на возвращаемый элемент, поэтому они называются UNSAFE, если вам требуется, чтобы возвращаемый элемент продолжал существовать после следующего раза, когда DOM получит возможность измениться.

Получить именованный родительский узел

Вызывающая сторона несет ответственность за отмену возврата возвращаемого узла.

**Результат:** DOM_NO_ERR.

**Форма вызова [`dom_element_named_ancestor_node`](../document.lm2#L27678):**

```lm2
document\dom\libdom\dom_element_named_ancestor_node(input_element input_name input_ancestor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.c:1232](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/element.c#L1232) · [element.h:349](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L349) · [element.h:353](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L353)


<a id="method-capi_777111b93bb54270"></a>
## `dom_element_named_parent_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_element` | Элемент, который следует учитывать |
| `name` | `@lwc_string` | Имя узла для поиска |
| `parent` | `@@dom_element` | pointer на местоположение для получения pointer узла |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_element_named_parent_node ( dom_element * element , lwc_string * name , dom_element * * parent )
```

Получить именованный родительский узел

Вызывающая сторона несет ответственность за отмену возврата возвращаемого узла.

**Результат:** DOM_NO_ERR.

**Форма вызова [`dom_element_named_parent_node`](../document.lm2#L27693):**

```lm2
document\dom\libdom\dom_element_named_parent_node(input_element input_name input_parent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.c:1264](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/element.c#L1264) · [element.h:355](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L355)


<a id="method-capi_33c5b23bb0129325"></a>
## `dom_element_parent_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_element` | Элемент, который следует учитывать |
| `parent` | `@@dom_element` | pointer на местоположение для получения pointer узла |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_element_parent_node ( dom_element * element , dom_element * * parent )
```

Получить именованный родительский узел

Вызывающая сторона несет ответственность за отмену возврата возвращаемого узла.

**Результат:** DOM_NO_ERR.

**Форма вызова [`dom_element_parent_node`](../document.lm2#L27707):**

```lm2
document\dom\libdom\dom_element_parent_node(input_element input_parent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.c:1296](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/element.c#L1296) · [element.h:357](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L357)


<a id="method-capi_7ad16409dcfd34ee"></a>
## `dom_element_remove_attribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `name` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_remove_attribute ( struct dom_element * element , dom_string * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_remove_attribute`](../document.lm2#L35290):**

```lm2
document\dom\libdom\dom_element_remove_attribute(input_element input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:130](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L130) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_77a855e42aa6513a"></a>
## `dom_element_remove_attribute_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `attr` | `@struct_dom_attr` | — |
| `result` | `@@struct_dom_attr` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_remove_attribute_node ( struct dom_element * element , struct dom_attr * attr , struct dom_attr * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_remove_attribute_node`](../document.lm2#L35582):**

```lm2
document\dom\libdom\dom_element_remove_attribute_node(input_element input_attr input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:161](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L161) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_4610e6cd31d21006"></a>
## `dom_element_remove_attribute_ns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `namespace` | `@dom_string` | — |
| `localname` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_remove_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_remove_attribute_ns`](../document.lm2#L35334):**

```lm2
document\dom\libdom\dom_element_remove_attribute_ns(input_element input_namespace input_localname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:211](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L211) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_0d065530cba1f768"></a>
## `dom_element_set_attribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `name` | `@dom_string` | — |
| `value` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_set_attribute ( struct dom_element * element , dom_string * name , dom_string * value )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_set_attribute`](../document.lm2#L35320):**

```lm2
document\dom\libdom\dom_element_set_attribute(input_element input_name input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L120) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_b4802ee0d0c1a0a1"></a>
## `dom_element_set_attribute_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `attr` | `@struct_dom_attr` | — |
| `result` | `@@struct_dom_attr` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_set_attribute_node ( struct dom_element * element , struct dom_attr * attr , struct dom_attr * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_set_attribute_node`](../document.lm2#L35590):**

```lm2
document\dom\libdom\dom_element_set_attribute_node(input_element input_attr input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L150) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_d754cc492c3e88c7"></a>
## `dom_element_set_attribute_node_ns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `attr` | `@struct_dom_attr` | — |
| `result` | `@@struct_dom_attr` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_set_attribute_node_ns ( struct dom_element * element , struct dom_attr * attr , struct dom_attr * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_set_attribute_node_ns`](../document.lm2#L35598):**

```lm2
document\dom\libdom\dom_element_set_attribute_node_ns(input_element input_attr input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:237](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L237) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_d1b23f59e8844280"></a>
## `dom_element_set_attribute_ns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `namespace` | `@dom_string` | — |
| `qname` | `@dom_string` | — |
| `value` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_set_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * qname , dom_string * value )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_set_attribute_ns`](../document.lm2#L35368):**

```lm2
document\dom\libdom\dom_element_set_attribute_ns(input_element input_namespace input_qname input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:198](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L198) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_85765c2336835ef0"></a>
## `dom_element_set_id_attribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `name` | `@dom_string` | — |
| `is_id` | `native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_set_id_attribute ( struct dom_element * element , dom_string * name , bool is_id )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_set_id_attribute`](../document.lm2#L35305):**

```lm2
document\dom\libdom\dom_element_set_id_attribute(input_element input_name input_is_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:292](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L292) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_be09fde8d9fc661d"></a>
## `dom_element_set_id_attribute_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `id_attr` | `@struct_dom_attr` | — |
| `is_id` | `native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_set_id_attribute_node ( struct dom_element * element , struct dom_attr * id_attr , bool is_id )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_set_id_attribute_node`](../document.lm2#L35567):**

```lm2
document\dom\libdom\dom_element_set_id_attribute_node(input_element input_id_attr input_is_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:315](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L315) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_31ec81eed244b2f3"></a>
## `dom_element_set_id_attribute_ns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `namespace` | `@dom_string` | — |
| `localname` | `@dom_string` | — |
| `is_id` | `native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_element_set_id_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , bool is_id )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_element_set_id_attribute_ns`](../document.lm2#L35351):**

```lm2
document\dom\libdom\dom_element_set_id_attribute_ns(input_element input_namespace input_localname input_is_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [element.h:303](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L303) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_536dc7fd13111ce2"></a>
## `dom_event_listener_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handler` | `handle_event` | function событий |
| `pw` | `@` | Частные данные |
| `listener` | `@@dom_event_listener` | Возвращенный EventListener |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_event_listener_create ( handle_event handler , void * pw , dom_event_listener * * listener )
```

Создать EventListener.

**Результат:** DOM_NO_ERR в случае успеха, DOM_NO_MEM_ERR в случае исчерпания memory.

**Форма вызова [`dom_event_listener_create`](../document.lm2#L27498):**

```lm2
document\dom\libdom\dom_event_listener_create(input_handler input_pw input_listener)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [event_listener.c:13](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/events/event_listener.c#L13) · [event_listener.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_listener.h#L20)


<a id="method-capi_c9fc7253b6267b89"></a>
## `dom_event_listener_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `listener` | `@dom_event_listener` | object EventListener |

```c
void dom_event_listener_ref ( dom_event_listener * listener )
```

Заявить новую ссылку на object прослушивателя

**Нативный результат:** `void`.

**Форма вызова [`dom_event_listener_ref`](../document.lm2#L36465):**

```lm2
document\dom\libdom\dom_event_listener_ref(input_listener)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [event_listener.c:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/events/event_listener.c#L38) · [event_listener.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_listener.h#L23)


<a id="method-capi_37f3be83ffb6c985"></a>
## `dom_event_listener_unref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `listener` | `@dom_event_listener` | object EventListener |

```c
void dom_event_listener_unref ( dom_event_listener * listener )
```

Освободите ссылку на object прослушивателя

**Нативный результат:** `void`.

**Форма вызова [`dom_event_listener_unref`](../document.lm2#L36471):**

```lm2
document\dom\libdom\dom_event_listener_unref(input_listener)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [event_listener.c:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/events/event_listener.c#L48) · [event_listener.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_listener.h#L24)


<a id="method-capi_cd975816a48092a8"></a>
## `dom_event_target_add_event_listener`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `et` | `@dom_event_target` | — |
| `type` | `@dom_string` | — |
| `listener` | `@struct_dom_event_listener` | — |
| `capture` | `native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_event_target_add_event_listener ( dom_event_target * et , dom_string * type , struct dom_event_listener * listener , bool capture )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_event_target_add_event_listener`](../document.lm2#L27750):**

```lm2
document\dom\libdom\dom_event_target_add_event_listener(input_et input_type input_listener input_capture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [event_target.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e055b1cdb3d84e96"></a>
## `dom_event_target_add_event_listener_ns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `et` | `@dom_event_target` | — |
| `namespace` | `@dom_string` | — |
| `type` | `@dom_string` | — |
| `listener` | `@struct_dom_event_listener` | — |
| `capture` | `native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_event_target_add_event_listener_ns ( dom_event_target * et , dom_string * namespace , dom_string * type , struct dom_event_listener * listener , bool capture )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_event_target_add_event_listener_ns`](../document.lm2#L27725):**

```lm2
document\dom\libdom\dom_event_target_add_event_listener_ns(input_et input_namespace input_type input_listener input_capture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [event_target.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96ff3a9d04ae7e04"></a>
## `dom_event_target_dispatch_event`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `et` | `@dom_event_target` | — |
| `evt` | `@struct_dom_event` | — |
| `success` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_event_target_dispatch_event ( dom_event_target * et , struct dom_event * evt , bool * success )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_event_target_dispatch_event`](../document.lm2#L27772):**

```lm2
document\dom\libdom\dom_event_target_dispatch_event(input_et input_evt input_success)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [event_target.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_292c257040ea58cb"></a>
## `dom_event_target_remove_event_listener`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `et` | `@dom_event_target` | — |
| `type` | `@dom_string` | — |
| `listener` | `@struct_dom_event_listener` | — |
| `capture` | `native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_event_target_remove_event_listener ( dom_event_target * et , dom_string * type , struct dom_event_listener * listener , bool capture )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_event_target_remove_event_listener`](../document.lm2#L27758):**

```lm2
document\dom\libdom\dom_event_target_remove_event_listener(input_et input_type input_listener input_capture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [event_target.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34c6d13115e62a69"></a>
## `dom_event_target_remove_event_listener_ns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `et` | `@dom_event_target` | — |
| `namespace` | `@dom_string` | — |
| `type` | `@dom_string` | — |
| `listener` | `@struct_dom_event_listener` | — |
| `capture` | `native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_event_target_remove_event_listener_ns ( dom_event_target * et , dom_string * namespace , dom_string * type , struct dom_event_listener * listener , bool capture )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_event_target_remove_event_listener_ns`](../document.lm2#L27734):**

```lm2
document\dom\libdom\dom_event_target_remove_event_listener_ns(input_et input_namespace input_type input_listener input_capture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [event_target.h:96](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_899d4ab586609ca0"></a>
## `dom_html_anchor_element_blur`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_anchor_element` | object формы |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_blur ( dom_html_anchor_element * ele )
```

Размытие этого элемента управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_anchor_element_blur`](../document.lm2#L36483):**

```lm2
document\dom\libdom\dom_html_anchor_element_blur(input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.c:215](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_anchor_element.c#L215) · [html_anchor_element.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L91)


<a id="method-capi_747f18fe5a8e37c3"></a>
## `dom_html_anchor_element_focus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_anchor_element` | object формы |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_focus ( dom_html_anchor_element * ele )
```

Сосредоточьте этот элемент управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_anchor_element_focus`](../document.lm2#L36490):**

```lm2
document\dom\libdom\dom_html_anchor_element_focus(input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.c:235](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_anchor_element.c#L235) · [html_anchor_element.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L92)


<a id="method-capi_4c45c5ffdbfbd5c3"></a>
## `dom_html_anchor_element_get_access_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `access_key` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_get_access_key ( dom_html_anchor_element * anchor , dom_string * * access_key )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_get_access_key`](../document.lm2#L27918):**

```lm2
document\dom\libdom\dom_html_anchor_element_get_access_key(input_anchor input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4f1462c341834bd"></a>
## `dom_html_anchor_element_get_charset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `charset` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_get_charset ( dom_html_anchor_element * anchor , dom_string * * charset )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_get_charset`](../document.lm2#L27929):**

```lm2
document\dom\libdom\dom_html_anchor_element_get_charset(input_anchor input_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_355d77c67ba554e9"></a>
## `dom_html_anchor_element_get_coords`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `coords` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_get_coords ( dom_html_anchor_element * anchor , dom_string * * coords )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_get_coords`](../document.lm2#L27940):**

```lm2
document\dom\libdom\dom_html_anchor_element_get_coords(input_anchor input_coords)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5459aca86bea2ad"></a>
## `dom_html_anchor_element_get_href`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `href` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_get_href ( dom_html_anchor_element * anchor , dom_string * * href )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_get_href`](../document.lm2#L27951):**

```lm2
document\dom\libdom\dom_html_anchor_element_get_href(input_anchor input_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8fb38519187c830"></a>
## `dom_html_anchor_element_get_hreflang`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `hreflang` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_get_hreflang ( dom_html_anchor_element * anchor , dom_string * * hreflang )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_get_hreflang`](../document.lm2#L27962):**

```lm2
document\dom\libdom\dom_html_anchor_element_get_hreflang(input_anchor input_hreflang)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f9d651d32e5c2ff3"></a>
## `dom_html_anchor_element_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `name` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_get_name ( dom_html_anchor_element * anchor , dom_string * * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_get_name`](../document.lm2#L27973):**

```lm2
document\dom\libdom\dom_html_anchor_element_get_name(input_anchor input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1a2c6b1c8d41201"></a>
## `dom_html_anchor_element_get_rel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `rel` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_get_rel ( dom_html_anchor_element * anchor , dom_string * * rel )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_get_rel`](../document.lm2#L27984):**

```lm2
document\dom\libdom\dom_html_anchor_element_get_rel(input_anchor input_rel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa9f4a74b0488dd0"></a>
## `dom_html_anchor_element_get_rev`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `rev` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_get_rev ( dom_html_anchor_element * anchor , dom_string * * rev )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_get_rev`](../document.lm2#L27995):**

```lm2
document\dom\libdom\dom_html_anchor_element_get_rev(input_anchor input_rev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b89147f3a5392be"></a>
## `dom_html_anchor_element_get_shape`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `shape` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_get_shape ( dom_html_anchor_element * anchor , dom_string * * shape )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_get_shape`](../document.lm2#L28006):**

```lm2
document\dom\libdom\dom_html_anchor_element_get_shape(input_anchor input_shape)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:67](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0eb7a4ce7d8640eb"></a>
## `dom_html_anchor_element_get_tab_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `tab_index` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_get_tab_index ( dom_html_anchor_element * anchor , int32_t * tab_index )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_get_tab_index`](../document.lm2#L27906):**

```lm2
document\dom\libdom\dom_html_anchor_element_get_tab_index(input_anchor input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:85](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd0115015592ee57"></a>
## `dom_html_anchor_element_get_target`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `target` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_get_target ( dom_html_anchor_element * anchor , dom_string * * target )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_get_target`](../document.lm2#L28017):**

```lm2
document\dom\libdom\dom_html_anchor_element_get_target(input_anchor input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b2bc7b3ae7efa669"></a>
## `dom_html_anchor_element_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `type` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_get_type ( dom_html_anchor_element * anchor , dom_string * * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_get_type`](../document.lm2#L28028):**

```lm2
document\dom\libdom\dom_html_anchor_element_get_type(input_anchor input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_277659759e5e58ca"></a>
## `dom_html_anchor_element_set_access_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `access_key` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_set_access_key ( dom_html_anchor_element * anchor , dom_string * access_key )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_set_access_key`](../document.lm2#L27784):**

```lm2
document\dom\libdom\dom_html_anchor_element_set_access_key(input_anchor input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12a9a37f24897d22"></a>
## `dom_html_anchor_element_set_charset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `charset` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_set_charset ( dom_html_anchor_element * anchor , dom_string * charset )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_set_charset`](../document.lm2#L27795):**

```lm2
document\dom\libdom\dom_html_anchor_element_set_charset(input_anchor input_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_459926aefd8fd8f8"></a>
## `dom_html_anchor_element_set_coords`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `coords` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_set_coords ( dom_html_anchor_element * anchor , dom_string * coords )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_set_coords`](../document.lm2#L27806):**

```lm2
document\dom\libdom\dom_html_anchor_element_set_coords(input_anchor input_coords)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a541bb40c3b0806a"></a>
## `dom_html_anchor_element_set_href`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `href` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_set_href ( dom_html_anchor_element * anchor , dom_string * href )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_set_href`](../document.lm2#L27817):**

```lm2
document\dom\libdom\dom_html_anchor_element_set_href(input_anchor input_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1686f7517785dcae"></a>
## `dom_html_anchor_element_set_hreflang`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `hreflang` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_set_hreflang ( dom_html_anchor_element * anchor , dom_string * hreflang )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_set_hreflang`](../document.lm2#L27828):**

```lm2
document\dom\libdom\dom_html_anchor_element_set_hreflang(input_anchor input_hreflang)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28b9cc11300b2b2f"></a>
## `dom_html_anchor_element_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `name` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_set_name ( dom_html_anchor_element * anchor , dom_string * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_set_name`](../document.lm2#L27839):**

```lm2
document\dom\libdom\dom_html_anchor_element_set_name(input_anchor input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:52](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cb1031319d69cb53"></a>
## `dom_html_anchor_element_set_rel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `rel` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_set_rel ( dom_html_anchor_element * anchor , dom_string * rel )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_set_rel`](../document.lm2#L27850):**

```lm2
document\dom\libdom\dom_html_anchor_element_set_rel(input_anchor input_rel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:58](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_345bf7461453cf5d"></a>
## `dom_html_anchor_element_set_rev`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `rev` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_set_rev ( dom_html_anchor_element * anchor , dom_string * rev )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_set_rev`](../document.lm2#L27861):**

```lm2
document\dom\libdom\dom_html_anchor_element_set_rev(input_anchor input_rev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1957f6786cf5ce22"></a>
## `dom_html_anchor_element_set_shape`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `shape` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_set_shape ( dom_html_anchor_element * anchor , dom_string * shape )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_set_shape`](../document.lm2#L27872):**

```lm2
document\dom\libdom\dom_html_anchor_element_set_shape(input_anchor input_shape)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ec0da3f1e2196a2"></a>
## `dom_html_anchor_element_set_tab_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `tab_index` | `uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_set_tab_index ( dom_html_anchor_element * anchor , uint32_t tab_index )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_set_tab_index`](../document.lm2#L28040):**

```lm2
document\dom\libdom\dom_html_anchor_element_set_tab_index(input_anchor input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c2440feae9c2cfa"></a>
## `dom_html_anchor_element_set_target`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `target` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_set_target ( dom_html_anchor_element * anchor , dom_string * target )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_set_target`](../document.lm2#L27883):**

```lm2
document\dom\libdom\dom_html_anchor_element_set_target(input_anchor input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fec46ff5595e952e"></a>
## `dom_html_anchor_element_set_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `anchor` | `@dom_html_anchor_element` | — |
| `type` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_anchor_element_set_type ( dom_html_anchor_element * anchor , dom_string * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_anchor_element_set_type`](../document.lm2#L27894):**

```lm2
document\dom\libdom\dom_html_anchor_element_set_type(input_anchor input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_anchor_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e95fbe12f3290871"></a>
## `dom_html_applet_element_get_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_get_align ( dom_html_applet_element * applet , dom_string * * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_get_align`](../document.lm2#L28175):**

```lm2
document\dom\libdom\dom_html_applet_element_get_align(input_applet input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4277c81cb894bd6"></a>
## `dom_html_applet_element_get_alt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `alt` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_get_alt ( dom_html_applet_element * applet , dom_string * * alt )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_get_alt`](../document.lm2#L28186):**

```lm2
document\dom\libdom\dom_html_applet_element_get_alt(input_applet input_alt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc25afaabdd380c9"></a>
## `dom_html_applet_element_get_archive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `archive` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_get_archive ( dom_html_applet_element * applet , dom_string * * archive )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_get_archive`](../document.lm2#L28197):**

```lm2
document\dom\libdom\dom_html_applet_element_get_archive(input_applet input_archive)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_26ec02615962639b"></a>
## `dom_html_applet_element_get_code`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `code` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_get_code ( dom_html_applet_element * applet , dom_string * * code )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_get_code`](../document.lm2#L28219):**

```lm2
document\dom\libdom\dom_html_applet_element_get_code(input_applet input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a583943cfc63ab5"></a>
## `dom_html_applet_element_get_code_base`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `code_base` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_get_code_base ( dom_html_applet_element * applet , dom_string * * code_base )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_get_code_base`](../document.lm2#L28208):**

```lm2
document\dom\libdom\dom_html_applet_element_get_code_base(input_applet input_code_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48f040743750322d"></a>
## `dom_html_applet_element_get_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `height` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_get_height ( dom_html_applet_element * applet , dom_string * * height )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_get_height`](../document.lm2#L28230):**

```lm2
document\dom\libdom\dom_html_applet_element_get_height(input_applet input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_585c9fdc5a49fa5b"></a>
## `dom_html_applet_element_get_hspace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `hspace` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_get_hspace ( dom_html_applet_element * applet , int32_t * hspace )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_get_hspace`](../document.lm2#L28152):**

```lm2
document\dom\libdom\dom_html_applet_element_get_hspace(input_applet input_hspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8614e609e670469f"></a>
## `dom_html_applet_element_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `name` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_get_name ( dom_html_applet_element * applet , dom_string * * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_get_name`](../document.lm2#L28241):**

```lm2
document\dom\libdom\dom_html_applet_element_get_name(input_applet input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0bb63b174e980f5"></a>
## `dom_html_applet_element_get_object`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `object` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_get_object ( dom_html_applet_element * applet , dom_string * * object )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_get_object`](../document.lm2#L28252):**

```lm2
document\dom\libdom\dom_html_applet_element_get_object(input_applet input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_67cb26c0d6c2de64"></a>
## `dom_html_applet_element_get_vspace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `vspace` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_get_vspace ( dom_html_applet_element * applet , int32_t * vspace )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_get_vspace`](../document.lm2#L28163):**

```lm2
document\dom\libdom\dom_html_applet_element_get_vspace(input_applet input_vspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e1ad37c830d5739a"></a>
## `dom_html_applet_element_get_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `width` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_get_width ( dom_html_applet_element * applet , dom_string * * width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_get_width`](../document.lm2#L28263):**

```lm2
document\dom\libdom\dom_html_applet_element_get_width(input_applet input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f8e447bcad59c5c8"></a>
## `dom_html_applet_element_set_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_set_align ( dom_html_applet_element * applet , dom_string * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_set_align`](../document.lm2#L28052):**

```lm2
document\dom\libdom\dom_html_applet_element_set_align(input_applet input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e83b2d16d33e357a"></a>
## `dom_html_applet_element_set_alt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `alt` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_set_alt ( dom_html_applet_element * applet , dom_string * alt )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_set_alt`](../document.lm2#L28063):**

```lm2
document\dom\libdom\dom_html_applet_element_set_alt(input_applet input_alt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_201b8602c517d595"></a>
## `dom_html_applet_element_set_archive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `archive` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_set_archive ( dom_html_applet_element * applet , dom_string * archive )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_set_archive`](../document.lm2#L28074):**

```lm2
document\dom\libdom\dom_html_applet_element_set_archive(input_applet input_archive)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c87a0c604cf82a3"></a>
## `dom_html_applet_element_set_code`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `code` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_set_code ( dom_html_applet_element * applet , dom_string * code )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_set_code`](../document.lm2#L28096):**

```lm2
document\dom\libdom\dom_html_applet_element_set_code(input_applet input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a14110a672df7ca7"></a>
## `dom_html_applet_element_set_code_base`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `code_base` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_set_code_base ( dom_html_applet_element * applet , dom_string * code_base )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_set_code_base`](../document.lm2#L28085):**

```lm2
document\dom\libdom\dom_html_applet_element_set_code_base(input_applet input_code_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b1bbf46a58e38d2"></a>
## `dom_html_applet_element_set_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `height` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_set_height ( dom_html_applet_element * applet , dom_string * height )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_set_height`](../document.lm2#L28107):**

```lm2
document\dom\libdom\dom_html_applet_element_set_height(input_applet input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e549f659607dadfc"></a>
## `dom_html_applet_element_set_hspace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `hspace` | `uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_set_hspace ( dom_html_applet_element * applet , uint32_t hspace )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_set_hspace`](../document.lm2#L28275):**

```lm2
document\dom\libdom\dom_html_applet_element_set_hspace(input_applet input_hspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c302ac4cb9e1a77b"></a>
## `dom_html_applet_element_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `name` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_set_name ( dom_html_applet_element * applet , dom_string * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_set_name`](../document.lm2#L28118):**

```lm2
document\dom\libdom\dom_html_applet_element_set_name(input_applet input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d448f128c2005fc"></a>
## `dom_html_applet_element_set_object`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `object` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_set_object ( dom_html_applet_element * applet , dom_string * object )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_set_object`](../document.lm2#L28129):**

```lm2
document\dom\libdom\dom_html_applet_element_set_object(input_applet input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f7b45e36b30f1d71"></a>
## `dom_html_applet_element_set_vspace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `vspace` | `uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_set_vspace ( dom_html_applet_element * applet , uint32_t vspace )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_set_vspace`](../document.lm2#L28286):**

```lm2
document\dom\libdom\dom_html_applet_element_set_vspace(input_applet input_vspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_033e9387b1a93a81"></a>
## `dom_html_applet_element_set_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `applet` | `@dom_html_applet_element` | — |
| `width` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_applet_element_set_width ( dom_html_applet_element * applet , dom_string * width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_applet_element_set_width`](../document.lm2#L28140):**

```lm2
document\dom\libdom\dom_html_applet_element_set_width(input_applet input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_applet_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_525c3b81f1460a7a"></a>
## `dom_html_area_element_get_access_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `area` | `@dom_html_area_element` | — |
| `access_key` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_area_element_get_access_key ( dom_html_area_element * area , dom_string * * access_key )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_area_element_get_access_key`](../document.lm2#L28407):**

```lm2
document\dom\libdom\dom_html_area_element_get_access_key(input_area input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e254de453bfd0fc4"></a>
## `dom_html_area_element_get_alt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `area` | `@dom_html_area_element` | — |
| `alt` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_area_element_get_alt ( dom_html_area_element * area , dom_string * * alt )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_area_element_get_alt`](../document.lm2#L28418):**

```lm2
document\dom\libdom\dom_html_area_element_get_alt(input_area input_alt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c3c2bd8055644647"></a>
## `dom_html_area_element_get_coords`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `area` | `@dom_html_area_element` | — |
| `coords` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_area_element_get_coords ( dom_html_area_element * area , dom_string * * coords )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_area_element_get_coords`](../document.lm2#L28429):**

```lm2
document\dom\libdom\dom_html_area_element_get_coords(input_area input_coords)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e90d15f423aed1a3"></a>
## `dom_html_area_element_get_href`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `area` | `@dom_html_area_element` | — |
| `href` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_area_element_get_href ( dom_html_area_element * area , dom_string * * href )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_area_element_get_href`](../document.lm2#L28440):**

```lm2
document\dom\libdom\dom_html_area_element_get_href(input_area input_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_68a6dc2cd760a53b"></a>
## `dom_html_area_element_get_no_href`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_area_element` | object dom_html_area_element |
| `no_href` | `@native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_area_element_get_no_href ( dom_html_area_element * ele , bool * no_href )
```

Получите свойство no_href.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_area_element_get_no_href`](../document.lm2#L28395):**

```lm2
document\dom\libdom\dom_html_area_element_get_no_href(input_ele input_no_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L87) · [html_area_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L45)


<a id="method-capi_f7fabd8da10472cc"></a>
## `dom_html_area_element_get_shape`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `area` | `@dom_html_area_element` | — |
| `shape` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_area_element_get_shape ( dom_html_area_element * area , dom_string * * shape )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_area_element_get_shape`](../document.lm2#L28451):**

```lm2
document\dom\libdom\dom_html_area_element_get_shape(input_area input_shape)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_769a1e7e35b3fcea"></a>
## `dom_html_area_element_get_tab_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `area` | `@dom_html_area_element` | — |
| `tab_index` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_area_element_get_tab_index ( dom_html_area_element * area , int32_t * tab_index )
```

Установите свойство tab_index.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_area_element_get_tab_index`](../document.lm2#L28381):**

```lm2
document\dom\libdom\dom_html_area_element_get_tab_index(input_area input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.c:115](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L115) · [html_area_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L57)


<a id="method-capi_145165345fde7088"></a>
## `dom_html_area_element_get_target`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `area` | `@dom_html_area_element` | — |
| `target` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_area_element_get_target ( dom_html_area_element * area , dom_string * * target )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_area_element_get_target`](../document.lm2#L28462):**

```lm2
document\dom\libdom\dom_html_area_element_get_target(input_area input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d8f79ee46a59a07"></a>
## `dom_html_area_element_set_access_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `area` | `@dom_html_area_element` | — |
| `access_key` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_area_element_set_access_key ( dom_html_area_element * area , dom_string * access_key )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_area_element_set_access_key`](../document.lm2#L28312):**

```lm2
document\dom\libdom\dom_html_area_element_set_access_key(input_area input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_65cc76a2bd0be029"></a>
## `dom_html_area_element_set_alt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `area` | `@dom_html_area_element` | — |
| `alt` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_area_element_set_alt ( dom_html_area_element * area , dom_string * alt )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_area_element_set_alt`](../document.lm2#L28323):**

```lm2
document\dom\libdom\dom_html_area_element_set_alt(input_area input_alt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_10e8b9baecd7fbe0"></a>
## `dom_html_area_element_set_coords`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `area` | `@dom_html_area_element` | — |
| `coords` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_area_element_set_coords ( dom_html_area_element * area , dom_string * coords )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_area_element_set_coords`](../document.lm2#L28334):**

```lm2
document\dom\libdom\dom_html_area_element_set_coords(input_area input_coords)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e7b31164993952b"></a>
## `dom_html_area_element_set_href`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `area` | `@dom_html_area_element` | — |
| `href` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_area_element_set_href ( dom_html_area_element * area , dom_string * href )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_area_element_set_href`](../document.lm2#L28345):**

```lm2
document\dom\libdom\dom_html_area_element_set_href(input_area input_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_757fb3bdfb587d7f"></a>
## `dom_html_area_element_set_no_href`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_area_element` | object dom_html_area_element |
| `no_href` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_area_element_set_no_href ( dom_html_area_element * ele , bool no_href )
```

Установите свойство no_href.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_area_element_set_no_href`](../document.lm2#L28300):**

```lm2
document\dom\libdom\dom_html_area_element_set_no_href(input_ele input_no_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L101) · [html_area_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L48)


<a id="method-capi_d6f4603bf387b11d"></a>
## `dom_html_area_element_set_shape`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `area` | `@dom_html_area_element` | — |
| `shape` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_area_element_set_shape ( dom_html_area_element * area , dom_string * shape )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_area_element_set_shape`](../document.lm2#L28356):**

```lm2
document\dom\libdom\dom_html_area_element_set_shape(input_area input_shape)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9623214bc527cb72"></a>
## `dom_html_area_element_set_tab_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `area` | `@dom_html_area_element` | — |
| `tab_index` | `uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_area_element_set_tab_index ( dom_html_area_element * area , uint32_t tab_index )
```

Установите свойство tab_index.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_area_element_set_tab_index`](../document.lm2#L28476):**

```lm2
document\dom\libdom\dom_html_area_element_set_tab_index(input_area input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.c:129](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L129) · [html_area_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L60)


<a id="method-capi_19e3504ee22a92d6"></a>
## `dom_html_area_element_set_target`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `area` | `@dom_html_area_element` | — |
| `target` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_area_element_set_target ( dom_html_area_element * area , dom_string * target )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_area_element_set_target`](../document.lm2#L28367):**

```lm2
document\dom\libdom\dom_html_area_element_set_target(input_area input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_area_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_19dd6a0c35ae7ec1"></a>
## `dom_html_base_element_get_href`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_base_element` | — |
| `href` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_base_element_get_href ( dom_html_base_element * element , dom_string * * href )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_base_element_get_href`](../document.lm2#L28511):**

```lm2
document\dom\libdom\dom_html_base_element_get_href(input_element input_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_base_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_base_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1408a9bad95dd18c"></a>
## `dom_html_base_element_get_target`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_base_element` | — |
| `target` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_base_element_get_target ( dom_html_base_element * element , dom_string * * target )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_base_element_get_target`](../document.lm2#L28522):**

```lm2
document\dom\libdom\dom_html_base_element_get_target(input_element input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_base_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_base_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a409fd6f1294959"></a>
## `dom_html_base_element_set_href`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_base_element` | — |
| `href` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_base_element_set_href ( dom_html_base_element * element , dom_string * href )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_base_element_set_href`](../document.lm2#L28488):**

```lm2
document\dom\libdom\dom_html_base_element_set_href(input_element input_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_base_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_base_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_53d5854f8f5e6929"></a>
## `dom_html_base_element_set_target`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_base_element` | — |
| `target` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_base_element_set_target ( dom_html_base_element * element , dom_string * target )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_base_element_set_target`](../document.lm2#L28499):**

```lm2
document\dom\libdom\dom_html_base_element_set_target(input_element input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_base_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_base_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0edc7dc2d3bcf1a1"></a>
## `dom_html_base_font_element_get_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_base_font_element` | — |
| `color` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_base_font_element_get_color ( dom_html_base_font_element * element , dom_string * * color )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_base_font_element_get_color`](../document.lm2#L28570):**

```lm2
document\dom\libdom\dom_html_base_font_element_get_color(input_element input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_basefont_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07d69b9359414724"></a>
## `dom_html_base_font_element_get_face`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_base_font_element` | — |
| `face` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_base_font_element_get_face ( dom_html_base_font_element * element , dom_string * * face )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_base_font_element_get_face`](../document.lm2#L28581):**

```lm2
document\dom\libdom\dom_html_base_font_element_get_face(input_element input_face)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_basefont_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4bb710229128f42f"></a>
## `dom_html_base_font_element_get_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_base_font_element` | object dom_html_base_font_element |
| `size` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_base_font_element_get_size ( dom_html_base_font_element * element , int32_t * size )
```

Получить свойство ширины

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_base_font_element_get_size`](../document.lm2#L28558):**

```lm2
document\dom\libdom\dom_html_base_font_element_get_size(input_element input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_basefont_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_basefont_element.c#L87) · [html_basefont_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L17)


<a id="method-capi_0a9aa90cf2bd5587"></a>
## `dom_html_base_font_element_set_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_base_font_element` | — |
| `color` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_base_font_element_set_color ( dom_html_base_font_element * element , dom_string * color )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_base_font_element_set_color`](../document.lm2#L28534):**

```lm2
document\dom\libdom\dom_html_base_font_element_set_color(input_element input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_basefont_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_74f486afd300f24d"></a>
## `dom_html_base_font_element_set_face`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_base_font_element` | — |
| `face` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_base_font_element_set_face ( dom_html_base_font_element * element , dom_string * face )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_base_font_element_set_face`](../document.lm2#L28545):**

```lm2
document\dom\libdom\dom_html_base_font_element_set_face(input_element input_face)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_basefont_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f78f3014bcacf6b"></a>
## `dom_html_base_font_element_set_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_base_font_element` | object dom_html_base_font_element |
| `size` | `uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_base_font_element_set_size ( dom_html_base_font_element * element , uint32_t size )
```

Установите свойство ширины

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_base_font_element_set_size`](../document.lm2#L28594):**

```lm2
document\dom\libdom\dom_html_base_font_element_set_size(input_element input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_basefont_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_basefont_element.c#L99) · [html_basefont_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L20)


<a id="method-capi_7e1039fad3743f41"></a>
## `dom_html_body_element_get_a_link`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_body_element` | — |
| `a_link` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_body_element_get_a_link ( dom_html_body_element * ele , dom_string * * a_link )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_body_element_get_a_link`](../document.lm2#L28673):**

```lm2
document\dom\libdom\dom_html_body_element_get_a_link(input_ele input_a_link)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:16](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bba7c04a10b3d898"></a>
## `dom_html_body_element_get_background`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_body_element` | — |
| `background` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_body_element_get_background ( dom_html_body_element * ele , dom_string * * background )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_body_element_get_background`](../document.lm2#L28684):**

```lm2
document\dom\libdom\dom_html_body_element_get_background(input_ele input_background)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_94aed3daebf1b13f"></a>
## `dom_html_body_element_get_bg_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_body_element` | — |
| `bg_color` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_body_element_get_bg_color ( dom_html_body_element * ele , dom_string * * bg_color )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_body_element_get_bg_color`](../document.lm2#L28695):**

```lm2
document\dom\libdom\dom_html_body_element_get_bg_color(input_ele input_bg_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_72fd89a7a796a468"></a>
## `dom_html_body_element_get_link`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_body_element` | — |
| `link` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_body_element_get_link ( dom_html_body_element * ele , dom_string * * link )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_body_element_get_link`](../document.lm2#L28706):**

```lm2
document\dom\libdom\dom_html_body_element_get_link(input_ele input_link)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b78e80036c8c3c9a"></a>
## `dom_html_body_element_get_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_body_element` | — |
| `text` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_body_element_get_text ( dom_html_body_element * ele , dom_string * * text )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_body_element_get_text`](../document.lm2#L28717):**

```lm2
document\dom\libdom\dom_html_body_element_get_text(input_ele input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_457ba65d8a110718"></a>
## `dom_html_body_element_get_v_link`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_body_element` | — |
| `v_link` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_body_element_get_v_link ( dom_html_body_element * ele , dom_string * * v_link )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_body_element_get_v_link`](../document.lm2#L28728):**

```lm2
document\dom\libdom\dom_html_body_element_get_v_link(input_ele input_v_link)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e32b466b0a75950"></a>
## `dom_html_body_element_set_a_link`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_body_element` | — |
| `a_link` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_body_element_set_a_link ( dom_html_body_element * ele , dom_string * a_link )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_body_element_set_a_link`](../document.lm2#L28606):**

```lm2
document\dom\libdom\dom_html_body_element_set_a_link(input_ele input_a_link)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2f0ae64158fb7d9"></a>
## `dom_html_body_element_set_background`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_body_element` | — |
| `background` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_body_element_set_background ( dom_html_body_element * ele , dom_string * background )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_body_element_set_background`](../document.lm2#L28617):**

```lm2
document\dom\libdom\dom_html_body_element_set_background(input_ele input_background)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46dffe23a80333bc"></a>
## `dom_html_body_element_set_bg_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_body_element` | — |
| `bg_color` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_body_element_set_bg_color ( dom_html_body_element * ele , dom_string * bg_color )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_body_element_set_bg_color`](../document.lm2#L28628):**

```lm2
document\dom\libdom\dom_html_body_element_set_bg_color(input_ele input_bg_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2258a054e7af04dd"></a>
## `dom_html_body_element_set_link`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_body_element` | — |
| `link` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_body_element_set_link ( dom_html_body_element * ele , dom_string * link )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_body_element_set_link`](../document.lm2#L28639):**

```lm2
document\dom\libdom\dom_html_body_element_set_link(input_ele input_link)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_edf560074a2de5c1"></a>
## `dom_html_body_element_set_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_body_element` | — |
| `text` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_body_element_set_text ( dom_html_body_element * ele , dom_string * text )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_body_element_set_text`](../document.lm2#L28650):**

```lm2
document\dom\libdom\dom_html_body_element_set_text(input_ele input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7581ab1f1024b9db"></a>
## `dom_html_body_element_set_v_link`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_body_element` | — |
| `v_link` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_body_element_set_v_link ( dom_html_body_element * ele , dom_string * v_link )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_body_element_set_v_link`](../document.lm2#L28661):**

```lm2
document\dom\libdom\dom_html_body_element_set_v_link(input_ele input_v_link)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_body_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52f2fff9419da087"></a>
## `dom_html_br_element_get_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_br_element` | — |
| `clear` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_br_element_get_clear ( dom_html_br_element * ele , dom_string * * clear )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_br_element_get_clear`](../document.lm2#L28752):**

```lm2
document\dom\libdom\dom_html_br_element_get_clear(input_ele input_clear)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_br_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_br_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a59a8367e7a42c29"></a>
## `dom_html_br_element_set_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_br_element` | — |
| `clear` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_br_element_set_clear ( dom_html_br_element * ele , dom_string * clear )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_br_element_set_clear`](../document.lm2#L28740):**

```lm2
document\dom\libdom\dom_html_br_element_set_clear(input_ele input_clear)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_br_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_br_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_60208146b16e27cc"></a>
## `dom_html_button_element_get_access_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `button` | `@dom_html_button_element` | — |
| `access_key` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_button_element_get_access_key ( dom_html_button_element * button , dom_string * * access_key )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_button_element_get_access_key`](../document.lm2#L28850):**

```lm2
document\dom\libdom\dom_html_button_element_get_access_key(input_button input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4dae1c164648a04e"></a>
## `dom_html_button_element_get_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `button` | `@dom_html_button_element` | object dom_html_button_element |
| `disabled` | `@native_bool` | Возвращенный статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_button_element_get_disabled ( dom_html_button_element * button , bool * disabled )
```

Получить инвалидное имущество

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_button_element_get_disabled`](../document.lm2#L28826):**

```lm2
document\dom\libdom\dom_html_button_element_get_disabled(input_button input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.c:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_button_element.c#L92) · [html_button_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L27)


<a id="method-capi_539bd056c605830e"></a>
## `dom_html_button_element_get_form`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `button` | `@dom_html_button_element` | — |
| `form` | `@@dom_html_form_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_button_element_get_form ( dom_html_button_element * button , dom_html_form_element * * form )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_button_element_get_form`](../document.lm2#L28838):**

```lm2
document\dom\libdom\dom_html_button_element_get_form(input_button input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11e5d54dbb4f8cb7"></a>
## `dom_html_button_element_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `button` | `@dom_html_button_element` | — |
| `name` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_button_element_get_name ( dom_html_button_element * button , dom_string * * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_button_element_get_name`](../document.lm2#L28861):**

```lm2
document\dom\libdom\dom_html_button_element_get_name(input_button input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08c336c79b821f00"></a>
## `dom_html_button_element_get_tab_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `button` | `@dom_html_button_element` | — |
| `tab_index` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_button_element_get_tab_index ( dom_html_button_element * button , int32_t * tab_index )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_button_element_get_tab_index`](../document.lm2#L28812):**

```lm2
document\dom\libdom\dom_html_button_element_get_tab_index(input_button input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f20f751dc5fc6f32"></a>
## `dom_html_button_element_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `button` | `@dom_html_button_element` | — |
| `type` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_button_element_get_type ( dom_html_button_element * button , dom_string * * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_button_element_get_type`](../document.lm2#L28872):**

```lm2
document\dom\libdom\dom_html_button_element_get_type(input_button input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4949959d8f9c6872"></a>
## `dom_html_button_element_get_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `button` | `@dom_html_button_element` | — |
| `value` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_button_element_get_value ( dom_html_button_element * button , dom_string * * value )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_button_element_get_value`](../document.lm2#L28883):**

```lm2
document\dom\libdom\dom_html_button_element_get_value(input_button input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b16a01033af5df4"></a>
## `dom_html_button_element_set_access_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `button` | `@dom_html_button_element` | — |
| `access_key` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_button_element_set_access_key ( dom_html_button_element * button , dom_string * access_key )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_button_element_set_access_key`](../document.lm2#L28778):**

```lm2
document\dom\libdom\dom_html_button_element_set_access_key(input_button input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e5d19e4905587996"></a>
## `dom_html_button_element_set_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `button` | `@dom_html_button_element` | object dom_html_button_element |
| `disabled` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_button_element_set_disabled ( dom_html_button_element * button , bool disabled )
```

Установить отключенное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_button_element_set_disabled`](../document.lm2#L28766):**

```lm2
document\dom\libdom\dom_html_button_element_set_disabled(input_button input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.c:106](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_button_element.c#L106) · [html_button_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L30)


<a id="method-capi_5ea35bc137f167ca"></a>
## `dom_html_button_element_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `button` | `@dom_html_button_element` | — |
| `name` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_button_element_set_name ( dom_html_button_element * button , dom_string * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_button_element_set_name`](../document.lm2#L28789):**

```lm2
document\dom\libdom\dom_html_button_element_set_name(input_button input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5459ca240bfbbb7e"></a>
## `dom_html_button_element_set_tab_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `button` | `@dom_html_button_element` | — |
| `tab_index` | `uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_button_element_set_tab_index ( dom_html_button_element * button , uint32_t tab_index )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_button_element_set_tab_index`](../document.lm2#L28895):**

```lm2
document\dom\libdom\dom_html_button_element_set_tab_index(input_button input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d57456a6152ba3e"></a>
## `dom_html_button_element_set_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `button` | `@dom_html_button_element` | — |
| `value` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_button_element_set_value ( dom_html_button_element * button , dom_string * value )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_button_element_set_value`](../document.lm2#L28800):**

```lm2
document\dom\libdom\dom_html_button_element_set_value(input_button input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_button_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7506bc762961fdf0"></a>
## `dom_html_canvas_element_get_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_canvas_element` | — |
| `height` | `@dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_canvas_element_get_height ( dom_html_canvas_element * object , dom_ulong * height )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_canvas_element_get_height`](../document.lm2#L28930):**

```lm2
document\dom\libdom\dom_html_canvas_element_get_height(input_object input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_canvas_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_canvas_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3bdd9f33eab8b617"></a>
## `dom_html_canvas_element_get_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_canvas_element` | — |
| `width` | `@dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_canvas_element_get_width ( dom_html_canvas_element * object , dom_ulong * width )
```

API function

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_canvas_element_get_width`](../document.lm2#L28942):**

```lm2
document\dom\libdom\dom_html_canvas_element_get_width(input_object input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_canvas_element.c:148](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_canvas_element.c#L148) · [html_canvas_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_canvas_element.h#L18)


<a id="method-capi_43cb1eeaa0103340"></a>
## `dom_html_canvas_element_set_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_canvas_element` | — |
| `height` | `dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_canvas_element_set_height ( dom_html_canvas_element * object , dom_ulong height )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_canvas_element_set_height`](../document.lm2#L28907):**

```lm2
document\dom\libdom\dom_html_canvas_element_set_height(input_object input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_canvas_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_canvas_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1262434212fc57ac"></a>
## `dom_html_canvas_element_set_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_canvas_element` | — |
| `width` | `dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_canvas_element_set_width ( dom_html_canvas_element * object , dom_ulong width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_canvas_element_set_width`](../document.lm2#L28918):**

```lm2
document\dom\libdom\dom_html_canvas_element_set_width(input_object input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_canvas_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_canvas_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e5ac8d8709e7ed8b"></a>
## `dom_html_collection_get_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `col` | `@dom_html_collection` | object dom_html_collection |
| `len` | `@uint32_t` | Возвращаемая длина этой коллекции |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_collection_get_length ( dom_html_collection * col , uint32_t * len )
```

Получите длину этого dom_html_collection

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom_html_collection_get_length`](../document.lm2#L28972):**

```lm2
document\dom\libdom\dom_html_collection_get_length(input_col input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_collection.c:109](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L109) · [html_collection.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L18)


<a id="method-capi_8b80a3f693bf0f14"></a>
## `dom_html_collection_item`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `col` | `@dom_html_collection` | object dom_html_collection |
| `index` | `uint32_t` | Индексный номер, основанный на нуле |
| `node` | `@@struct_dom_node` | Возвращенный object узла |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_collection_item ( dom_html_collection * col , uint32_t index , struct dom_node * * node )
```

Получить узел с определенным index

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom_html_collection_item`](../document.lm2#L28988):**

```lm2
document\dom\libdom\dom_html_collection_item(input_col input_index input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_collection.c:152](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L152) · [html_collection.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L20)


<a id="method-capi_5771697c4bcef093"></a>
## `dom_html_collection_named_item`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `col` | `@dom_html_collection` | Коллекция |
| `name` | `@dom_string` | Имя целевого узла |
| `node` | `@@struct_dom_node` | Возвращенный object узла |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_collection_named_item ( dom_html_collection * col , dom_string * name , struct dom_node * * node )
```

Получить узел в коллекции по имени

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom_html_collection_named_item`](../document.lm2#L28958):**

```lm2
document\dom\libdom\dom_html_collection_named_item(input_col input_name input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_collection.c:204](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L204) · [html_collection.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L22)


<a id="method-capi_a7deca7081003c9e"></a>
## `dom_html_collection_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `col` | `@dom_html_collection` | object коллекции |

```c
void dom_html_collection_ref ( dom_html_collection * col )
```

Запросить ссылку на эту коллекцию

**Нативный результат:** `void`.

**Форма вызова [`dom_html_collection_ref`](../document.lm2#L36500):**

```lm2
document\dom\libdom\dom_html_collection_ref(input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_collection.c:287](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L287) · [html_collection.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L25)


<a id="method-capi_be6f5ab1bcc698e1"></a>
## `dom_html_collection_unref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `col` | `@dom_html_collection` | object коллекции |

```c
void dom_html_collection_unref ( dom_html_collection * col )
```

Выпустите ссылку на эту коллекцию

**Нативный результат:** `void`.

**Форма вызова [`dom_html_collection_unref`](../document.lm2#L36506):**

```lm2
document\dom\libdom\dom_html_collection_unref(input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_collection.c:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L300) · [html_collection.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L26)


<a id="method-capi_30bb81c92eebf48d"></a>
## `dom_html_directory_element_get_compact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_directory_element` | object dom_html_directory_element |
| `compact` | `@native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_directory_element_get_compact ( dom_html_directory_element * ele , bool * compact )
```

Получите компактное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_directory_element_get_compact`](../document.lm2#L29016):**

```lm2
document\dom\libdom\dom_html_directory_element_get_compact(input_ele input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_directory_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_directory_element.c#L87) · [html_directory_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_directory_element.h#L17)


<a id="method-capi_0541ef510d5f5a79"></a>
## `dom_html_directory_element_set_compact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_directory_element` | object dom_html_directory_element |
| `compact` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_directory_element_set_compact ( dom_html_directory_element * ele , bool compact )
```

Установите свойство компактности

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_directory_element_set_compact`](../document.lm2#L29002):**

```lm2
document\dom\libdom\dom_html_directory_element_set_compact(input_ele input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_directory_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_directory_element.c#L101) · [html_directory_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_directory_element.h#L20)


<a id="method-capi_1034ffc9327b81f8"></a>
## `dom_html_div_element_get_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_div_element` | — |
| `align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_div_element_get_align ( dom_html_div_element * element , dom_string * * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_div_element_get_align`](../document.lm2#L29040):**

```lm2
document\dom\libdom\dom_html_div_element_get_align(input_element input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_div_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_div_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b573cc7c1b2bf65"></a>
## `dom_html_div_element_set_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_div_element` | — |
| `align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_div_element_set_align ( dom_html_div_element * element , dom_string * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_div_element_set_align`](../document.lm2#L29028):**

```lm2
document\dom\libdom\dom_html_div_element_set_align(input_element input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_div_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_div_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7734260b7dfbc7c7"></a>
## `dom_html_dlist_element_get_compact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_dlist_element` | object dom_html_dlist_element |
| `compact` | `@native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_dlist_element_get_compact ( dom_html_dlist_element * ele , bool * compact )
```

Получите компактное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_dlist_element_get_compact`](../document.lm2#L29068):**

```lm2
document\dom\libdom\dom_html_dlist_element_get_compact(input_ele input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_dlist_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_dlist_element.c#L87) · [html_dlist_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_dlist_element.h#L17)


<a id="method-capi_0571ac96515a62ae"></a>
## `dom_html_dlist_element_set_compact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_dlist_element` | object dom_html_dlist_element |
| `compact` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_dlist_element_set_compact ( dom_html_dlist_element * ele , bool compact )
```

Установите свойство компактности

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_dlist_element_set_compact`](../document.lm2#L29054):**

```lm2
document\dom\libdom\dom_html_dlist_element_set_compact(input_ele input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_dlist_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_dlist_element.c#L101) · [html_dlist_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_dlist_element.h#L20)


<a id="method-capi_2d6042ca4a9a953a"></a>
## `dom_html_document_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_close ( dom_html_document * doc )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_close`](../document.lm2#L36516):**

```lm2
document\dom\libdom\dom_html_document_close(input_doc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:207](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L207)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3d78ec3df0e4ddb0"></a>
## `dom_html_document_get_anchors`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `col` | `@@struct_dom_html_collection` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_get_anchors ( dom_html_document * doc , struct dom_html_collection * * col )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_get_anchors`](../document.lm2#L29190):**

```lm2
document\dom\libdom\dom_html_document_get_anchors(input_doc input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:170](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L170)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b86a4433545359bb"></a>
## `dom_html_document_get_applets`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `col` | `@@struct_dom_html_collection` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_get_applets ( dom_html_document * doc , struct dom_html_collection * * col )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_get_applets`](../document.lm2#L29196):**

```lm2
document\dom\libdom\dom_html_document_get_applets(input_doc input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:140](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56d95ac8aa64b198"></a>
## `dom_html_document_get_body`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `body` | `@@struct_dom_html_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_get_body ( dom_html_document * doc , struct dom_html_element * * body )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_get_body`](../document.lm2#L29226):**

```lm2
document\dom\libdom\dom_html_document_get_body(input_doc input_body)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b34e55e1ee395d36"></a>
## `dom_html_document_get_cookie`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `cookie` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_get_cookie ( dom_html_document * doc , dom_string * * cookie )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_get_cookie`](../document.lm2#L29134):**

```lm2
document\dom\libdom\dom_html_document_get_cookie(input_doc input_cookie)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:180](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L180)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a71fc049f61d4f06"></a>
## `dom_html_document_get_domain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `domain` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_get_domain ( dom_html_document * doc , dom_string * * domain )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_get_domain`](../document.lm2#L29145):**

```lm2
document\dom\libdom\dom_html_document_get_domain(input_doc input_domain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L92)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a0b65d6f670348a"></a>
## `dom_html_document_get_elements_by_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `name` | `@dom_string` | — |
| `list` | `@@struct_dom_nodelist` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_get_elements_by_name ( dom_html_document * doc , dom_string * name , struct dom_nodelist * * list )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_get_elements_by_name`](../document.lm2#L29122):**

```lm2
document\dom\libdom\dom_html_document_get_elements_by_name(input_doc input_name input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:234](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L234)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_758854657d378332"></a>
## `dom_html_document_get_forms`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `col` | `@@struct_dom_html_collection` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_get_forms ( dom_html_document * doc , struct dom_html_collection * * col )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_get_forms`](../document.lm2#L29202):**

```lm2
document\dom\libdom\dom_html_document_get_forms(input_doc input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:160](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L160)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d54578bfff6911d"></a>
## `dom_html_document_get_images`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `col` | `@@struct_dom_html_collection` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_get_images ( dom_html_document * doc , struct dom_html_collection * * col )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_get_images`](../document.lm2#L29208):**

```lm2
document\dom\libdom\dom_html_document_get_images(input_doc input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:130](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c7f1e860cde6bd7b"></a>
## `dom_html_document_get_links`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `col` | `@@struct_dom_html_collection` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_get_links ( dom_html_document * doc , struct dom_html_collection * * col )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_get_links`](../document.lm2#L29214):**

```lm2
document\dom\libdom\dom_html_document_get_links(input_doc input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L150)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c31774732d48d57b"></a>
## `dom_html_document_get_referrer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `referrer` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_get_referrer ( dom_html_document * doc , dom_string * * referrer )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_get_referrer`](../document.lm2#L29156):**

```lm2
document\dom\libdom\dom_html_document_get_referrer(input_doc input_referrer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2266bd3d818feb4f"></a>
## `dom_html_document_get_title`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `title` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_get_title ( dom_html_document * doc , dom_string * * title )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_get_title`](../document.lm2#L29167):**

```lm2
document\dom\libdom\dom_html_document_get_title(input_doc input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_40974c8e2e7ba94e"></a>
## `dom_html_document_get_url`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `url` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_get_url ( dom_html_document * doc , dom_string * * url )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_get_url`](../document.lm2#L29178):**

```lm2
document\dom\libdom\dom_html_document_get_url(input_doc input_url)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_79a280436ef449d3"></a>
## `dom_html_document_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_open ( dom_html_document * doc )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_open`](../document.lm2#L36521):**

```lm2
document\dom\libdom\dom_html_document_open(input_doc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:199](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L199)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_745ecf98400d488e"></a>
## `dom_html_document_set_body`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `body` | `@struct_dom_html_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_set_body ( dom_html_document * doc , struct dom_html_element * body )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_set_body`](../document.lm2#L29238):**

```lm2
document\dom\libdom\dom_html_document_set_body(input_doc input_body)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd5438b90f324930"></a>
## `dom_html_document_set_cookie`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `cookie` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_set_cookie ( dom_html_document * doc , dom_string * cookie )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_set_cookie`](../document.lm2#L29080):**

```lm2
document\dom\libdom\dom_html_document_set_cookie(input_doc input_cookie)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:189](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L189)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d593904c4ce769ef"></a>
## `dom_html_document_set_title`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `title` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_set_title ( dom_html_document * doc , dom_string * title )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_set_title`](../document.lm2#L29108):**

```lm2
document\dom\libdom\dom_html_document_set_title(input_doc input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_83eaad055c43b203"></a>
## `dom_html_document_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `text` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_write ( dom_html_document * doc , dom_string * text )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_write`](../document.lm2#L29091):**

```lm2
document\dom\libdom\dom_html_document_write(input_doc input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:216](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L216)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d22767131226816"></a>
## `dom_html_document_writeln`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `doc` | `@dom_html_document` | — |
| `text` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_document_writeln ( dom_html_document * doc , dom_string * text )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_document_writeln`](../document.lm2#L29097):**

```lm2
document\dom\libdom\dom_html_document_writeln(input_doc input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_document.h:225](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L225)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d7b89e1938a1080"></a>
## `dom_html_element_get_class_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_html_element` | — |
| `class_name` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_element_get_class_name ( struct dom_html_element * element , dom_string * * class_name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_element_get_class_name`](../document.lm2#L35681):**

```lm2
document\dom\libdom\dom_html_element_get_class_name(input_element input_class_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:129](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f8ab384c83a01a9"></a>
## `dom_html_element_get_dir`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_html_element` | — |
| `dir` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_element_get_dir ( struct dom_html_element * element , dom_string * * dir )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_element_get_dir`](../document.lm2#L35692):**

```lm2
document\dom\libdom\dom_html_element_get_dir(input_element input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efc529c4d165a2d3"></a>
## `dom_html_element_get_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_html_element` | — |
| `id` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_element_get_id ( struct dom_html_element * element , dom_string * * id )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_element_get_id`](../document.lm2#L35703):**

```lm2
document\dom\libdom\dom_html_element_get_id(input_element input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cea6d9c57a485848"></a>
## `dom_html_element_get_lang`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_html_element` | — |
| `lang` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_element_get_lang ( struct dom_html_element * element , dom_string * * lang )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_element_get_lang`](../document.lm2#L35714):**

```lm2
document\dom\libdom\dom_html_element_get_lang(input_element input_lang)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_838ea88fa33e7c3f"></a>
## `dom_html_element_get_tag_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@const_struct_dom_html_element` | — |
| `type` | `@dom_html_element_type` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_element_get_tag_type ( const struct dom_html_element * element , dom_html_element_type * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_element_get_tag_type`](../document.lm2#L27532):**

```lm2
document\dom\libdom\dom_html_element_get_tag_type(input_element input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:149](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0b3157715cea927"></a>
## `dom_html_element_get_title`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_html_element` | — |
| `title` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_element_get_title ( struct dom_html_element * element , dom_string * * title )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_element_get_title`](../document.lm2#L35725):**

```lm2
document\dom\libdom\dom_html_element_get_title(input_element input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8c84e56bda071e8f"></a>
## `dom_html_element_set_class_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_html_element` | — |
| `class_name` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_element_set_class_name ( struct dom_html_element * element , dom_string * class_name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_element_set_class_name`](../document.lm2#L35625):**

```lm2
document\dom\libdom\dom_html_element_set_class_name(input_element input_class_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:139](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_faa5bbbf4169e4b6"></a>
## `dom_html_element_set_dir`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_html_element` | — |
| `dir` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_element_set_dir ( struct dom_html_element * element , dom_string * dir )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_element_set_dir`](../document.lm2#L35636):**

```lm2
document\dom\libdom\dom_html_element_set_dir(input_element input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c511003290f86e7d"></a>
## `dom_html_element_set_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_html_element` | — |
| `id` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_element_set_id ( struct dom_html_element * element , dom_string * id )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_element_set_id`](../document.lm2#L35647):**

```lm2
document\dom\libdom\dom_html_element_set_id(input_element input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8988dd36e8f1fde"></a>
## `dom_html_element_set_lang`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_html_element` | — |
| `lang` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_element_set_lang ( struct dom_html_element * element , dom_string * lang )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_element_set_lang`](../document.lm2#L35658):**

```lm2
document\dom\libdom\dom_html_element_set_lang(input_element input_lang)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:102](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a359cd288f3e06b"></a>
## `dom_html_element_set_title`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_html_element` | — |
| `title` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_html_element_set_title ( struct dom_html_element * element , dom_string * title )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_element_set_title`](../document.lm2#L35669):**

```lm2
document\dom\libdom\dom_html_element_set_title(input_element input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_element.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2be6f0c4f588a55"></a>
## `dom_html_field_set_element_get_form`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_field_set_element` | object dom_html_legend_element |
| `form` | `@@dom_html_form_element` | Возвращенный object dom_html_form_element. |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_field_set_element_get_form ( dom_html_field_set_element * ele , dom_html_form_element * * form )
```

Получите object dom_html_form_element.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_field_set_element_get_form`](../document.lm2#L29252):**

```lm2
document\dom\libdom\dom_html_field_set_element_get_form(input_ele input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_fieldset_element.c:147](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_fieldset_element.c#L147) · [html_fieldset_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_fieldset_element.h#L21)


<a id="method-capi_ccd0616aff9f3258"></a>
## `dom_html_font_element_get_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_font_element` | — |
| `color` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_font_element_get_color ( dom_html_font_element * ele , dom_string * * color )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_font_element_get_color`](../document.lm2#L29298):**

```lm2
document\dom\libdom\dom_html_font_element_get_color(input_ele input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_font_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d14c0149a7e3d9b"></a>
## `dom_html_font_element_get_face`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_font_element` | — |
| `face` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_font_element_get_face ( dom_html_font_element * ele , dom_string * * face )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_font_element_get_face`](../document.lm2#L29309):**

```lm2
document\dom\libdom\dom_html_font_element_get_face(input_ele input_face)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_font_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6615621f33c405b"></a>
## `dom_html_font_element_get_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_font_element` | — |
| `size` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_font_element_get_size ( dom_html_font_element * ele , dom_string * * size )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_font_element_get_size`](../document.lm2#L29320):**

```lm2
document\dom\libdom\dom_html_font_element_get_size(input_ele input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_font_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e47ac0d09da1a4d7"></a>
## `dom_html_font_element_set_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_font_element` | — |
| `color` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_font_element_set_color ( dom_html_font_element * ele , dom_string * color )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_font_element_set_color`](../document.lm2#L29264):**

```lm2
document\dom\libdom\dom_html_font_element_set_color(input_ele input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_font_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8f7589cf5ffd6df"></a>
## `dom_html_font_element_set_face`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_font_element` | — |
| `face` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_font_element_set_face ( dom_html_font_element * ele , dom_string * face )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_font_element_set_face`](../document.lm2#L29275):**

```lm2
document\dom\libdom\dom_html_font_element_set_face(input_ele input_face)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_font_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d3a50cd451e126ca"></a>
## `dom_html_font_element_set_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_font_element` | — |
| `size` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_font_element_set_size ( dom_html_font_element * ele , dom_string * size )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_font_element_set_size`](../document.lm2#L29286):**

```lm2
document\dom\libdom\dom_html_font_element_set_size(input_ele input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_font_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf7f068a88a7bdf1"></a>
## `dom_html_form_element_get_accept_charset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_form_element` | — |
| `accept_charset` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_form_element_get_accept_charset ( dom_html_form_element * ele , dom_string * * accept_charset )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_form_element_get_accept_charset`](../document.lm2#L29388):**

```lm2
document\dom\libdom\dom_html_form_element_get_accept_charset(input_ele input_accept_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_511731d00cf621d7"></a>
## `dom_html_form_element_get_action`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_form_element` | — |
| `action` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_form_element_get_action ( dom_html_form_element * ele , dom_string * * action )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_form_element_get_action`](../document.lm2#L29399):**

```lm2
document\dom\libdom\dom_html_form_element_get_action(input_ele input_action)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1687bde682a20db7"></a>
## `dom_html_form_element_get_elements`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_form_element` | object формы |
| `col` | `@@struct_dom_html_collection` | Коллекция элементов управления формой |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_form_element_get_elements ( dom_html_form_element * ele , struct dom_html_collection * * col )
```

Получите элементы управления формой под этим элементом формы.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_form_element_get_elements`](../document.lm2#L29446):**

```lm2
document\dom\libdom\dom_html_form_element_get_elements(input_ele input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.c:162](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L162) · [html_form_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L18)


<a id="method-capi_bb84e603a43c6775"></a>
## `dom_html_form_element_get_enctype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_form_element` | — |
| `enctype` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_form_element_get_enctype ( dom_html_form_element * ele , dom_string * * enctype )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_form_element_get_enctype`](../document.lm2#L29410):**

```lm2
document\dom\libdom\dom_html_form_element_get_enctype(input_ele input_enctype)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28592d1167b2e5cd"></a>
## `dom_html_form_element_get_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_form_element` | object формы |
| `len` | `@uint32_t` | Количество элементов управления |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_form_element_get_length ( dom_html_form_element * ele , uint32_t * len )
```

Получить количество элементов управления формы под этим элементом формы.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_form_element_get_length`](../document.lm2#L29460):**

```lm2
document\dom\libdom\dom_html_form_element_get_length(input_ele input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.c:182](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L182) · [html_form_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L20)


<a id="method-capi_de9e437feb9669e9"></a>
## `dom_html_form_element_get_method`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_form_element` | — |
| `method` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_form_element_get_method ( dom_html_form_element * ele , dom_string * * method )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_form_element_get_method`](../document.lm2#L29421):**

```lm2
document\dom\libdom\dom_html_form_element_get_method(input_ele input_method)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_748cf4e2c7674602"></a>
## `dom_html_form_element_get_target`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_form_element` | — |
| `target` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_form_element_get_target ( dom_html_form_element * ele , dom_string * * target )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_form_element_get_target`](../document.lm2#L29432):**

```lm2
document\dom\libdom\dom_html_form_element_get_target(input_ele input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a4caa5f9232517cf"></a>
## `dom_html_form_element_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_form_element` | object формы |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_form_element_reset ( dom_html_form_element * ele )
```

Сбросить эту форму

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_form_element_reset`](../document.lm2#L36533):**

```lm2
document\dom\libdom\dom_html_form_element_reset(input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.c:275](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L275) · [html_form_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L54)


<a id="method-capi_c246d2a418376b82"></a>
## `dom_html_form_element_set_accept_charset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_form_element` | — |
| `accept_charset` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_form_element_set_accept_charset ( dom_html_form_element * ele , dom_string * accept_charset )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_form_element_set_accept_charset`](../document.lm2#L29332):**

```lm2
document\dom\libdom\dom_html_form_element_set_accept_charset(input_ele input_accept_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_85ae3ed7f4bade9e"></a>
## `dom_html_form_element_set_action`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_form_element` | — |
| `action` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_form_element_set_action ( dom_html_form_element * ele , dom_string * action )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_form_element_set_action`](../document.lm2#L29343):**

```lm2
document\dom\libdom\dom_html_form_element_set_action(input_ele input_action)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7cbdae01e628c791"></a>
## `dom_html_form_element_set_enctype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_form_element` | — |
| `enctype` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_form_element_set_enctype ( dom_html_form_element * ele , dom_string * enctype )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_form_element_set_enctype`](../document.lm2#L29354):**

```lm2
document\dom\libdom\dom_html_form_element_set_enctype(input_ele input_enctype)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_149d134424d6c3e6"></a>
## `dom_html_form_element_set_method`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_form_element` | — |
| `method` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_form_element_set_method ( dom_html_form_element * ele , dom_string * method )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_form_element_set_method`](../document.lm2#L29365):**

```lm2
document\dom\libdom\dom_html_form_element_set_method(input_ele input_method)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9abb2c28aa279855"></a>
## `dom_html_form_element_set_target`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_form_element` | — |
| `target` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_form_element_set_target ( dom_html_form_element * ele , dom_string * target )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_form_element_set_target`](../document.lm2#L29376):**

```lm2
document\dom\libdom\dom_html_form_element_set_target(input_ele input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c78042ced323cd5e"></a>
## `dom_html_form_element_submit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_form_element` | object формы |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_form_element_submit ( dom_html_form_element * ele )
```

Отправьте эту форму

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_form_element_submit`](../document.lm2#L36540):**

```lm2
document\dom\libdom\dom_html_form_element_submit(input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_form_element.c:253](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L253) · [html_form_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L53)


<a id="method-capi_95730103e6e00902"></a>
## `dom_html_frame_element_get_content_document`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_frame_element` | — |
| `content_document` | `@@dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_get_content_document ( dom_html_frame_element * ele , dom_document * * content_document )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_element_get_content_document`](../document.lm2#L29579):**

```lm2
document\dom\libdom\dom_html_frame_element_get_content_document(input_ele input_content_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L66) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_9531d9e1230ee56f"></a>
## `dom_html_frame_element_get_frame_border`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_frame_element` | — |
| `frame_border` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_get_frame_border ( dom_html_frame_element * element , dom_string * * frame_border )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_element_get_frame_border`](../document.lm2#L29602):**

```lm2
document\dom\libdom\dom_html_frame_element_get_frame_border(input_element input_frame_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1450ffecbc2dadf2"></a>
## `dom_html_frame_element_get_long_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_frame_element` | — |
| `long_desc` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_get_long_desc ( dom_html_frame_element * ele , dom_string * * long_desc )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_element_get_long_desc`](../document.lm2#L29591):**

```lm2
document\dom\libdom\dom_html_frame_element_get_long_desc(input_ele input_long_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4b79445e6feb6b7"></a>
## `dom_html_frame_element_get_margin_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_frame_element` | — |
| `margin_height` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_get_margin_height ( dom_html_frame_element * element , dom_string * * margin_height )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_element_get_margin_height`](../document.lm2#L29613):**

```lm2
document\dom\libdom\dom_html_frame_element_get_margin_height(input_element input_margin_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9b2558f25b1e4077"></a>
## `dom_html_frame_element_get_margin_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_frame_element` | — |
| `margin_width` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_get_margin_width ( dom_html_frame_element * element , dom_string * * margin_width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_element_get_margin_width`](../document.lm2#L29624):**

```lm2
document\dom\libdom\dom_html_frame_element_get_margin_width(input_element input_margin_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cab28fb174e148d6"></a>
## `dom_html_frame_element_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_frame_element` | — |
| `name` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_get_name ( dom_html_frame_element * element , dom_string * * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_element_get_name`](../document.lm2#L29635):**

```lm2
document\dom\libdom\dom_html_frame_element_get_name(input_element input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24cebd5d3228323e"></a>
## `dom_html_frame_element_get_no_resize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_frame_element` | object dom_html_frame_element |
| `no_resize` | `@native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_get_no_resize ( dom_html_frame_element * ele , bool * no_resize )
```

Получите свойство no_resize.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_frame_element_get_no_resize`](../document.lm2#L29566):**

```lm2
document\dom\libdom\dom_html_frame_element_get_no_resize(input_ele input_no_resize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_frame_element.c#L87) · [html_frame_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L63)


<a id="method-capi_f78c74dc371f36d4"></a>
## `dom_html_frame_element_get_scrolling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_frame_element` | — |
| `scrolling` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_get_scrolling ( dom_html_frame_element * element , dom_string * * scrolling )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_element_get_scrolling`](../document.lm2#L29646):**

```lm2
document\dom\libdom\dom_html_frame_element_get_scrolling(input_element input_scrolling)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7672d615ad4cd300"></a>
## `dom_html_frame_element_get_src`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_frame_element` | — |
| `src` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_get_src ( dom_html_frame_element * element , dom_string * * src )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_element_get_src`](../document.lm2#L29657):**

```lm2
document\dom\libdom\dom_html_frame_element_get_src(input_element input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_72886db98b1e9540"></a>
## `dom_html_frame_element_set_frame_border`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_frame_element` | — |
| `frame_border` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_set_frame_border ( dom_html_frame_element * element , dom_string * frame_border )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_element_set_frame_border`](../document.lm2#L29497):**

```lm2
document\dom\libdom\dom_html_frame_element_set_frame_border(input_element input_frame_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a5050c28d6db130b"></a>
## `dom_html_frame_element_set_long_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_frame_element` | — |
| `long_desc` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_set_long_desc ( dom_html_frame_element * ele , dom_string * long_desc )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_element_set_long_desc`](../document.lm2#L29486):**

```lm2
document\dom\libdom\dom_html_frame_element_set_long_desc(input_ele input_long_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5deb98598541e078"></a>
## `dom_html_frame_element_set_margin_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_frame_element` | — |
| `margin_height` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_set_margin_height ( dom_html_frame_element * element , dom_string * margin_height )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_element_set_margin_height`](../document.lm2#L29508):**

```lm2
document\dom\libdom\dom_html_frame_element_set_margin_height(input_element input_margin_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4d6d1af58a17167"></a>
## `dom_html_frame_element_set_margin_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_frame_element` | — |
| `margin_width` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_set_margin_width ( dom_html_frame_element * element , dom_string * margin_width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_element_set_margin_width`](../document.lm2#L29519):**

```lm2
document\dom\libdom\dom_html_frame_element_set_margin_width(input_element input_margin_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0de56843edd022b"></a>
## `dom_html_frame_element_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_frame_element` | — |
| `name` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_set_name ( dom_html_frame_element * element , dom_string * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_element_set_name`](../document.lm2#L29530):**

```lm2
document\dom\libdom\dom_html_frame_element_set_name(input_element input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7125bfbb82eca3ff"></a>
## `dom_html_frame_element_set_no_resize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_frame_element` | object dom_html_frame_element |
| `no_resize` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_set_no_resize ( dom_html_frame_element * ele , bool no_resize )
```

Установите свойство no_resize.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_frame_element_set_no_resize`](../document.lm2#L29474):**

```lm2
document\dom\libdom\dom_html_frame_element_set_no_resize(input_ele input_no_resize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_frame_element.c#L101) · [html_frame_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L60)


<a id="method-capi_9392a28ee25c092a"></a>
## `dom_html_frame_element_set_scrolling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_frame_element` | — |
| `scrolling` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_set_scrolling ( dom_html_frame_element * element , dom_string * scrolling )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_element_set_scrolling`](../document.lm2#L29541):**

```lm2
document\dom\libdom\dom_html_frame_element_set_scrolling(input_element input_scrolling)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1c353ac0edb6c9c"></a>
## `dom_html_frame_element_set_src`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_frame_element` | — |
| `src` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_element_set_src ( dom_html_frame_element * element , dom_string * src )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_element_set_src`](../document.lm2#L29552):**

```lm2
document\dom\libdom\dom_html_frame_element_set_src(input_element input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frame_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_60dbdcf2520fa3b3"></a>
## `dom_html_frame_set_element_get_cols`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_frame_set_element` | — |
| `cols` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_set_element_get_cols ( dom_html_frame_set_element * ele , dom_string * * cols )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_set_element_get_cols`](../document.lm2#L29692):**

```lm2
document\dom\libdom\dom_html_frame_set_element_get_cols(input_ele input_cols)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frameset_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11dbe57f0d2cd84b"></a>
## `dom_html_frame_set_element_get_rows`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_frame_set_element` | — |
| `rows` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_set_element_get_rows ( dom_html_frame_set_element * element , dom_string * * rows )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_set_element_get_rows`](../document.lm2#L29703):**

```lm2
document\dom\libdom\dom_html_frame_set_element_get_rows(input_element input_rows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frameset_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50adab5fbbfd110c"></a>
## `dom_html_frame_set_element_set_cols`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_frame_set_element` | — |
| `cols` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_set_element_set_cols ( dom_html_frame_set_element * ele , dom_string * cols )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_set_element_set_cols`](../document.lm2#L29669):**

```lm2
document\dom\libdom\dom_html_frame_set_element_set_cols(input_ele input_cols)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frameset_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9545585bb9ffce9a"></a>
## `dom_html_frame_set_element_set_rows`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_frame_set_element` | — |
| `rows` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_frame_set_element_set_rows ( dom_html_frame_set_element * element , dom_string * rows )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_frame_set_element_set_rows`](../document.lm2#L29680):**

```lm2
document\dom\libdom\dom_html_frame_set_element_set_rows(input_element input_rows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_frameset_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c6774ccef3fffde"></a>
## `dom_html_head_element_get_profile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_html_head_element` | — |
| `profile` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_head_element_get_profile ( struct dom_html_head_element * element , dom_string * * profile )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_head_element_get_profile`](../document.lm2#L35749):**

```lm2
document\dom\libdom\dom_html_head_element_get_profile(input_element input_profile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_head_element.h:15](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_head_element.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_85027bce02526144"></a>
## `dom_html_head_element_set_profile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_html_head_element` | — |
| `profile` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_head_element_set_profile ( struct dom_html_head_element * element , dom_string * profile )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_head_element_set_profile`](../document.lm2#L35737):**

```lm2
document\dom\libdom\dom_html_head_element_set_profile(input_element input_profile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_head_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_head_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d1656782be4e8c1"></a>
## `dom_html_heading_element_get_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_heading_element` | — |
| `align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_heading_element_get_align ( dom_html_heading_element * element , dom_string * * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_heading_element_get_align`](../document.lm2#L29727):**

```lm2
document\dom\libdom\dom_html_heading_element_get_align(input_element input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_heading_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_heading_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a7a6024aa0629e6"></a>
## `dom_html_heading_element_set_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_heading_element` | — |
| `align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_heading_element_set_align ( dom_html_heading_element * element , dom_string * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_heading_element_set_align`](../document.lm2#L29715):**

```lm2
document\dom\libdom\dom_html_heading_element_set_align(input_element input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_heading_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_heading_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1abaed40a53ea318"></a>
## `dom_html_hr_element_get_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_hr_element` | — |
| `align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_hr_element_get_align ( dom_html_hr_element * element , dom_string * * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_hr_element_get_align`](../document.lm2#L29812):**

```lm2
document\dom\libdom\dom_html_hr_element_get_align(input_element input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_hr_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2bff823caddce32d"></a>
## `dom_html_hr_element_get_no_shade`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_hr_element` | object dom_html_hr_element |
| `no_shade` | `@native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_hr_element_get_no_shade ( dom_html_hr_element * ele , bool * no_shade )
```

Получите свойство no_shade.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_hr_element_get_no_shade`](../document.lm2#L29789):**

```lm2
document\dom\libdom\dom_html_hr_element_get_no_shade(input_ele input_no_shade)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_hr_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_hr_element.c#L87) · [html_hr_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L17)


<a id="method-capi_ec9ee0c6585beed3"></a>
## `dom_html_hr_element_get_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_hr_element` | — |
| `size` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_hr_element_get_size ( dom_html_hr_element * element , dom_string * * size )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_hr_element_get_size`](../document.lm2#L29823):**

```lm2
document\dom\libdom\dom_html_hr_element_get_size(input_element input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_hr_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12ea7eb98d1cfbc2"></a>
## `dom_html_hr_element_get_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_hr_element` | — |
| `width` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_hr_element_get_width ( dom_html_hr_element * ele , dom_string * * width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_hr_element_get_width`](../document.lm2#L29801):**

```lm2
document\dom\libdom\dom_html_hr_element_get_width(input_ele input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_hr_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6f954e5e74ae7a70"></a>
## `dom_html_hr_element_set_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_hr_element` | — |
| `align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_hr_element_set_align ( dom_html_hr_element * element , dom_string * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_hr_element_set_align`](../document.lm2#L29775):**

```lm2
document\dom\libdom\dom_html_hr_element_set_align(input_element input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_hr_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9827d1b750fce76"></a>
## `dom_html_hr_element_set_no_shade`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_hr_element` | object dom_html_hr_element |
| `no_shade` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_hr_element_set_no_shade ( dom_html_hr_element * ele , bool no_shade )
```

Установите свойство no_shade.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_hr_element_set_no_shade`](../document.lm2#L29741):**

```lm2
document\dom\libdom\dom_html_hr_element_set_no_shade(input_ele input_no_shade)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_hr_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_hr_element.c#L101) · [html_hr_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L20)


<a id="method-capi_6b2d5728f392a516"></a>
## `dom_html_hr_element_set_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_hr_element` | — |
| `size` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_hr_element_set_size ( dom_html_hr_element * ele , dom_string * size )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_hr_element_set_size`](../document.lm2#L29753):**

```lm2
document\dom\libdom\dom_html_hr_element_set_size(input_ele input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_hr_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a84edb39711baccc"></a>
## `dom_html_hr_element_set_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_hr_element` | — |
| `width` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_hr_element_set_width ( dom_html_hr_element * ele , dom_string * width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_hr_element_set_width`](../document.lm2#L29764):**

```lm2
document\dom\libdom\dom_html_hr_element_set_width(input_ele input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_hr_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b6dee0ec45cb7dc"></a>
## `dom_html_html_element_get_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_html_html_element` | — |
| `version` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_html_element_get_version ( struct dom_html_html_element * element , dom_string * * version )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_html_element_get_version`](../document.lm2#L35773):**

```lm2
document\dom\libdom\dom_html_html_element_get_version(input_element input_version)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_html_element.h:15](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_html_element.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e2c650457db8d7ed"></a>
## `dom_html_html_element_set_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@struct_dom_html_html_element` | — |
| `version` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_html_element_set_version ( struct dom_html_html_element * element , dom_string * version )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_html_element_set_version`](../document.lm2#L35761):**

```lm2
document\dom\libdom\dom_html_html_element_set_version(input_element input_version)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_html_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_html_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50cee3c4d4c2950b"></a>
## `dom_html_iframe_element_get_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_get_align ( dom_html_iframe_element * element , dom_string * * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_get_align`](../document.lm2#L29971):**

```lm2
document\dom\libdom\dom_html_iframe_element_get_align(input_element input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e9d2dc7bfb2ea65d"></a>
## `dom_html_iframe_element_get_content_document`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_iframe_element` | object dom_html_iframe_element |
| `content_document` | `@@dom_document` | Возвращенный статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_get_content_document ( dom_html_iframe_element * ele , dom_document * * content_document )
```

Получите свойство content_document.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_iframe_element_get_content_document`](../document.lm2#L29948):**

```lm2
document\dom\libdom\dom_html_iframe_element_get_content_document(input_ele input_content_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.c:199](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_iframe_element.c#L199) · [html_iframe_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L78)


<a id="method-capi_93d4605cb708bae3"></a>
## `dom_html_iframe_element_get_frame_border`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `frame_border` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_get_frame_border ( dom_html_iframe_element * element , dom_string * * frame_border )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_get_frame_border`](../document.lm2#L29982):**

```lm2
document\dom\libdom\dom_html_iframe_element_get_frame_border(input_element input_frame_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1447aa2fc6f5762b"></a>
## `dom_html_iframe_element_get_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `height` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_get_height ( dom_html_iframe_element * element , dom_string * * height )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_get_height`](../document.lm2#L29993):**

```lm2
document\dom\libdom\dom_html_iframe_element_get_height(input_element input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_810188a857e656bb"></a>
## `dom_html_iframe_element_get_long_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_iframe_element` | — |
| `long_desc` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_get_long_desc ( dom_html_iframe_element * ele , dom_string * * long_desc )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_get_long_desc`](../document.lm2#L29960):**

```lm2
document\dom\libdom\dom_html_iframe_element_get_long_desc(input_ele input_long_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bd33570d632c5bb7"></a>
## `dom_html_iframe_element_get_margin_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `margin_height` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_get_margin_height ( dom_html_iframe_element * element , dom_string * * margin_height )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_get_margin_height`](../document.lm2#L30004):**

```lm2
document\dom\libdom\dom_html_iframe_element_get_margin_height(input_element input_margin_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4ad5a8355bccb5f"></a>
## `dom_html_iframe_element_get_margin_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `margin_width` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_get_margin_width ( dom_html_iframe_element * element , dom_string * * margin_width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_get_margin_width`](../document.lm2#L30015):**

```lm2
document\dom\libdom\dom_html_iframe_element_get_margin_width(input_element input_margin_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb5a418e38a6c4dc"></a>
## `dom_html_iframe_element_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `name` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_get_name ( dom_html_iframe_element * element , dom_string * * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_get_name`](../document.lm2#L30026):**

```lm2
document\dom\libdom\dom_html_iframe_element_get_name(input_element input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_88e8cb1cd59e35c6"></a>
## `dom_html_iframe_element_get_scrolling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `scrolling` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_get_scrolling ( dom_html_iframe_element * element , dom_string * * scrolling )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_get_scrolling`](../document.lm2#L30037):**

```lm2
document\dom\libdom\dom_html_iframe_element_get_scrolling(input_element input_scrolling)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_048b0649a5b819b4"></a>
## `dom_html_iframe_element_get_src`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `src` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_get_src ( dom_html_iframe_element * element , dom_string * * src )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_get_src`](../document.lm2#L30048):**

```lm2
document\dom\libdom\dom_html_iframe_element_get_src(input_element input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c05700b3c33bb5db"></a>
## `dom_html_iframe_element_get_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `width` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_get_width ( dom_html_iframe_element * element , dom_string * * width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_get_width`](../document.lm2#L30059):**

```lm2
document\dom\libdom\dom_html_iframe_element_get_width(input_element input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a6359f6226d10801"></a>
## `dom_html_iframe_element_set_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_set_align ( dom_html_iframe_element * element , dom_string * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_set_align`](../document.lm2#L29846):**

```lm2
document\dom\libdom\dom_html_iframe_element_set_align(input_element input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1feda9872e30cb5"></a>
## `dom_html_iframe_element_set_frame_border`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `frame_border` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_set_frame_border ( dom_html_iframe_element * element , dom_string * frame_border )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_set_frame_border`](../document.lm2#L29857):**

```lm2
document\dom\libdom\dom_html_iframe_element_set_frame_border(input_element input_frame_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28f2d2b90243a398"></a>
## `dom_html_iframe_element_set_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `height` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_set_height ( dom_html_iframe_element * element , dom_string * height )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_set_height`](../document.lm2#L29868):**

```lm2
document\dom\libdom\dom_html_iframe_element_set_height(input_element input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe3c955b486c20e4"></a>
## `dom_html_iframe_element_set_long_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_iframe_element` | — |
| `long_desc` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_set_long_desc ( dom_html_iframe_element * ele , dom_string * long_desc )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_set_long_desc`](../document.lm2#L29835):**

```lm2
document\dom\libdom\dom_html_iframe_element_set_long_desc(input_ele input_long_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a5b74775b0491fe4"></a>
## `dom_html_iframe_element_set_margin_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `margin_height` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_set_margin_height ( dom_html_iframe_element * element , dom_string * margin_height )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_set_margin_height`](../document.lm2#L29879):**

```lm2
document\dom\libdom\dom_html_iframe_element_set_margin_height(input_element input_margin_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_64a5e0daeb352054"></a>
## `dom_html_iframe_element_set_margin_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `margin_width` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_set_margin_width ( dom_html_iframe_element * element , dom_string * margin_width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_set_margin_width`](../document.lm2#L29890):**

```lm2
document\dom\libdom\dom_html_iframe_element_set_margin_width(input_element input_margin_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_87781663236e25e8"></a>
## `dom_html_iframe_element_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `name` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_set_name ( dom_html_iframe_element * element , dom_string * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_set_name`](../document.lm2#L29901):**

```lm2
document\dom\libdom\dom_html_iframe_element_set_name(input_element input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3c3201529f8a0d5"></a>
## `dom_html_iframe_element_set_scrolling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `scrolling` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_set_scrolling ( dom_html_iframe_element * element , dom_string * scrolling )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_set_scrolling`](../document.lm2#L29912):**

```lm2
document\dom\libdom\dom_html_iframe_element_set_scrolling(input_element input_scrolling)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70ef1e8a7c10e6b0"></a>
## `dom_html_iframe_element_set_src`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `src` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_set_src ( dom_html_iframe_element * element , dom_string * src )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_set_src`](../document.lm2#L29923):**

```lm2
document\dom\libdom\dom_html_iframe_element_set_src(input_element input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_027d2b6b63600135"></a>
## `dom_html_iframe_element_set_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_iframe_element` | — |
| `width` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_iframe_element_set_width ( dom_html_iframe_element * element , dom_string * width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_iframe_element_set_width`](../document.lm2#L29934):**

```lm2
document\dom\libdom\dom_html_iframe_element_set_width(input_element input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_iframe_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e59ab68e8ad3d79"></a>
## `dom_html_image_element_get_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_get_align ( dom_html_image_element * image , dom_string * * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_get_align`](../document.lm2#L30267):**

```lm2
document\dom\libdom\dom_html_image_element_get_align(input_image input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_270ae065e89b3a5f"></a>
## `dom_html_image_element_get_alt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `alt` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_get_alt ( dom_html_image_element * image , dom_string * * alt )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_get_alt`](../document.lm2#L30278):**

```lm2
document\dom\libdom\dom_html_image_element_get_alt(input_image input_alt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d67268888aa1406d"></a>
## `dom_html_image_element_get_border`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `border` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_get_border ( dom_html_image_element * image , dom_string * * border )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_get_border`](../document.lm2#L30289):**

```lm2
document\dom\libdom\dom_html_image_element_get_border(input_image input_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5dbd08a5802f8f0"></a>
## `dom_html_image_element_get_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `height` | `@dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_get_height ( dom_html_image_element * image , dom_ulong * height )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_get_height`](../document.lm2#L30208):**

```lm2
document\dom\libdom\dom_html_image_element_get_height(input_image input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70628f97947afbf0"></a>
## `dom_html_image_element_get_hspace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `hspace` | `@dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_get_hspace ( dom_html_image_element * image , dom_ulong * hspace )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_get_hspace`](../document.lm2#L30219):**

```lm2
document\dom\libdom\dom_html_image_element_get_hspace(input_image input_hspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6bfc9964ffe6aa22"></a>
## `dom_html_image_element_get_is_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_image_element` | object dom_html_image_element |
| `is_map` | `@native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_get_is_map ( dom_html_image_element * ele , bool * is_map )
```

Получите свойство is_map.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_image_element_get_is_map`](../document.lm2#L30255):**

```lm2
document\dom\libdom\dom_html_image_element_get_is_map(input_ele input_is_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.c:252](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_image_element.c#L252) · [html_image_element.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L86)


<a id="method-capi_6a9bfbc1f91a6289"></a>
## `dom_html_image_element_get_long_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `long_desc` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_get_long_desc ( dom_html_image_element * image , dom_string * * long_desc )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_get_long_desc`](../document.lm2#L30300):**

```lm2
document\dom\libdom\dom_html_image_element_get_long_desc(input_image input_long_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1bcc6c8a1584e411"></a>
## `dom_html_image_element_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `name` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_get_name ( dom_html_image_element * image , dom_string * * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_get_name`](../document.lm2#L30311):**

```lm2
document\dom\libdom\dom_html_image_element_get_name(input_image input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7fbd190f9ffd8440"></a>
## `dom_html_image_element_get_src`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `src` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_get_src ( dom_html_image_element * image , dom_string * * src )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_get_src`](../document.lm2#L30322):**

```lm2
document\dom\libdom\dom_html_image_element_get_src(input_image input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2356923ddb028de1"></a>
## `dom_html_image_element_get_use_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `use_map` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_get_use_map ( dom_html_image_element * image , dom_string * * use_map )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_get_use_map`](../document.lm2#L30333):**

```lm2
document\dom\libdom\dom_html_image_element_get_use_map(input_image input_use_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_657f2fa93ffc765c"></a>
## `dom_html_image_element_get_vspace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `vspace` | `@dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_get_vspace ( dom_html_image_element * image , dom_ulong * vspace )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_get_vspace`](../document.lm2#L30230):**

```lm2
document\dom\libdom\dom_html_image_element_get_vspace(input_image input_vspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3b29c50e550657ae"></a>
## `dom_html_image_element_get_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `width` | `@dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_get_width ( dom_html_image_element * image , dom_ulong * width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_get_width`](../document.lm2#L30241):**

```lm2
document\dom\libdom\dom_html_image_element_get_width(input_image input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e829e32044e877d7"></a>
## `dom_html_image_element_set_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_set_align ( dom_html_image_element * image , dom_string * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_set_align`](../document.lm2#L30130):**

```lm2
document\dom\libdom\dom_html_image_element_set_align(input_image input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_873a69dfdc8a3147"></a>
## `dom_html_image_element_set_alt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `alt` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_set_alt ( dom_html_image_element * image , dom_string * alt )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_set_alt`](../document.lm2#L30141):**

```lm2
document\dom\libdom\dom_html_image_element_set_alt(input_image input_alt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c35775acd8e41df"></a>
## `dom_html_image_element_set_border`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `border` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_set_border ( dom_html_image_element * image , dom_string * border )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_set_border`](../document.lm2#L30152):**

```lm2
document\dom\libdom\dom_html_image_element_set_border(input_image input_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6271f66bb712f65f"></a>
## `dom_html_image_element_set_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `height` | `dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_set_height ( dom_html_image_element * image , dom_ulong height )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_set_height`](../document.lm2#L30071):**

```lm2
document\dom\libdom\dom_html_image_element_set_height(input_image input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f17c7e3146e84d0"></a>
## `dom_html_image_element_set_hspace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `hspace` | `dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_set_hspace ( dom_html_image_element * image , dom_ulong hspace )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_set_hspace`](../document.lm2#L30082):**

```lm2
document\dom\libdom\dom_html_image_element_set_hspace(input_image input_hspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49c47008ed6c8ad9"></a>
## `dom_html_image_element_set_is_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_image_element` | object dom_html_image_element |
| `is_map` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_set_is_map ( dom_html_image_element * ele , bool is_map )
```

Установите свойство is_map.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_image_element_set_is_map`](../document.lm2#L30118):**

```lm2
document\dom\libdom\dom_html_image_element_set_is_map(input_ele input_is_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.c:266](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_image_element.c#L266) · [html_image_element.h:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L89)


<a id="method-capi_44fe7d51fb490555"></a>
## `dom_html_image_element_set_long_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `long_desc` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_set_long_desc ( dom_html_image_element * image , dom_string * long_desc )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_set_long_desc`](../document.lm2#L30163):**

```lm2
document\dom\libdom\dom_html_image_element_set_long_desc(input_image input_long_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52d897eb37042889"></a>
## `dom_html_image_element_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `name` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_set_name ( dom_html_image_element * image , dom_string * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_set_name`](../document.lm2#L30174):**

```lm2
document\dom\libdom\dom_html_image_element_set_name(input_image input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c360c6e7ccb9466"></a>
## `dom_html_image_element_set_src`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `src` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_set_src ( dom_html_image_element * image , dom_string * src )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_set_src`](../document.lm2#L30185):**

```lm2
document\dom\libdom\dom_html_image_element_set_src(input_image input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ba920c62b60384cb"></a>
## `dom_html_image_element_set_use_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `use_map` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_set_use_map ( dom_html_image_element * image , dom_string * use_map )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_set_use_map`](../document.lm2#L30196):**

```lm2
document\dom\libdom\dom_html_image_element_set_use_map(input_image input_use_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9fac7d69d80931e"></a>
## `dom_html_image_element_set_vspace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `vspace` | `dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_set_vspace ( dom_html_image_element * image , dom_ulong vspace )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_set_vspace`](../document.lm2#L30093):**

```lm2
document\dom\libdom\dom_html_image_element_set_vspace(input_image input_vspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:77](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bf01553d280e449b"></a>
## `dom_html_image_element_set_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@dom_html_image_element` | — |
| `width` | `dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_image_element_set_width ( dom_html_image_element * image , dom_ulong width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_image_element_set_width`](../document.lm2#L30104):**

```lm2
document\dom\libdom\dom_html_image_element_set_width(input_image input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_image_element.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55465c380e16d950"></a>
## `dom_html_input_element_blur`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_input_element` | object формы |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_blur ( dom_html_input_element * ele )
```

Размытие этого элемента управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_input_element_blur`](../document.lm2#L36552):**

```lm2
document\dom\libdom\dom_html_input_element_blur(input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:463](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L463) · [html_input_element.h:122](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L122)


<a id="method-capi_f5814ba39534c6c3"></a>
## `dom_html_input_element_click`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_input_element` | object формы |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_click ( dom_html_input_element * ele )
```

Нажмите на этот элемент управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_input_element_click`](../document.lm2#L36559):**

```lm2
document\dom\libdom\dom_html_input_element_click(input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:523](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L523) · [html_input_element.h:125](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L125)


<a id="method-capi_6786063f49a1ee52"></a>
## `dom_html_input_element_focus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_input_element` | object формы |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_focus ( dom_html_input_element * ele )
```

Сосредоточьте этот элемент управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_input_element_focus`](../document.lm2#L36566):**

```lm2
document\dom\libdom\dom_html_input_element_focus(input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:483](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L483) · [html_input_element.h:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L123)


<a id="method-capi_7ca57ad5a28fb272"></a>
## `dom_html_input_element_get_accept`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `accept` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_accept ( dom_html_input_element * input , dom_string * * accept )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_get_accept`](../document.lm2#L30612):**

```lm2
document\dom\libdom\dom_html_input_element_get_accept(input_input input_accept)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7153e33a136344b7"></a>
## `dom_html_input_element_get_access_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `access_key` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_access_key ( dom_html_input_element * input , dom_string * * access_key )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_get_access_key`](../document.lm2#L30623):**

```lm2
document\dom\libdom\dom_html_input_element_get_access_key(input_input input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_390a8211bc3367d0"></a>
## `dom_html_input_element_get_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_align ( dom_html_input_element * input , dom_string * * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_get_align`](../document.lm2#L30634):**

```lm2
document\dom\libdom\dom_html_input_element_get_align(input_input input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_18f02fae6dd59242"></a>
## `dom_html_input_element_get_alt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `alt` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_alt ( dom_html_input_element * input , dom_string * * alt )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_get_alt`](../document.lm2#L30645):**

```lm2
document\dom\libdom\dom_html_input_element_get_alt(input_input input_alt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_382893322c54de57"></a>
## `dom_html_input_element_get_checked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | object dom_html_input_element |
| `checked` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_checked ( dom_html_input_element * input , bool * checked )
```

Получить проверенное имущество

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_input_element_get_checked`](../document.lm2#L30549):**

```lm2
document\dom\libdom\dom_html_input_element_get_checked(input_input input_checked)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:159](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L159) · [html_input_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L59)


<a id="method-capi_6d67032cc2a46a01"></a>
## `dom_html_input_element_get_default_checked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | object dom_html_input_element |
| `default_checked` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_default_checked ( dom_html_input_element * input , bool * default_checked )
```

Получите свойство defaultChecked.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_input_element_get_default_checked`](../document.lm2#L30562):**

```lm2
document\dom\libdom\dom_html_input_element_get_default_checked(input_input input_default_checked)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:232](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L232) · [html_input_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L26)


<a id="method-capi_7fda0491e39f2897"></a>
## `dom_html_input_element_get_default_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | object dom_html_input_element |
| `default_value` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_default_value ( dom_html_input_element * input , dom_string * * default_value )
```

Получите свойство defaultValue.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_input_element_get_default_value`](../document.lm2#L30658):**

```lm2
document\dom\libdom\dom_html_input_element_get_default_value(input_input input_default_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:192](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L192) · [html_input_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L20)


<a id="method-capi_2cd56a0038463e07"></a>
## `dom_html_input_element_get_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | object dom_html_input_element |
| `disabled` | `@native_bool` | Возвращенный статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_disabled ( dom_html_input_element * input , bool * disabled )
```

Получить инвалидное имущество

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_input_element_get_disabled`](../document.lm2#L30575):**

```lm2
document\dom\libdom\dom_html_input_element_get_disabled(input_input input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:103](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L103) · [html_input_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L65)


<a id="method-capi_0d3f24070fdf8bbb"></a>
## `dom_html_input_element_get_form`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `form` | `@@dom_html_form_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_form ( dom_html_input_element * input , dom_html_form_element * * form )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_get_form`](../document.lm2#L30600):**

```lm2
document\dom\libdom\dom_html_input_element_get_form(input_input input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8b4940db58b1269"></a>
## `dom_html_input_element_get_max_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `max_length` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_max_length ( dom_html_input_element * input , int32_t * max_length )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_get_max_length`](../document.lm2#L30524):**

```lm2
document\dom\libdom\dom_html_input_element_get_max_length(input_input input_max_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e9c637c65ca4e62b"></a>
## `dom_html_input_element_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `name` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_name ( dom_html_input_element * input , dom_string * * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_get_name`](../document.lm2#L30669):**

```lm2
document\dom\libdom\dom_html_input_element_get_name(input_input input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:77](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ede9d40d39a46322"></a>
## `dom_html_input_element_get_read_only`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | object dom_html_input_element |
| `read_only` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_read_only ( dom_html_input_element * input , bool * read_only )
```

Получите свойство readOnly.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_input_element_get_read_only`](../document.lm2#L30588):**

```lm2
document\dom\libdom\dom_html_input_element_get_read_only(input_input input_read_only)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:131](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L131) · [html_input_element.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L83)


<a id="method-capi_ebd2ef10d7ef2f3d"></a>
## `dom_html_input_element_get_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `size` | `@dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_size ( dom_html_input_element * input , dom_ulong * size )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_get_size`](../document.lm2#L30512):**

```lm2
document\dom\libdom\dom_html_input_element_get_size(input_input input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6c7d45c526673c73"></a>
## `dom_html_input_element_get_src`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `src` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_src ( dom_html_input_element * input , dom_string * * src )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_get_src`](../document.lm2#L30680):**

```lm2
document\dom\libdom\dom_html_input_element_get_src(input_input input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_722e2265af08847f"></a>
## `dom_html_input_element_get_tab_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `tab_index` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_tab_index ( dom_html_input_element * input , int32_t * tab_index )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_get_tab_index`](../document.lm2#L30535):**

```lm2
document\dom\libdom\dom_html_input_element_get_tab_index(input_input input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8455057e974dcab1"></a>
## `dom_html_input_element_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `type` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_type ( dom_html_input_element * input , dom_string * * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_get_type`](../document.lm2#L30691):**

```lm2
document\dom\libdom\dom_html_input_element_get_type(input_input input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:107](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_401414b6842cf83e"></a>
## `dom_html_input_element_get_use_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `use_map` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_use_map ( dom_html_input_element * input , dom_string * * use_map )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_get_use_map`](../document.lm2#L30702):**

```lm2
document\dom\libdom\dom_html_input_element_get_use_map(input_input input_use_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ef69e3801d2bf568"></a>
## `dom_html_input_element_get_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `value` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_get_value ( dom_html_input_element * input , dom_string * * value )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_get_value`](../document.lm2#L30713):**

```lm2
document\dom\libdom\dom_html_input_element_get_value(input_input input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:116](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L116)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0cdcd96195f1c242"></a>
## `dom_html_input_element_select`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_input_element` | object формы |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_select ( dom_html_input_element * ele )
```

Выберите этот элемент управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_input_element_select`](../document.lm2#L36573):**

```lm2
document\dom\libdom\dom_html_input_element_select(input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:503](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L503) · [html_input_element.h:124](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L124)


<a id="method-capi_676c5496b7514b67"></a>
## `dom_html_input_element_set_accept`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `accept` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_set_accept ( dom_html_input_element * input , dom_string * accept )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_set_accept`](../document.lm2#L30410):**

```lm2
document\dom\libdom\dom_html_input_element_set_accept(input_input input_accept)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_36d7faa55b8e6f22"></a>
## `dom_html_input_element_set_access_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `access_key` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_set_access_key ( dom_html_input_element * input , dom_string * access_key )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_set_access_key`](../document.lm2#L30421):**

```lm2
document\dom\libdom\dom_html_input_element_set_access_key(input_input input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_482d13d40748a60b"></a>
## `dom_html_input_element_set_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_set_align ( dom_html_input_element * input , dom_string * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_set_align`](../document.lm2#L30432):**

```lm2
document\dom\libdom\dom_html_input_element_set_align(input_input input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d966aa62c648f77"></a>
## `dom_html_input_element_set_alt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `alt` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_set_alt ( dom_html_input_element * input , dom_string * alt )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_set_alt`](../document.lm2#L30443):**

```lm2
document\dom\libdom\dom_html_input_element_set_alt(input_input input_alt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2425e0d08692d18a"></a>
## `dom_html_input_element_set_checked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | object dom_html_input_element |
| `checked` | `native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_set_checked ( dom_html_input_element * input , bool checked )
```

Установить проверенное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_input_element_set_checked`](../document.lm2#L30359):**

```lm2
document\dom\libdom\dom_html_input_element_set_checked(input_input input_checked)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:178](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L178) · [html_input_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L62)


<a id="method-capi_2ec129e88aa6052e"></a>
## `dom_html_input_element_set_default_checked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | object dom_html_input_element |
| `default_checked` | `native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_set_default_checked ( dom_html_input_element * input , bool default_checked )
```

Установите свойство defaultChecked.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_input_element_set_default_checked`](../document.lm2#L30372):**

```lm2
document\dom\libdom\dom_html_input_element_set_default_checked(input_input input_default_checked)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L247) · [html_input_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L29)


<a id="method-capi_8f4bc41b617746d9"></a>
## `dom_html_input_element_set_default_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | object dom_html_input_element |
| `default_value` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_set_default_value ( dom_html_input_element * input , dom_string * default_value )
```

Установите свойство defaultValue.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_input_element_set_default_value`](../document.lm2#L30456):**

```lm2
document\dom\libdom\dom_html_input_element_set_default_value(input_input input_default_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:210](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L210) · [html_input_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L23)


<a id="method-capi_931ef66083aee89a"></a>
## `dom_html_input_element_set_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | object dom_html_input_element |
| `disabled` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_set_disabled ( dom_html_input_element * input , bool disabled )
```

Установить отключенное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_input_element_set_disabled`](../document.lm2#L30385):**

```lm2
document\dom\libdom\dom_html_input_element_set_disabled(input_input input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:117](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L117) · [html_input_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L68)


<a id="method-capi_4758bbbf1a5d2fb2"></a>
## `dom_html_input_element_set_max_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `max_length` | `uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_set_max_length ( dom_html_input_element * input , uint32_t max_length )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_set_max_length`](../document.lm2#L30725):**

```lm2
document\dom\libdom\dom_html_input_element_set_max_length(input_input input_max_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b902b24ebb479cfd"></a>
## `dom_html_input_element_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `name` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_set_name ( dom_html_input_element * input , dom_string * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_set_name`](../document.lm2#L30467):**

```lm2
document\dom\libdom\dom_html_input_element_set_name(input_input input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33674863fbfd973e"></a>
## `dom_html_input_element_set_read_only`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | object dom_html_input_element |
| `read_only` | `native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_set_read_only ( dom_html_input_element * input , bool read_only )
```

Установите свойство readOnly.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_input_element_set_read_only`](../document.lm2#L30398):**

```lm2
document\dom\libdom\dom_html_input_element_set_read_only(input_input input_read_only)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.c:145](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L145) · [html_input_element.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L86)


<a id="method-capi_d638dec61d6b0114"></a>
## `dom_html_input_element_set_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `size` | `dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_set_size ( dom_html_input_element * input , dom_ulong size )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_set_size`](../document.lm2#L30345):**

```lm2
document\dom\libdom\dom_html_input_element_set_size(input_input input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L92)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b69e9358d3491e7"></a>
## `dom_html_input_element_set_src`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `src` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_set_src ( dom_html_input_element * input , dom_string * src )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_set_src`](../document.lm2#L30478):**

```lm2
document\dom\libdom\dom_html_input_element_set_src(input_input input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:98](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_801c60260a23a4a3"></a>
## `dom_html_input_element_set_tab_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `tab_index` | `uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_set_tab_index ( dom_html_input_element * input , uint32_t tab_index )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_set_tab_index`](../document.lm2#L30736):**

```lm2
document\dom\libdom\dom_html_input_element_set_tab_index(input_input input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b16655879bbcc0ce"></a>
## `dom_html_input_element_set_use_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `use_map` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_set_use_map ( dom_html_input_element * input , dom_string * use_map )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_set_use_map`](../document.lm2#L30489):**

```lm2
document\dom\libdom\dom_html_input_element_set_use_map(input_input input_use_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:113](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3eeed90a8ad2a9a5"></a>
## `dom_html_input_element_set_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@dom_html_input_element` | — |
| `value` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_input_element_set_value ( dom_html_input_element * input , dom_string * value )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_input_element_set_value`](../document.lm2#L30500):**

```lm2
document\dom\libdom\dom_html_input_element_set_value(input_input input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_input_element.h:119](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47daf23bcb4b4c70"></a>
## `dom_html_isindex_element_get_form`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_isindex_element` | dom_html_isindex_element |
| `form` | `@@struct_dom_html_form_element` | Элемент формы |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_isindex_element_get_form ( dom_html_isindex_element * ele , struct dom_html_form_element * * form )
```

Получить элемент формы, содержащий этот элемент

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom_html_isindex_element_get_form`](../document.lm2#L30774):**

```lm2
document\dom\libdom\dom_html_isindex_element_get_form(input_ele input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_isindex_element.c:188](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_isindex_element.c#L188) · [html_isindex_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_isindex_element.h#L23)


<a id="method-capi_9293c2578e0adf88"></a>
## `dom_html_isindex_element_get_prompt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_isindex_element` | — |
| `prompt` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_isindex_element_get_prompt ( dom_html_isindex_element * ele , dom_string * * prompt )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_isindex_element_get_prompt`](../document.lm2#L30760):**

```lm2
document\dom\libdom\dom_html_isindex_element_get_prompt(input_ele input_prompt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_isindex_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_isindex_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2f515a745ad74de"></a>
## `dom_html_isindex_element_set_prompt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_isindex_element` | — |
| `prompt` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_isindex_element_set_prompt ( dom_html_isindex_element * ele , dom_string * prompt )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_isindex_element_set_prompt`](../document.lm2#L30748):**

```lm2
document\dom\libdom\dom_html_isindex_element_set_prompt(input_ele input_prompt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_isindex_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_isindex_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8be4cbea49bd8977"></a>
## `dom_html_label_element_get_access_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_label_element` | — |
| `access_key` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_label_element_get_access_key ( dom_html_label_element * ele , dom_string * * access_key )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_label_element_get_access_key`](../document.lm2#L30823):**

```lm2
document\dom\libdom\dom_html_label_element_get_access_key(input_ele input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_label_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b42e50bc2d8e7d76"></a>
## `dom_html_label_element_get_form`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_label_element` | object dom_html_label_element |
| `form` | `@@dom_html_form_element` | Возвращенный object dom_htmlform_element. |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_label_element_get_form ( dom_html_label_element * ele , dom_html_form_element * * form )
```

Получите object dom_html_form_element.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_label_element_get_form`](../document.lm2#L30811):**

```lm2
document\dom\libdom\dom_html_label_element_get_form(input_ele input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_label_element.c:145](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_label_element.c#L145) · [html_label_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L29)


<a id="method-capi_21dc87df11428144"></a>
## `dom_html_label_element_get_html_for`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_label_element` | — |
| `html_for` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_label_element_get_html_for ( dom_html_label_element * ele , dom_string * * html_for )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_label_element_get_html_for`](../document.lm2#L30834):**

```lm2
document\dom\libdom\dom_html_label_element_get_html_for(input_ele input_html_for)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_label_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_726bcc992c9cba30"></a>
## `dom_html_label_element_set_access_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_label_element` | — |
| `access_key` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_label_element_set_access_key ( dom_html_label_element * ele , dom_string * access_key )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_label_element_set_access_key`](../document.lm2#L30786):**

```lm2
document\dom\libdom\dom_html_label_element_set_access_key(input_ele input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_label_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9665f8ece46a1e88"></a>
## `dom_html_label_element_set_html_for`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_label_element` | — |
| `html_for` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_label_element_set_html_for ( dom_html_label_element * ele , dom_string * html_for )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_label_element_set_html_for`](../document.lm2#L30797):**

```lm2
document\dom\libdom\dom_html_label_element_set_html_for(input_ele input_html_for)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_label_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b409000bba9f9df5"></a>
## `dom_html_legend_element_get_access_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_legend_element` | — |
| `access_key` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_legend_element_get_access_key ( dom_html_legend_element * element , dom_string * * access_key )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_legend_element_get_access_key`](../document.lm2#L30883):**

```lm2
document\dom\libdom\dom_html_legend_element_get_access_key(input_element input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_legend_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e46ffbce9863e02a"></a>
## `dom_html_legend_element_get_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_legend_element` | — |
| `align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_legend_element_get_align ( dom_html_legend_element * element , dom_string * * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_legend_element_get_align`](../document.lm2#L30894):**

```lm2
document\dom\libdom\dom_html_legend_element_get_align(input_element input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_legend_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c64015770f9fc4ec"></a>
## `dom_html_legend_element_get_form`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_legend_element` | object dom_html_legend_element |
| `form` | `@@dom_html_form_element` | Возвращенный object dom_html_form_element. |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_legend_element_get_form ( dom_html_legend_element * ele , dom_html_form_element * * form )
```

Получите object dom_html_form_element.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_legend_element_get_form`](../document.lm2#L30871):**

```lm2
document\dom\libdom\dom_html_legend_element_get_form(input_ele input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_legend_element.c:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_legend_element.c#L89) · [html_legend_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L19)


<a id="method-capi_70b2d557b411a381"></a>
## `dom_html_legend_element_set_access_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_legend_element` | — |
| `access_key` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_legend_element_set_access_key ( dom_html_legend_element * element , dom_string * access_key )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_legend_element_set_access_key`](../document.lm2#L30857):**

```lm2
document\dom\libdom\dom_html_legend_element_set_access_key(input_element input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_legend_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_36d3b3942eee1b96"></a>
## `dom_html_legend_element_set_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_legend_element` | — |
| `align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_legend_element_set_align ( dom_html_legend_element * ele , dom_string * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_legend_element_set_align`](../document.lm2#L30846):**

```lm2
document\dom\libdom\dom_html_legend_element_set_align(input_ele input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_legend_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb6078bd07e44dbf"></a>
## `dom_html_li_element_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_li_element` | — |
| `type` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_li_element_get_type ( dom_html_li_element * ele , dom_string * * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_li_element_get_type`](../document.lm2#L30944):**

```lm2
document\dom\libdom\dom_html_li_element_get_type(input_ele input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_li_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_li_element.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0521480ab0582fd7"></a>
## `dom_html_li_element_get_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_li_element` | object dom_html_li_element |
| `value` | `@dom_long` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_li_element_get_value ( dom_html_li_element * ele , dom_long * value )
```

Получить значение свойства

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_li_element_get_value`](../document.lm2#L30920):**

```lm2
document\dom\libdom\dom_html_li_element_get_value(input_ele input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_li_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_li_element.c#L87) · [html_li_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_li_element.h#L19)


<a id="method-capi_2cab307926b1f108"></a>
## `dom_html_li_element_set_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_li_element` | — |
| `type` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_li_element_set_type ( dom_html_li_element * ele , dom_string * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_li_element_set_type`](../document.lm2#L30932):**

```lm2
document\dom\libdom\dom_html_li_element_set_type(input_ele input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_li_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_li_element.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c1556691d23648a"></a>
## `dom_html_li_element_set_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_li_element` | object dom_html_li_element |
| `value` | `dom_long` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_li_element_set_value ( dom_html_li_element * ele , dom_long value )
```

Установите значение свойства

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_li_element_set_value`](../document.lm2#L30907):**

```lm2
document\dom\libdom\dom_html_li_element_set_value(input_ele input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_li_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_li_element.c#L99) · [html_li_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_li_element.h#L22)


<a id="method-capi_ceb51e58f3a0c9b8"></a>
## `dom_html_link_element_get_charset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | — |
| `charset` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_get_charset ( dom_html_link_element * ele , dom_string * * charset )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_link_element_get_charset`](../document.lm2#L31073):**

```lm2
document\dom\libdom\dom_html_link_element_get_charset(input_ele input_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7da1ed8c9cd5c8e6"></a>
## `dom_html_link_element_get_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | object dom_html_link_element |
| `disabled` | `@native_bool` | Возвращенный статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_get_disabled ( dom_html_link_element * ele , bool * disabled )
```

Получить инвалидное имущество

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_link_element_get_disabled`](../document.lm2#L31061):**

```lm2
document\dom\libdom\dom_html_link_element_get_disabled(input_ele input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.c:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_link_element.c#L88) · [html_link_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L17)


<a id="method-capi_2a5d5be5f32e7f01"></a>
## `dom_html_link_element_get_href`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | — |
| `href` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_get_href ( dom_html_link_element * ele , dom_string * * href )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_link_element_get_href`](../document.lm2#L31084):**

```lm2
document\dom\libdom\dom_html_link_element_get_href(input_ele input_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52919d4f14701941"></a>
## `dom_html_link_element_get_hreflang`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | — |
| `hreflang` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_get_hreflang ( dom_html_link_element * ele , dom_string * * hreflang )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_link_element_get_hreflang`](../document.lm2#L31095):**

```lm2
document\dom\libdom\dom_html_link_element_get_hreflang(input_ele input_hreflang)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aefe105bb496c3de"></a>
## `dom_html_link_element_get_media`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | — |
| `media` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_get_media ( dom_html_link_element * ele , dom_string * * media )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_link_element_get_media`](../document.lm2#L31106):**

```lm2
document\dom\libdom\dom_html_link_element_get_media(input_ele input_media)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f480c82c7595279"></a>
## `dom_html_link_element_get_rel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | — |
| `rel` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_get_rel ( dom_html_link_element * ele , dom_string * * rel )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_link_element_get_rel`](../document.lm2#L31117):**

```lm2
document\dom\libdom\dom_html_link_element_get_rel(input_ele input_rel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_75dbc5adb35feaef"></a>
## `dom_html_link_element_get_rev`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | — |
| `rev` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_get_rev ( dom_html_link_element * ele , dom_string * * rev )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_link_element_get_rev`](../document.lm2#L31128):**

```lm2
document\dom\libdom\dom_html_link_element_get_rev(input_ele input_rev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c7125f17f4940eab"></a>
## `dom_html_link_element_get_target`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | — |
| `target` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_get_target ( dom_html_link_element * ele , dom_string * * target )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_link_element_get_target`](../document.lm2#L31139):**

```lm2
document\dom\libdom\dom_html_link_element_get_target(input_ele input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a1ce7a8f921027d"></a>
## `dom_html_link_element_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | — |
| `type` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_get_type ( dom_html_link_element * ele , dom_string * * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_link_element_get_type`](../document.lm2#L31150):**

```lm2
document\dom\libdom\dom_html_link_element_get_type(input_ele input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_abf16f58a7222a2f"></a>
## `dom_html_link_element_set_charset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | — |
| `charset` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_set_charset ( dom_html_link_element * ele , dom_string * charset )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_link_element_set_charset`](../document.lm2#L30970):**

```lm2
document\dom\libdom\dom_html_link_element_set_charset(input_ele input_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38a255db1e79acb2"></a>
## `dom_html_link_element_set_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | object dom_html_link_element |
| `disabled` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_set_disabled ( dom_html_link_element * ele , bool disabled )
```

Установить отключенное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_link_element_set_disabled`](../document.lm2#L30958):**

```lm2
document\dom\libdom\dom_html_link_element_set_disabled(input_ele input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.c:102](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_link_element.c#L102) · [html_link_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L20)


<a id="method-capi_38a94e49a11de336"></a>
## `dom_html_link_element_set_href`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | — |
| `href` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_set_href ( dom_html_link_element * ele , dom_string * href )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_link_element_set_href`](../document.lm2#L30981):**

```lm2
document\dom\libdom\dom_html_link_element_set_href(input_ele input_href)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96ad213cb6e9453a"></a>
## `dom_html_link_element_set_hreflang`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | — |
| `hreflang` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_set_hreflang ( dom_html_link_element * ele , dom_string * hreflang )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_link_element_set_hreflang`](../document.lm2#L30992):**

```lm2
document\dom\libdom\dom_html_link_element_set_hreflang(input_ele input_hreflang)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f1cd2519116c12fe"></a>
## `dom_html_link_element_set_media`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | — |
| `media` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_set_media ( dom_html_link_element * ele , dom_string * media )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_link_element_set_media`](../document.lm2#L31003):**

```lm2
document\dom\libdom\dom_html_link_element_set_media(input_ele input_media)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9eb0e54bab615c21"></a>
## `dom_html_link_element_set_rel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | — |
| `rel` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_set_rel ( dom_html_link_element * ele , dom_string * rel )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_link_element_set_rel`](../document.lm2#L31014):**

```lm2
document\dom\libdom\dom_html_link_element_set_rel(input_ele input_rel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a32e0766f7960cad"></a>
## `dom_html_link_element_set_rev`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | — |
| `rev` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_set_rev ( dom_html_link_element * ele , dom_string * rev )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_link_element_set_rev`](../document.lm2#L31025):**

```lm2
document\dom\libdom\dom_html_link_element_set_rev(input_ele input_rev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23b282b9bf008455"></a>
## `dom_html_link_element_set_target`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | — |
| `target` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_set_target ( dom_html_link_element * ele , dom_string * target )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_link_element_set_target`](../document.lm2#L31036):**

```lm2
document\dom\libdom\dom_html_link_element_set_target(input_ele input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_244a6647ebe9ec62"></a>
## `dom_html_link_element_set_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_link_element` | — |
| `type` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_link_element_set_type ( dom_html_link_element * ele , dom_string * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_link_element_set_type`](../document.lm2#L31047):**

```lm2
document\dom\libdom\dom_html_link_element_set_type(input_ele input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_link_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d0798b1968b3f98f"></a>
## `dom_html_map_element_get_areas`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_map_element` | object dom_html_map_element |
| `areas` | `@@dom_html_collection` | Возвращенный object dom_html_collection. |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_map_element_get_areas ( dom_html_map_element * ele , dom_html_collection * * areas )
```

Получить собственность на территории

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_map_element_get_areas`](../document.lm2#L31176):**

```lm2
document\dom\libdom\dom_html_map_element_get_areas(input_ele input_areas)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_map_element.c:205](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_map_element.c#L205) · [html_map_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L25)


<a id="method-capi_6af88a98190ca9c8"></a>
## `dom_html_map_element_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_map_element` | — |
| `name` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_map_element_get_name ( dom_html_map_element * ele , dom_string * * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_map_element_get_name`](../document.lm2#L31188):**

```lm2
document\dom\libdom\dom_html_map_element_get_name(input_ele input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_map_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cea96c66c5894016"></a>
## `dom_html_map_element_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_map_element` | — |
| `name` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_map_element_set_name ( dom_html_map_element * ele , dom_string * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_map_element_set_name`](../document.lm2#L31162):**

```lm2
document\dom\libdom\dom_html_map_element_set_name(input_ele input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_map_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31025f73f526ada3"></a>
## `dom_html_menu_element_get_compact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_menu_element` | object dom_html_menu_element |
| `compact` | `@native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_menu_element_get_compact ( dom_html_menu_element * ele , bool * compact )
```

Получите компактное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_menu_element_get_compact`](../document.lm2#L31216):**

```lm2
document\dom\libdom\dom_html_menu_element_get_compact(input_ele input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_menu_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_menu_element.c#L87) · [html_menu_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_menu_element.h#L17)


<a id="method-capi_6b3e802bbe7b39a0"></a>
## `dom_html_menu_element_set_compact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_menu_element` | object dom_html_menu_element |
| `compact` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_menu_element_set_compact ( dom_html_menu_element * ele , bool compact )
```

Установите свойство компактности

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_menu_element_set_compact`](../document.lm2#L31202):**

```lm2
document\dom\libdom\dom_html_menu_element_set_compact(input_ele input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_menu_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_menu_element.c#L101) · [html_menu_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_menu_element.h#L20)


<a id="method-capi_5af734f40497c23d"></a>
## `dom_html_meta_element_get_content`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_meta_element` | — |
| `content` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_meta_element_get_content ( dom_html_meta_element * ele , dom_string * * content )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_meta_element_get_content`](../document.lm2#L31273):**

```lm2
document\dom\libdom\dom_html_meta_element_get_content(input_ele input_content)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_meta_element.h:15](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_004bc4421db0f779"></a>
## `dom_html_meta_element_get_http_equiv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_meta_element` | — |
| `http_equiv` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_meta_element_get_http_equiv ( dom_html_meta_element * ele , dom_string * * http_equiv )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_meta_element_get_http_equiv`](../document.lm2#L31284):**

```lm2
document\dom\libdom\dom_html_meta_element_get_http_equiv(input_ele input_http_equiv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_meta_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7cbdca6dab67646a"></a>
## `dom_html_meta_element_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_meta_element` | — |
| `name` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_meta_element_get_name ( dom_html_meta_element * ele , dom_string * * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_meta_element_get_name`](../document.lm2#L31295):**

```lm2
document\dom\libdom\dom_html_meta_element_get_name(input_ele input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_meta_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eb3171381a113d44"></a>
## `dom_html_meta_element_get_scheme`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_meta_element` | — |
| `scheme` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_meta_element_get_scheme ( dom_html_meta_element * ele , dom_string * * scheme )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_meta_element_get_scheme`](../document.lm2#L31306):**

```lm2
document\dom\libdom\dom_html_meta_element_get_scheme(input_ele input_scheme)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_meta_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c119d16d02f9cb56"></a>
## `dom_html_meta_element_set_content`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_meta_element` | — |
| `content` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_meta_element_set_content ( dom_html_meta_element * ele , dom_string * content )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_meta_element_set_content`](../document.lm2#L31228):**

```lm2
document\dom\libdom\dom_html_meta_element_set_content(input_ele input_content)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_meta_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_64cab9d07cabad98"></a>
## `dom_html_meta_element_set_http_equiv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_meta_element` | — |
| `http_equiv` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_meta_element_set_http_equiv ( dom_html_meta_element * ele , dom_string * http_equiv )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_meta_element_set_http_equiv`](../document.lm2#L31239):**

```lm2
document\dom\libdom\dom_html_meta_element_set_http_equiv(input_ele input_http_equiv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_meta_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_25f46a2611f526b8"></a>
## `dom_html_meta_element_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_meta_element` | — |
| `name` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_meta_element_set_name ( dom_html_meta_element * ele , dom_string * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_meta_element_set_name`](../document.lm2#L31250):**

```lm2
document\dom\libdom\dom_html_meta_element_set_name(input_ele input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_meta_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6f8d1c4c5877f752"></a>
## `dom_html_meta_element_set_scheme`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_meta_element` | — |
| `scheme` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_meta_element_set_scheme ( dom_html_meta_element * ele , dom_string * scheme )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_meta_element_set_scheme`](../document.lm2#L31261):**

```lm2
document\dom\libdom\dom_html_meta_element_set_scheme(input_ele input_scheme)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_meta_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_83bb31acadd4ec2f"></a>
## `dom_html_mod_element_get_cite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_mod_element` | — |
| `cite` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_mod_element_get_cite ( dom_html_mod_element * ele , dom_string * * cite )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_mod_element_get_cite`](../document.lm2#L31341):**

```lm2
document\dom\libdom\dom_html_mod_element_get_cite(input_ele input_cite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_mod_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_mod_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e19d3891d29e9588"></a>
## `dom_html_mod_element_get_date_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_mod_element` | — |
| `date_time` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_mod_element_get_date_time ( dom_html_mod_element * ele , dom_string * * date_time )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_mod_element_get_date_time`](../document.lm2#L31352):**

```lm2
document\dom\libdom\dom_html_mod_element_get_date_time(input_ele input_date_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_mod_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_mod_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b25532eca33301d4"></a>
## `dom_html_mod_element_set_cite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_mod_element` | — |
| `cite` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_mod_element_set_cite ( dom_html_mod_element * ele , dom_string * cite )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_mod_element_set_cite`](../document.lm2#L31318):**

```lm2
document\dom\libdom\dom_html_mod_element_set_cite(input_ele input_cite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_mod_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_mod_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c34e5c5b5f949d95"></a>
## `dom_html_mod_element_set_date_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_mod_element` | — |
| `date_time` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_mod_element_set_date_time ( dom_html_mod_element * ele , dom_string * date_time )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_mod_element_set_date_time`](../document.lm2#L31329):**

```lm2
document\dom\libdom\dom_html_mod_element_set_date_time(input_ele input_date_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_mod_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_mod_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a2842094c11291b9"></a>
## `dom_html_object_element_get_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_align ( dom_html_object_element * object , dom_string * * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_align`](../document.lm2#L31591):**

```lm2
document\dom\libdom\dom_html_object_element_get_align(input_object input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13be4bffc367081e"></a>
## `dom_html_object_element_get_archive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `archive` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_archive ( dom_html_object_element * object , dom_string * * archive )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_archive`](../document.lm2#L31602):**

```lm2
document\dom\libdom\dom_html_object_element_get_archive(input_object input_archive)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_398c693a057404de"></a>
## `dom_html_object_element_get_border`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `border` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_border ( dom_html_object_element * object , dom_string * * border )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_border`](../document.lm2#L31613):**

```lm2
document\dom\libdom\dom_html_object_element_get_border(input_object input_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55ede9614fdf5094"></a>
## `dom_html_object_element_get_code`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `code` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_code ( dom_html_object_element * object , dom_string * * code )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_code`](../document.lm2#L31635):**

```lm2
document\dom\libdom\dom_html_object_element_get_code(input_object input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_16950719823a6fa2"></a>
## `dom_html_object_element_get_code_base`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `code_base` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_code_base ( dom_html_object_element * object , dom_string * * code_base )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_code_base`](../document.lm2#L31624):**

```lm2
document\dom\libdom\dom_html_object_element_get_code_base(input_object input_code_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_17f4bd675617e476"></a>
## `dom_html_object_element_get_code_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `code_type` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_code_type ( dom_html_object_element * object , dom_string * * code_type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_code_type`](../document.lm2#L31646):**

```lm2
document\dom\libdom\dom_html_object_element_get_code_type(input_object input_code_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2be378bc177468d9"></a>
## `dom_html_object_element_get_content_document`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `content_document` | `@@dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_content_document ( dom_html_object_element * object , dom_document * * content_document )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_content_document`](../document.lm2#L31567):**

```lm2
document\dom\libdom\dom_html_object_element_get_content_document(input_object input_content_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:126](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L126) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_0407533a87107d31"></a>
## `dom_html_object_element_get_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `data` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_data ( dom_html_object_element * object , dom_string * * data )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_data`](../document.lm2#L31657):**

```lm2
document\dom\libdom\dom_html_object_element_get_data(input_object input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5c8ddff79c1b447"></a>
## `dom_html_object_element_get_declare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_object_element` | — |
| `declare` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_declare ( dom_html_object_element * ele , bool * declare )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_declare`](../document.lm2#L31554):**

```lm2
document\dom\libdom\dom_html_object_element_get_declare(input_ele input_declare)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63617727dbe9cafd"></a>
## `dom_html_object_element_get_form`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_object_element` | — |
| `form` | `@@dom_html_form_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_form ( dom_html_object_element * ele , dom_html_form_element * * form )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_form`](../document.lm2#L31579):**

```lm2
document\dom\libdom\dom_html_object_element_get_form(input_ele input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a60761464e4e066"></a>
## `dom_html_object_element_get_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `height` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_height ( dom_html_object_element * object , dom_string * * height )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_height`](../document.lm2#L31668):**

```lm2
document\dom\libdom\dom_html_object_element_get_height(input_object input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cfe511fbca34bd21"></a>
## `dom_html_object_element_get_hspace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `hspace` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_hspace ( dom_html_object_element * object , int32_t * hspace )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_hspace`](../document.lm2#L31520):**

```lm2
document\dom\libdom\dom_html_object_element_get_hspace(input_object input_hspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:108](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f512721edaa8532e"></a>
## `dom_html_object_element_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `name` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_name ( dom_html_object_element * object , dom_string * * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_name`](../document.lm2#L31679):**

```lm2
document\dom\libdom\dom_html_object_element_get_name(input_object input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c2c26b4e5336b81"></a>
## `dom_html_object_element_get_standby`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `standby` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_standby ( dom_html_object_element * object , dom_string * * standby )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_standby`](../document.lm2#L31690):**

```lm2
document\dom\libdom\dom_html_object_element_get_standby(input_object input_standby)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d49732ad2012a1c5"></a>
## `dom_html_object_element_get_tab_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `tab_index` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_tab_index ( dom_html_object_element * object , int32_t * tab_index )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_tab_index`](../document.lm2#L31531):**

```lm2
document\dom\libdom\dom_html_object_element_get_tab_index(input_object input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:114](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_259e17b97aa8432f"></a>
## `dom_html_object_element_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `type` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_type ( dom_html_object_element * object , dom_string * * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_type`](../document.lm2#L31701):**

```lm2
document\dom\libdom\dom_html_object_element_get_type(input_object input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fd53723288836a62"></a>
## `dom_html_object_element_get_use_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `use_map` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_use_map ( dom_html_object_element * object , dom_string * * use_map )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_use_map`](../document.lm2#L31712):**

```lm2
document\dom\libdom\dom_html_object_element_get_use_map(input_object input_use_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:96](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_545d02f402d0fe8f"></a>
## `dom_html_object_element_get_vspace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `vspace` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_vspace ( dom_html_object_element * object , int32_t * vspace )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_vspace`](../document.lm2#L31542):**

```lm2
document\dom\libdom\dom_html_object_element_get_vspace(input_object input_vspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_320991ecd1590978"></a>
## `dom_html_object_element_get_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `width` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_get_width ( dom_html_object_element * object , dom_string * * width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_get_width`](../document.lm2#L31723):**

```lm2
document\dom\libdom\dom_html_object_element_get_width(input_object input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:102](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_da5db566effda1d8"></a>
## `dom_html_object_element_set_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_align ( dom_html_object_element * object , dom_string * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_align`](../document.lm2#L31376):**

```lm2
document\dom\libdom\dom_html_object_element_set_align(input_object input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4fb71d98ea3ce46"></a>
## `dom_html_object_element_set_archive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `archive` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_archive ( dom_html_object_element * object , dom_string * archive )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_archive`](../document.lm2#L31387):**

```lm2
document\dom\libdom\dom_html_object_element_set_archive(input_object input_archive)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_92469c796b6ff96d"></a>
## `dom_html_object_element_set_border`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `border` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_border ( dom_html_object_element * object , dom_string * border )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_border`](../document.lm2#L31398):**

```lm2
document\dom\libdom\dom_html_object_element_set_border(input_object input_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7215c826d99e40b"></a>
## `dom_html_object_element_set_code`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `code` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_code ( dom_html_object_element * object , dom_string * code )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_code`](../document.lm2#L31420):**

```lm2
document\dom\libdom\dom_html_object_element_set_code(input_object input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47f2b12cf3e0f2c4"></a>
## `dom_html_object_element_set_code_base`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `code_base` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_code_base ( dom_html_object_element * object , dom_string * code_base )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_code_base`](../document.lm2#L31409):**

```lm2
document\dom\libdom\dom_html_object_element_set_code_base(input_object input_code_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8254ee7065b1c4ce"></a>
## `dom_html_object_element_set_code_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `code_type` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_code_type ( dom_html_object_element * object , dom_string * code_type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_code_type`](../document.lm2#L31431):**

```lm2
document\dom\libdom\dom_html_object_element_set_code_type(input_object input_code_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e40494dda87b8690"></a>
## `dom_html_object_element_set_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `data` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_data ( dom_html_object_element * object , dom_string * data )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_data`](../document.lm2#L31442):**

```lm2
document\dom\libdom\dom_html_object_element_set_data(input_object input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_977989ab3a244f45"></a>
## `dom_html_object_element_set_declare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_object_element` | — |
| `declare` | `native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_declare ( dom_html_object_element * ele , bool declare )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_declare`](../document.lm2#L31364):**

```lm2
document\dom\libdom\dom_html_object_element_set_declare(input_ele input_declare)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d66c1efe398f7950"></a>
## `dom_html_object_element_set_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `height` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_height ( dom_html_object_element * object , dom_string * height )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_height`](../document.lm2#L31453):**

```lm2
document\dom\libdom\dom_html_object_element_set_height(input_object input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d43ed3cfdb9b044"></a>
## `dom_html_object_element_set_hspace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `hspace` | `uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_hspace ( dom_html_object_element * object , uint32_t hspace )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_hspace`](../document.lm2#L31735):**

```lm2
document\dom\libdom\dom_html_object_element_set_hspace(input_object input_hspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff4b325b906e02b8"></a>
## `dom_html_object_element_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `name` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_name ( dom_html_object_element * object , dom_string * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_name`](../document.lm2#L31464):**

```lm2
document\dom\libdom\dom_html_object_element_set_name(input_object input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:81](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L81)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f72ad3ccabdab38"></a>
## `dom_html_object_element_set_standby`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `standby` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_standby ( dom_html_object_element * object , dom_string * standby )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_standby`](../document.lm2#L31475):**

```lm2
document\dom\libdom\dom_html_object_element_set_standby(input_object input_standby)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46c8aed4972cfabc"></a>
## `dom_html_object_element_set_tab_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `tab_index` | `uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_tab_index ( dom_html_object_element * object , uint32_t tab_index )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_tab_index`](../document.lm2#L31746):**

```lm2
document\dom\libdom\dom_html_object_element_set_tab_index(input_object input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:117](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_130cc9f7adec57be"></a>
## `dom_html_object_element_set_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `type` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_type ( dom_html_object_element * object , dom_string * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_type`](../document.lm2#L31486):**

```lm2
document\dom\libdom\dom_html_object_element_set_type(input_object input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6cdd4867e13fad46"></a>
## `dom_html_object_element_set_use_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `use_map` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_use_map ( dom_html_object_element * object , dom_string * use_map )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_use_map`](../document.lm2#L31497):**

```lm2
document\dom\libdom\dom_html_object_element_set_use_map(input_object input_use_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e894325f432c4106"></a>
## `dom_html_object_element_set_vspace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `vspace` | `uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_vspace ( dom_html_object_element * object , uint32_t vspace )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_vspace`](../document.lm2#L31757):**

```lm2
document\dom\libdom\dom_html_object_element_set_vspace(input_object input_vspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_083c827596cc8a08"></a>
## `dom_html_object_element_set_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@dom_html_object_element` | — |
| `width` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_object_element_set_width ( dom_html_object_element * object , dom_string * width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_object_element_set_width`](../document.lm2#L31508):**

```lm2
document\dom\libdom\dom_html_object_element_set_width(input_object input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_object_element.h:105](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L105)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_627845216757a3d8"></a>
## `dom_html_olist_element_get_compact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_olist_element` | object dom_html_olist_element |
| `compact` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_olist_element_get_compact ( dom_html_olist_element * ele , bool * compact )
```

Получите компактное свойство

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_olist_element_get_compact`](../document.lm2#L31821):**

```lm2
document\dom\libdom\dom_html_olist_element_get_compact(input_ele input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_olist_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_olist_element.c#L87) · [html_olist_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L18)


<a id="method-capi_23a36ed829811be4"></a>
## `dom_html_olist_element_get_start`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_olist_element` | object dom_html_olist_element |
| `start` | `@dom_long` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_olist_element_get_start ( dom_html_olist_element * ele , dom_long * start )
```

Начало Недвижимость

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_olist_element_get_start`](../document.lm2#L31796):**

```lm2
document\dom\libdom\dom_html_olist_element_get_start(input_ele input_start)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_olist_element.c:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_olist_element.c#L111) · [html_olist_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L24)


<a id="method-capi_84c97fa240693846"></a>
## `dom_html_olist_element_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_olist_element` | — |
| `type` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_olist_element_get_type ( dom_html_olist_element * ele , dom_string * * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_olist_element_get_type`](../document.lm2#L31833):**

```lm2
document\dom\libdom\dom_html_olist_element_get_type(input_ele input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_olist_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8608881e7ec0779b"></a>
## `dom_html_olist_element_set_compact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_olist_element` | object dom_html_olist_element |
| `compact` | `native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_olist_element_set_compact ( dom_html_olist_element * ele , bool compact )
```

Установите компактное свойство

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_olist_element_set_compact`](../document.lm2#L31783):**

```lm2
document\dom\libdom\dom_html_olist_element_set_compact(input_ele input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_olist_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_olist_element.c#L99) · [html_olist_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L21)


<a id="method-capi_8edcbe65c25e0f9e"></a>
## `dom_html_olist_element_set_start`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_olist_element` | object dom_html_olist_element |
| `start` | `dom_long` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_olist_element_set_start ( dom_html_olist_element * ele , dom_long start )
```

Установите начальное свойство

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_olist_element_set_start`](../document.lm2#L31770):**

```lm2
document\dom\libdom\dom_html_olist_element_set_start(input_ele input_start)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_olist_element.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_olist_element.c#L123) · [html_olist_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L27)


<a id="method-capi_56028b3332958680"></a>
## `dom_html_olist_element_set_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_olist_element` | — |
| `type` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_olist_element_set_type ( dom_html_olist_element * ele , dom_string * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_olist_element_set_type`](../document.lm2#L31808):**

```lm2
document\dom\libdom\dom_html_olist_element_set_type(input_ele input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_olist_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2809e42120f79bc3"></a>
## `dom_html_opt_group_element_get_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt_group` | `@dom_html_opt_group_element` | object dom_html_opt_group_element |
| `disabled` | `@native_bool` | Возвращенный статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_opt_group_element_get_disabled ( dom_html_opt_group_element * opt_group , bool * disabled )
```

Получить инвалидное имущество

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_opt_group_element_get_disabled`](../document.lm2#L31873):**

```lm2
document\dom\libdom\dom_html_opt_group_element_get_disabled(input_opt_group input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_opt_group_element.c:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_opt_group_element.c#L90) · [html_opt_group_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L21)


<a id="method-capi_ddccbd493f1616c9"></a>
## `dom_html_opt_group_element_get_form`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt_group` | `@dom_html_opt_group_element` | — |
| `form` | `@@dom_html_form_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_opt_group_element_get_form ( dom_html_opt_group_element * opt_group , dom_html_form_element * * form )
```

**Нативный результат:** `dom_exception`.

**Форма вызова `dom_html_opt_group_element_get_form`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [html_opt_group_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d80d1b6826934ae"></a>
## `dom_html_opt_group_element_get_label`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt_group` | `@dom_html_opt_group_element` | — |
| `label` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_opt_group_element_get_label ( dom_html_opt_group_element * opt_group , dom_string * * label )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_opt_group_element_get_label`](../document.lm2#L31885):**

```lm2
document\dom\libdom\dom_html_opt_group_element_get_label(input_opt_group input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_opt_group_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_711d37fbaef524e9"></a>
## `dom_html_opt_group_element_set_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt_group` | `@dom_html_opt_group_element` | object dom_html_opt_group_element |
| `disabled` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_opt_group_element_set_disabled ( dom_html_opt_group_element * opt_group , bool disabled )
```

Установить отключенное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_opt_group_element_set_disabled`](../document.lm2#L31847):**

```lm2
document\dom\libdom\dom_html_opt_group_element_set_disabled(input_opt_group input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_opt_group_element.c:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_opt_group_element.c#L104) · [html_opt_group_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L24)


<a id="method-capi_0900db0ebfb5e66d"></a>
## `dom_html_opt_group_element_set_label`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt_group` | `@dom_html_opt_group_element` | — |
| `label` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_opt_group_element_set_label ( dom_html_opt_group_element * opt_group , dom_string * label )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_opt_group_element_set_label`](../document.lm2#L31859):**

```lm2
document\dom\libdom\dom_html_opt_group_element_set_label(input_opt_group input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_opt_group_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6064da74e61ddc54"></a>
## `dom_html_option_element_get_default_selected`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `option` | `@dom_html_option_element` | object dom_html_option_element |
| `default_selected` | `@native_bool` | pointer на местоположение для получения значения |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_option_element_get_default_selected ( dom_html_option_element * option , bool * default_selected )
```

Получите свойство defaultSelected.

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_option_element_get_default_selected`](../document.lm2#L31980):**

```lm2
document\dom\libdom\dom_html_option_element_get_default_selected(input_option input_default_selected)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L123) · [html_option_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L21)


<a id="method-capi_953bb1c777e43382"></a>
## `dom_html_option_element_get_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `option` | `@dom_html_option_element` | object dom_html_option_element |
| `disabled` | `@native_bool` | Возвращенный статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_option_element_get_disabled ( dom_html_option_element * option , bool * disabled )
```

Получить инвалидное имущество

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_option_element_get_disabled`](../document.lm2#L31993):**

```lm2
document\dom\libdom\dom_html_option_element_get_disabled(input_option input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:274](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L274) · [html_option_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L33)


<a id="method-capi_28613e4d7584f674"></a>
## `dom_html_option_element_get_form`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `option` | `@dom_html_option_element` | — |
| `form` | `@@dom_html_form_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_option_element_get_form ( dom_html_option_element * option , dom_html_form_element * * form )
```

Публичные API

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_option_element_get_form`](../document.lm2#L32019):**

```lm2
document\dom\libdom\dom_html_option_element_get_form(input_option input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L93) · [html_option_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L18)


<a id="method-capi_c5a177184d7d8e78"></a>
## `dom_html_option_element_get_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `option` | `@dom_html_option_element` | object dom_html_option_element |
| `index` | `@int32_t` | pointer для получения index, начинающегося с нуля |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_option_element_get_index ( dom_html_option_element * option , int32_t * index )
```

Получите index этой опции в ее родительском элементе.

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_option_element_get_index`](../document.lm2#L31966):**

```lm2
document\dom\libdom\dom_html_option_element_get_index(input_option input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:248](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L248) · [html_option_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L30)


<a id="method-capi_f37746753c57f07e"></a>
## `dom_html_option_element_get_label`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `option` | `@dom_html_option_element` | object dom_html_option_element |
| `label` | `@@dom_string` | pointer на место для получения метки |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_option_element_get_label ( dom_html_option_element * option , dom_string * * label )
```

Получить свойство метки

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_option_element_get_label`](../document.lm2#L32033):**

```lm2
document\dom\libdom\dom_html_option_element_get_label(input_option input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:302](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L302) · [html_option_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L39)


<a id="method-capi_6e42eb4232eee980"></a>
## `dom_html_option_element_get_selected`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `option` | `@dom_html_option_element` | object dom_html_option_element |
| `selected` | `@native_bool` | Возвращенный статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_option_element_get_selected ( dom_html_option_element * option , bool * selected )
```

Получить выбранную недвижимость

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_option_element_get_selected`](../document.lm2#L32006):**

```lm2
document\dom\libdom\dom_html_option_element_get_selected(input_option input_selected)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:338](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L338) · [html_option_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L45)


<a id="method-capi_fc27b625ad228843"></a>
## `dom_html_option_element_get_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `option` | `@dom_html_option_element` | object dom_html_option_element |
| `text` | `@@dom_string` | pointer на место для получения текста |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_option_element_get_text ( dom_html_option_element * option , dom_string * * text )
```

Получить текст, содержащийся в опции

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_option_element_get_text`](../document.lm2#L32046):**

```lm2
document\dom\libdom\dom_html_option_element_get_text(input_option input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:234](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L234) · [html_option_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L27)


<a id="method-capi_ebb5b5fc905c9d34"></a>
## `dom_html_option_element_get_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `option` | `@dom_html_option_element` | object dom_html_option_element |
| `value` | `@@dom_string` | pointer на местоположение для получения значения свойства |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_option_element_get_value ( dom_html_option_element * option , dom_string * * value )
```

Получить свойство значения

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_option_element_get_value`](../document.lm2#L32059):**

```lm2
document\dom\libdom\dom_html_option_element_get_value(input_option input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:366](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L366) · [html_option_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L51)


<a id="method-capi_df040ba60c044e13"></a>
## `dom_html_option_element_set_default_selected`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `option` | `@dom_html_option_element` | object dom_html_option_element |
| `default_selected` | `native_bool` | Новая стоимость недвижимости |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_option_element_set_default_selected ( dom_html_option_element * option , bool default_selected )
```

Установите свойство defaultSelected.

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_option_element_set_default_selected`](../document.lm2#L31899):**

```lm2
document\dom\libdom\dom_html_option_element_set_default_selected(input_option input_default_selected)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:138](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L138) · [html_option_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L24)


<a id="method-capi_fd1ee1bc775e5e4f"></a>
## `dom_html_option_element_set_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `option` | `@dom_html_option_element` | object dom_html_option_element |
| `disabled` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_option_element_set_disabled ( dom_html_option_element * option , bool disabled )
```

Установить отключенное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_option_element_set_disabled`](../document.lm2#L31912):**

```lm2
document\dom\libdom\dom_html_option_element_set_disabled(input_option input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:288](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L288) · [html_option_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L36)


<a id="method-capi_a4eee432c9262df7"></a>
## `dom_html_option_element_set_label`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `option` | `@dom_html_option_element` | object dom_html_option_element |
| `label` | `@dom_string` | Значение метки |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_option_element_set_label ( dom_html_option_element * option , dom_string * label )
```

Установите свойство метки

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_option_element_set_label`](../document.lm2#L31939):**

```lm2
document\dom\libdom\dom_html_option_element_set_label(input_option input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:320](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L320) · [html_option_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L42)


<a id="method-capi_19b85361600d53a0"></a>
## `dom_html_option_element_set_selected`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `option` | `@dom_html_option_element` | object dom_html_option_element |
| `selected` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_option_element_set_selected ( dom_html_option_element * option , bool selected )
```

Установить выбранное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_option_element_set_selected`](../document.lm2#L31925):**

```lm2
document\dom\libdom\dom_html_option_element_set_selected(input_option input_selected)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:352](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L352) · [html_option_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L48)


<a id="method-capi_3e97334399bfadd4"></a>
## `dom_html_option_element_set_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `option` | `@dom_html_option_element` | object dom_html_option_element |
| `value` | `@dom_string` | Стоимость недвижимости |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_option_element_set_value ( dom_html_option_element * option , dom_string * value )
```

Установите свойство значения

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_option_element_set_value`](../document.lm2#L31952):**

```lm2
document\dom\libdom\dom_html_option_element_set_value(input_option input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_option_element.c:395](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L395) · [html_option_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L54)


<a id="method-capi_b9cd26c0e24f905c"></a>
## `dom_html_options_collection_get_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `col` | `@dom_html_options_collection` | object dom_html_options_collection |
| `len` | `@uint32_t` | Возвращаемая длина этой коллекции |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_options_collection_get_length ( dom_html_options_collection * col , uint32_t * len )
```

Получите длину этого dom_html_options_collection

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom_html_options_collection_get_length`](../document.lm2#L32089):**

```lm2
document\dom\libdom\dom_html_options_collection_get_length(input_col input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_options_collection.c:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L90) · [html_options_collection.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L18)


<a id="method-capi_efc58562932d9a07"></a>
## `dom_html_options_collection_item`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `col` | `@dom_html_options_collection` | object dom_html_options_collection |
| `index` | `uint32_t` | Индексный номер, основанный на нуле |
| `node` | `@@struct_dom_node` | Возвращенный object узла |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_options_collection_item ( dom_html_options_collection * col , uint32_t index , struct dom_node * * node )
```

Получить узел с определенным index

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom_html_options_collection_item`](../document.lm2#L32119):**

```lm2
document\dom\libdom\dom_html_options_collection_item(input_col input_index input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_options_collection.c:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L120) · [html_options_collection.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L22)


<a id="method-capi_01728e8500111ac8"></a>
## `dom_html_options_collection_named_item`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `col` | `@dom_html_options_collection` | Коллекция |
| `name` | `@dom_string` | Имя целевого узла |
| `node` | `@@struct_dom_node` | Возвращенный object узла |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_options_collection_named_item ( dom_html_options_collection * col , dom_string * name , struct dom_node * * node )
```

Получить узел в коллекции по имени

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom_html_options_collection_named_item`](../document.lm2#L32075):**

```lm2
document\dom\libdom\dom_html_options_collection_named_item(input_col input_name input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_options_collection.c:134](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L134) · [html_options_collection.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L25)


<a id="method-capi_d182eee94abb5bfe"></a>
## `dom_html_options_collection_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `col` | `@dom_html_options_collection` | — |

```c
void dom_html_options_collection_ref ( dom_html_options_collection * col )
```

Запросить ссылку на эту коллекцию

col object коллекции

**Нативный результат:** `void`.

**Форма вызова [`dom_html_options_collection_ref`](../document.lm2#L36583):**

```lm2
document\dom\libdom\dom_html_options_collection_ref(input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_options_collection.c:214](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L214) · [html_options_collection.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L29)


<a id="method-capi_f2f4baafd8a6c2be"></a>
## `dom_html_options_collection_set_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `col` | `@dom_html_options_collection` | object dom_html_options_collection |
| `len` | `uint32_t` | Длина этой коллекции, которая будет установлена |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_options_collection_set_length ( dom_html_options_collection * col , uint32_t len )
```

Установите длину этого dom_html_options_collection

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom_html_options_collection_set_length`](../document.lm2#L32103):**

```lm2
document\dom\libdom\dom_html_options_collection_set_length(input_col input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_options_collection.c:103](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L103) · [html_options_collection.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L20)


<a id="method-capi_1c8e692e399103c1"></a>
## `dom_html_options_collection_unref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `col` | `@dom_html_options_collection` | — |

```c
void dom_html_options_collection_unref ( dom_html_options_collection * col )
```

Выпустите ссылку на эту коллекцию

col object коллекции

**Нативный результат:** `void`.

**Форма вызова [`dom_html_options_collection_unref`](../document.lm2#L36589):**

```lm2
document\dom\libdom\dom_html_options_collection_unref(input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_options_collection.c:227](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L227) · [html_options_collection.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L30)


<a id="method-capi_d331d9a9e74d1387"></a>
## `dom_html_paragraph_element_get_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_paragraph_element` | — |
| `align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_paragraph_element_get_align ( dom_html_paragraph_element * element , dom_string * * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_paragraph_element_get_align`](../document.lm2#L32143):**

```lm2
document\dom\libdom\dom_html_paragraph_element_get_align(input_element input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_paragraph_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_paragraph_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24853993c2922203"></a>
## `dom_html_paragraph_element_set_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_paragraph_element` | — |
| `align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_paragraph_element_set_align ( dom_html_paragraph_element * element , dom_string * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_paragraph_element_set_align`](../document.lm2#L32131):**

```lm2
document\dom\libdom\dom_html_paragraph_element_set_align(input_element input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_paragraph_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_paragraph_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_686bb1682e00f2a2"></a>
## `dom_html_param_element_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_param_element` | — |
| `name` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_param_element_get_name ( dom_html_param_element * element , dom_string * * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_param_element_get_name`](../document.lm2#L32222):**

```lm2
document\dom\libdom\dom_html_param_element_get_name(input_element input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_param_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5e9f4f3c793d490"></a>
## `dom_html_param_element_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_param_element` | — |
| `type` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_param_element_get_type ( dom_html_param_element * element , dom_string * * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_param_element_get_type`](../document.lm2#L32233):**

```lm2
document\dom\libdom\dom_html_param_element_get_type(input_element input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_param_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff15db6b376d8f6f"></a>
## `dom_html_param_element_get_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_param_element` | — |
| `value` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_param_element_get_value ( dom_html_param_element * ele , dom_string * * value )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_param_element_get_value`](../document.lm2#L32200):**

```lm2
document\dom\libdom\dom_html_param_element_get_value(input_ele input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_param_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e7bd58ba8e5fd4af"></a>
## `dom_html_param_element_get_value_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_param_element` | — |
| `value_type` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_param_element_get_value_type ( dom_html_param_element * ele , dom_string * * value_type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_param_element_get_value_type`](../document.lm2#L32211):**

```lm2
document\dom\libdom\dom_html_param_element_get_value_type(input_ele input_value_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_param_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1fa0071ee2ee6958"></a>
## `dom_html_param_element_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_param_element` | — |
| `name` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_param_element_set_name ( dom_html_param_element * element , dom_string * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_param_element_set_name`](../document.lm2#L32188):**

```lm2
document\dom\libdom\dom_html_param_element_set_name(input_element input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_param_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4a15f00f5a709c0"></a>
## `dom_html_param_element_set_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_param_element` | — |
| `type` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_param_element_set_type ( dom_html_param_element * ele , dom_string * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_param_element_set_type`](../document.lm2#L32155):**

```lm2
document\dom\libdom\dom_html_param_element_set_type(input_ele input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_param_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d0c4450e4a2e349"></a>
## `dom_html_param_element_set_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_param_element` | — |
| `value` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_param_element_set_value ( dom_html_param_element * ele , dom_string * value )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_param_element_set_value`](../document.lm2#L32166):**

```lm2
document\dom\libdom\dom_html_param_element_set_value(input_ele input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_param_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_248a8758a30142cf"></a>
## `dom_html_param_element_set_value_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_param_element` | — |
| `value_type` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_param_element_set_value_type ( dom_html_param_element * ele , dom_string * value_type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_param_element_set_value_type`](../document.lm2#L32177):**

```lm2
document\dom\libdom\dom_html_param_element_set_value_type(input_ele input_value_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_param_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_59e9bc499e30e9f1"></a>
## `dom_html_pre_element_get_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_pre_element` | object dom_html_pre_element |
| `width` | `@dom_long` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_pre_element_get_width ( dom_html_pre_element * element , dom_long * width )
```

Получить свойство ширины

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_pre_element_get_width`](../document.lm2#L32259):**

```lm2
document\dom\libdom\dom_html_pre_element_get_width(input_element input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_pre_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_pre_element.c#L87) · [html_pre_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_pre_element.h#L19)


<a id="method-capi_8e8e71714324d2a8"></a>
## `dom_html_pre_element_set_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_pre_element` | object dom_html_pre_element |
| `width` | `dom_long` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_pre_element_set_width ( dom_html_pre_element * element , dom_long width )
```

Установите свойство ширины

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_pre_element_set_width`](../document.lm2#L32246):**

```lm2
document\dom\libdom\dom_html_pre_element_set_width(input_element input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_pre_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_pre_element.c#L99) · [html_pre_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_pre_element.h#L22)


<a id="method-capi_bf03b70c1c4007fe"></a>
## `dom_html_quote_element_get_cite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_quote_element` | — |
| `cite` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_quote_element_get_cite ( dom_html_quote_element * element , dom_string * * cite )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_quote_element_get_cite`](../document.lm2#L32283):**

```lm2
document\dom\libdom\dom_html_quote_element_get_cite(input_element input_cite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_quote_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_quote_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e34944334faae38"></a>
## `dom_html_quote_element_set_cite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_quote_element` | — |
| `cite` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_quote_element_set_cite ( dom_html_quote_element * element , dom_string * cite )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_quote_element_set_cite`](../document.lm2#L32271):**

```lm2
document\dom\libdom\dom_html_quote_element_set_cite(input_element input_cite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_quote_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_quote_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14d70a3053cc4998"></a>
## `dom_html_script_element_get_async`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_script_element` | object dom_html_script_element |
| `async` | `@native_bool` | Если скрипт асинхронный |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_get_async ( dom_html_script_element * ele , bool * async )
```

Получить асинхронное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_script_element_get_async`](../document.lm2#L32421):**

```lm2
document\dom\libdom\dom_html_script_element_get_async(input_ele input_async)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.c:223](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L223) · [html_script_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L39)


<a id="method-capi_140eb60c24f406d1"></a>
## `dom_html_script_element_get_charset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_script_element` | — |
| `charset` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_get_charset ( dom_html_script_element * ele , dom_string * * charset )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_script_element_get_charset`](../document.lm2#L32446):**

```lm2
document\dom\libdom\dom_html_script_element_get_charset(input_ele input_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d91acd652e37defc"></a>
## `dom_html_script_element_get_defer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_script_element` | object dom_html_script_element |
| `defer` | `@native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_get_defer ( dom_html_script_element * ele , bool * defer )
```

Получить свойство отсрочки

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_script_element_get_defer`](../document.lm2#L32434):**

```lm2
document\dom\libdom\dom_html_script_element_get_defer(input_ele input_defer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.c:195](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L195) · [html_script_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L33)


<a id="method-capi_50e8ebaebb4186e0"></a>
## `dom_html_script_element_get_event`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_script_element` | — |
| `event` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_get_event ( dom_html_script_element * element , dom_string * * event )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_script_element_get_event`](../document.lm2#L32479):**

```lm2
document\dom\libdom\dom_html_script_element_get_event(input_element input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0bebd2df0553fb1a"></a>
## `dom_html_script_element_get_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_script_element` | object dom_html_script_element |
| `flags` | `@dom_html_script_element_flags` | Где заполнять flag |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_get_flags ( dom_html_script_element * ele , dom_html_script_element_flags * flags )
```

Чтение flag внутреннего узла

**Результат:** DOM_NO_ERR об успехе

**Форма вызова [`dom_html_script_element_get_flags`](../document.lm2#L32338):**

```lm2
document\dom\libdom\dom_html_script_element_get_flags(input_ele input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.c:279](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L279) · [html_script_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L27)


<a id="method-capi_2efbf7ca99e61e2e"></a>
## `dom_html_script_element_get_html_for`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_script_element` | — |
| `html_for` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_get_html_for ( dom_html_script_element * element , dom_string * * html_for )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_script_element_get_html_for`](../document.lm2#L32490):**

```lm2
document\dom\libdom\dom_html_script_element_get_html_for(input_element input_html_for)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c1a785346584cae6"></a>
## `dom_html_script_element_get_src`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_script_element` | — |
| `src` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_get_src ( dom_html_script_element * ele , dom_string * * src )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_script_element_get_src`](../document.lm2#L32457):**

```lm2
document\dom\libdom\dom_html_script_element_get_src(input_ele input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a18aef44e8a5188b"></a>
## `dom_html_script_element_get_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_script_element` | object dom_html_script_element |
| `text` | `@@dom_string` | Возвращенный object dom_string. |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_get_text ( dom_html_script_element * element , dom_string * * text )
```

Получить свойство текста

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_script_element_get_text`](../document.lm2#L32503):**

```lm2
document\dom\libdom\dom_html_script_element_get_text(input_element input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.c:251](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L251) · [html_script_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L45)


<a id="method-capi_35b32f9fbc35b974"></a>
## `dom_html_script_element_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_script_element` | — |
| `type` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_get_type ( dom_html_script_element * ele , dom_string * * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_script_element_get_type`](../document.lm2#L32468):**

```lm2
document\dom\libdom\dom_html_script_element_get_type(input_ele input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d7db2515ec738fa"></a>
## `dom_html_script_element_set_async`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_script_element` | object dom_html_script_element |
| `async` | `native_bool` | Если скрипт асинхронный |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_set_async ( dom_html_script_element * ele , bool async )
```

Установите свойство async

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_script_element_set_async`](../document.lm2#L32311):**

```lm2
document\dom\libdom\dom_html_script_element_set_async(input_ele input_async)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.c:237](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L237) · [html_script_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L42)


<a id="method-capi_31d803238e17a5d8"></a>
## `dom_html_script_element_set_charset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_script_element` | — |
| `charset` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_set_charset ( dom_html_script_element * ele , dom_string * charset )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_script_element_set_charset`](../document.lm2#L32350):**

```lm2
document\dom\libdom\dom_html_script_element_set_charset(input_ele input_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12478cd0f63b29a0"></a>
## `dom_html_script_element_set_defer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_script_element` | object dom_html_script_element |
| `defer` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_set_defer ( dom_html_script_element * ele , bool defer )
```

Установите свойство отсрочки

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_script_element_set_defer`](../document.lm2#L32324):**

```lm2
document\dom\libdom\dom_html_script_element_set_defer(input_ele input_defer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.c:209](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L209) · [html_script_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L36)


<a id="method-capi_09a5bb87eae0c804"></a>
## `dom_html_script_element_set_event`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_script_element` | — |
| `event` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_set_event ( dom_html_script_element * ele , dom_string * event )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_script_element_set_event`](../document.lm2#L32361):**

```lm2
document\dom\libdom\dom_html_script_element_set_event(input_ele input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13bcd835af4136e3"></a>
## `dom_html_script_element_set_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_script_element` | object dom_html_script_element |
| `flags` | `dom_html_script_element_flags` | flag, которые нужно сохранить |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_set_flags ( dom_html_script_element * ele , dom_html_script_element_flags flags )
```

Установите flag внутреннего узла

**Результат:** DOM_NO_ERR об успехе

**Форма вызова [`dom_html_script_element_set_flags`](../document.lm2#L32297):**

```lm2
document\dom\libdom\dom_html_script_element_set_flags(input_ele input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.c:298](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L298) · [html_script_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L30)


<a id="method-capi_d8ec4c56e86144ff"></a>
## `dom_html_script_element_set_html_for`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_script_element` | — |
| `html_for` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_set_html_for ( dom_html_script_element * element , dom_string * html_for )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_script_element_set_html_for`](../document.lm2#L32394):**

```lm2
document\dom\libdom\dom_html_script_element_set_html_for(input_element input_html_for)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e9d73bd2799da372"></a>
## `dom_html_script_element_set_src`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_script_element` | — |
| `src` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_set_src ( dom_html_script_element * ele , dom_string * src )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_script_element_set_src`](../document.lm2#L32372):**

```lm2
document\dom\libdom\dom_html_script_element_set_src(input_ele input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ed7a68525e8bfe1b"></a>
## `dom_html_script_element_set_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_script_element` | object dom_html_script_element |
| `text` | `@dom_string` | Значение dom_string, которое необходимо установить. |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_set_text ( dom_html_script_element * element , dom_string * text )
```

Установите свойство текста

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_script_element_set_text`](../document.lm2#L32407):**

```lm2
document\dom\libdom\dom_html_script_element_set_text(input_element input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.c:265](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L265) · [html_script_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L48)


<a id="method-capi_8035f33ac346d87f"></a>
## `dom_html_script_element_set_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_script_element` | — |
| `type` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_script_element_set_type ( dom_html_script_element * ele , dom_string * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_script_element_set_type`](../document.lm2#L32383):**

```lm2
document\dom\libdom\dom_html_script_element_set_type(input_ele input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_script_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ae2fef6cdc3bf79b"></a>
## `dom_html_select_element_blur`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@struct_dom_html_select_element` | Элемент для размытия |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_blur ( struct dom_html_select_element * ele )
```

Размытие этого элемента управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_select_element_blur`](../document.lm2#L36783):**

```lm2
document\dom\libdom\dom_html_select_element_blur(input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:687](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L687) · [html_select_element.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L84)


<a id="method-capi_bff1061d97c5f181"></a>
## `dom_html_select_element_focus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@struct_dom_html_select_element` | Элемент для фокусировки |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_focus ( struct dom_html_select_element * ele )
```

Сосредоточьте этот элемент управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_select_element_focus`](../document.lm2#L36790):**

```lm2
document\dom\libdom\dom_html_select_element_focus(input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:707](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L707) · [html_select_element.h:85](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L85)


<a id="method-capi_f6e2d958cf0e1ec0"></a>
## `dom_html_select_element_get_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | object элемента |
| `disabled` | `@native_bool` | Возвращенный статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_get_disabled ( dom_html_select_element * ele , bool * disabled )
```

Отключен ли этот элемент

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom_html_select_element_get_disabled`](../document.lm2#L32657):**

```lm2
document\dom\libdom\dom_html_select_element_get_disabled(input_ele input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:490](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L490) · [html_select_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L50)


<a id="method-capi_2700b8990220d450"></a>
## `dom_html_select_element_get_form`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | object dom_html_select_element |
| `form` | `@@dom_html_form_element` | pointer на место для получения формы |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_get_form ( dom_html_select_element * ele , dom_html_form_element * * form )
```

Получить форму, связанную с выбором

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_select_element_get_form`](../document.lm2#L32684):**

```lm2
document\dom\libdom\dom_html_select_element_get_form(input_ele input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:458](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L458) · [html_select_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L40)


<a id="method-capi_7dab384888552642"></a>
## `dom_html_select_element_get_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | object элемента |
| `len` | `@uint32_t` | Возвращенный Лен |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_get_length ( dom_html_select_element * ele , uint32_t * len )
```

Получить количество опций в этом элементе выбора

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom_html_select_element_get_length`](../document.lm2#L32767):**

```lm2
document\dom\libdom\dom_html_select_element_get_length(input_ele input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:416](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L416) · [html_select_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L35)


<a id="method-capi_8a40ba97213a57e3"></a>
## `dom_html_select_element_get_multiple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | object элемента |
| `multiple` | `@native_bool` | Возвращенный статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_get_multiple ( dom_html_select_element * ele , bool * multiple )
```

Может ли этот элемент быть выбран несколько раз

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom_html_select_element_get_multiple`](../document.lm2#L32670):**

```lm2
document\dom\libdom\dom_html_select_element_get_multiple(input_ele input_multiple)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:518](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L518) · [html_select_element.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L55)


<a id="method-capi_dbd2c5732153f61c"></a>
## `dom_html_select_element_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | Элемент выбора |
| `name` | `@@dom_string` | pointer на местоположение для получения имени |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_get_name ( dom_html_select_element * ele , dom_string * * name )
```

Получить свойство имени

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_select_element_get_name`](../document.lm2#L32698):**

```lm2
document\dom\libdom\dom_html_select_element_get_name(input_ele input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:546](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L546) · [html_select_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L60)


<a id="method-capi_2db8606d1ad09627"></a>
## `dom_html_select_element_get_selected_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | object элемента |
| `index` | `@int32_t` | Возвращенный index |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_get_selected_index ( dom_html_select_element * ele , int32_t * index )
```

Получить порядковый index выбранного варианта

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom_html_select_element_get_selected_index`](../document.lm2#L32617):**

```lm2
document\dom\libdom\dom_html_select_element_get_selected_index(input_ele input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:199](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L199) · [html_select_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L25)


<a id="method-capi_2f7aac0e6793d12e"></a>
## `dom_html_select_element_get_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | Элемент выбора |
| `size` | `@int32_t` | pointer на местоположение для получения размера |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_get_size ( dom_html_select_element * ele , int32_t * size )
```

Получить свойство размера

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_select_element_get_size`](../document.lm2#L32630):**

```lm2
document\dom\libdom\dom_html_select_element_get_size(input_ele input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:579](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L579) · [html_select_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L65)


<a id="method-capi_9c3174129deb0c8f"></a>
## `dom_html_select_element_get_tab_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | Элемент выбора |
| `tab_index` | `@int32_t` | pointer на место для получения index вкладки |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_get_tab_index ( dom_html_select_element * ele , int32_t * tab_index )
```

Получить свойство tabindex

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_select_element_get_tab_index`](../document.lm2#L32643):**

```lm2
document\dom\libdom\dom_html_select_element_get_tab_index(input_ele input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:607](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L607) · [html_select_element.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L70)


<a id="method-capi_e4f5fb370fb547a6"></a>
## `dom_html_select_element_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | Элемент выбора |
| `type` | `@@dom_string` | pointer на местоположение для получения type |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_get_type ( dom_html_select_element * ele , dom_string * * type )
```

Получить type управления выбором

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_select_element_get_type`](../document.lm2#L32711):**

```lm2
document\dom\libdom\dom_html_select_element_get_type(input_ele input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:173](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L173) · [html_select_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L22)


<a id="method-capi_7b009e187169dd64"></a>
## `dom_html_select_element_get_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | Элемент выбора |
| `value` | `@@dom_string` | pointer на местоположение для получения значения |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_get_value ( dom_html_select_element * ele , dom_string * * value )
```

Получить значение этого элемента управления формой

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_select_element_get_value`](../document.lm2#L32724):**

```lm2
document\dom\libdom\dom_html_select_element_get_value(input_ele input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:296](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L296) · [html_select_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L30)


<a id="method-capi_f1c90ccabe7672af"></a>
## `dom_html_select_element_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | — |
| `index` | `int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_remove ( dom_html_select_element * ele , int32_t index )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_select_element_remove`](../document.lm2#L32515):**

```lm2
document\dom\libdom\dom_html_select_element_remove(input_ele input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_313f2d68462bba87"></a>
## `dom_html_select_element_set_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | object элемента |
| `disabled` | `native_bool` | Статус отключен |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_set_disabled ( dom_html_select_element * ele , bool disabled )
```

Установить отключенный статус этого элемента

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom_html_select_element_set_disabled`](../document.lm2#L32563):**

```lm2
document\dom\libdom\dom_html_select_element_set_disabled(input_ele input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:504](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L504) · [html_select_element.h:52](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L52)


<a id="method-capi_9459654aa2d4df38"></a>
## `dom_html_select_element_set_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | object элемента |
| `len` | `uint32_t` | Новый Лен |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_set_length ( dom_html_select_element * ele , uint32_t len )
```

Установите количество опций в этом элементе выбора

**Результат:** DOM_NOT_SUPPORTED_ERR.

todo: как быть с установкой длины object дочерних опций?

**Форма вызова [`dom_html_select_element_set_length`](../document.lm2#L32781):**

```lm2
document\dom\libdom\dom_html_select_element_set_length(input_ele input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:440](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L440) · [html_select_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L37)


<a id="method-capi_aca48347373e92de"></a>
## `dom_html_select_element_set_multiple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | object элемента |
| `multiple` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_set_multiple ( dom_html_select_element * ele , bool multiple )
```

Установите, может ли этот элемент быть выбран несколько раз.

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom_html_select_element_set_multiple`](../document.lm2#L32576):**

```lm2
document\dom\libdom\dom_html_select_element_set_multiple(input_ele input_multiple)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:532](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L532) · [html_select_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L57)


<a id="method-capi_013cd27fd0d87091"></a>
## `dom_html_select_element_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | Элемент выбора |
| `name` | `@dom_string` | Новое имя |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_set_name ( dom_html_select_element * ele , dom_string * name )
```

Установите свойство имени

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_select_element_set_name`](../document.lm2#L32590):**

```lm2
document\dom\libdom\dom_html_select_element_set_name(input_ele input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:562](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L562) · [html_select_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L62)


<a id="method-capi_687b7f7b915f167a"></a>
## `dom_html_select_element_set_selected_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | object элемента |
| `index` | `int32_t` | Новый index |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_set_selected_index ( dom_html_select_element * ele , int32_t index )
```

Установить порядковый index выбранной опции

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom_html_select_element_set_selected_index`](../document.lm2#L32523):**

```lm2
document\dom\libdom\dom_html_select_element_set_selected_index(input_ele input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:257](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L257) · [html_select_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L27)


<a id="method-capi_3d4d14ddae1d214d"></a>
## `dom_html_select_element_set_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | Элемент выбора |
| `size` | `int32_t` | Новый размер |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_set_size ( dom_html_select_element * ele , int32_t size )
```

Установите свойство размера

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_select_element_set_size`](../document.lm2#L32536):**

```lm2
document\dom\libdom\dom_html_select_element_set_size(input_ele input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:593](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L593) · [html_select_element.h:67](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L67)


<a id="method-capi_50893561f482bab5"></a>
## `dom_html_select_element_set_tab_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | Элемент выбора |
| `tab_index` | `int32_t` | index новой вкладки |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_set_tab_index ( dom_html_select_element * ele , int32_t tab_index )
```

Установите свойство tabindex

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_select_element_set_tab_index`](../document.lm2#L32549):**

```lm2
document\dom\libdom\dom_html_select_element_set_tab_index(input_ele input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:621](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L621) · [html_select_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L72)


<a id="method-capi_63bb3f731f5c16d9"></a>
## `dom_html_select_element_set_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_select_element` | Элемент выбора |
| `value` | `@dom_string` | Новое значение |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_select_element_set_value ( dom_html_select_element * ele , dom_string * value )
```

Установите значение этого элемента управления формой

**Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`dom_html_select_element_set_value`](../document.lm2#L32603):**

```lm2
document\dom\libdom\dom_html_select_element_set_value(input_ele input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_select_element.c:356](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L356) · [html_select_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L32)


<a id="method-capi_a953227ae1c3ade5"></a>
## `dom_html_style_element_get_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_style_element` | object dom_html_style_element |
| `disabled` | `@native_bool` | Возвращенный статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_style_element_get_disabled ( dom_html_style_element * ele , bool * disabled )
```

Получить инвалидное имущество

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_style_element_get_disabled`](../document.lm2#L32832):**

```lm2
document\dom\libdom\dom_html_style_element_get_disabled(input_ele input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_style_element.c:186](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_style_element.c#L186) · [html_style_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L17)


<a id="method-capi_ee8e0c707531e0a7"></a>
## `dom_html_style_element_get_media`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_style_element` | — |
| `media` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_style_element_get_media ( dom_html_style_element * ele , dom_string * * media )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_style_element_get_media`](../document.lm2#L32844):**

```lm2
document\dom\libdom\dom_html_style_element_get_media(input_ele input_media)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_style_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6dbfc8a4ece276c1"></a>
## `dom_html_style_element_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_style_element` | — |
| `type` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_style_element_get_type ( dom_html_style_element * ele , dom_string * * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_style_element_get_type`](../document.lm2#L32855):**

```lm2
document\dom\libdom\dom_html_style_element_get_type(input_ele input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_style_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a126254fad832068"></a>
## `dom_html_style_element_set_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_style_element` | object dom_html_style_element |
| `disabled` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_style_element_set_disabled ( dom_html_style_element * ele , bool disabled )
```

Установить отключенное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_style_element_set_disabled`](../document.lm2#L32795):**

```lm2
document\dom\libdom\dom_html_style_element_set_disabled(input_ele input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_style_element.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_style_element.c#L200) · [html_style_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L20)


<a id="method-capi_83a5eb617cd907ac"></a>
## `dom_html_style_element_set_media`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_style_element` | — |
| `media` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_style_element_set_media ( dom_html_style_element * ele , dom_string * media )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_style_element_set_media`](../document.lm2#L32807):**

```lm2
document\dom\libdom\dom_html_style_element_set_media(input_ele input_media)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_style_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89ed5f2db4086f3c"></a>
## `dom_html_style_element_set_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_style_element` | — |
| `type` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_style_element_set_type ( dom_html_style_element * ele , dom_string * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_style_element_set_type`](../document.lm2#L32818):**

```lm2
document\dom\libdom\dom_html_style_element_set_type(input_ele input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_style_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_92c26a22fb15da4d"></a>
## `dom_html_table_caption_element_get_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_caption_element` | — |
| `align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_caption_element_get_align ( dom_html_table_caption_element * element , dom_string * * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_caption_element_get_align`](../document.lm2#L32879):**

```lm2
document\dom\libdom\dom_html_table_caption_element_get_align(input_element input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecaption_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecaption_element.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_37ceaa49e088f954"></a>
## `dom_html_table_caption_element_set_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_caption_element` | — |
| `align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_caption_element_set_align ( dom_html_table_caption_element * element , dom_string * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_caption_element_set_align`](../document.lm2#L32867):**

```lm2
document\dom\libdom\dom_html_table_caption_element_set_align(input_element input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecaption_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecaption_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7d350bfe7d4102a"></a>
## `dom_html_table_cell_element_get_abbr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `abbr` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_get_abbr ( dom_html_table_cell_element * table_cell , dom_string * * abbr )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_get_abbr`](../document.lm2#L33109):**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_abbr(input_table_cell input_abbr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4cdfb9873347d45"></a>
## `dom_html_table_cell_element_get_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_get_align ( dom_html_table_cell_element * table_cell , dom_string * * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_get_align`](../document.lm2#L33120):**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_align(input_table_cell input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bfe2b16d7c54f89e"></a>
## `dom_html_table_cell_element_get_axis`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `axis` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_get_axis ( dom_html_table_cell_element * table_cell , dom_string * * axis )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_get_axis`](../document.lm2#L33131):**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_axis(input_table_cell input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_17590f593e60a8ce"></a>
## `dom_html_table_cell_element_get_bg_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `bg_color` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_get_bg_color ( dom_html_table_cell_element * table_cell , dom_string * * bg_color )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_get_bg_color`](../document.lm2#L33142):**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_bg_color(input_table_cell input_bg_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_36bb363bc8925b74"></a>
## `dom_html_table_cell_element_get_cell_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | object dom_html_table_cell_element |
| `cell_index` | `@dom_long` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_get_cell_index ( dom_html_table_cell_element * table_cell , dom_long * cell_index )
```

Получите свойство cell_index.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_cell_element_get_cell_index`](../document.lm2#L32934):**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_cell_index(input_table_cell input_cell_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L200) · [html_tablecell_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L20)


<a id="method-capi_7f868f00aa2d40fb"></a>
## `dom_html_table_cell_element_get_ch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `ch` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_get_ch ( dom_html_table_cell_element * table_cell , dom_string * * ch )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_get_ch`](../document.lm2#L33164):**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_ch(input_table_cell input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bfce7067d6a52461"></a>
## `dom_html_table_cell_element_get_ch_off`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `ch_off` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_get_ch_off ( dom_html_table_cell_element * table_cell , dom_string * * ch_off )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_get_ch_off`](../document.lm2#L33153):**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_ch_off(input_table_cell input_ch_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_123dd34c02f75b50"></a>
## `dom_html_table_cell_element_get_col_span`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | object dom_html_table_cell_element |
| `col_span` | `@dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_get_col_span ( dom_html_table_cell_element * table_cell , dom_ulong * col_span )
```

Получите свойство col_span.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_cell_element_get_col_span`](../document.lm2#L33070):**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_col_span(input_table_cell input_col_span)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.c:259](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L259) · [html_tablecell_element.h:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L89)


<a id="method-capi_cde79d56d0761f98"></a>
## `dom_html_table_cell_element_get_headers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `headers` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_get_headers ( dom_html_table_cell_element * table_cell , dom_string * * headers )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_get_headers`](../document.lm2#L33175):**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_headers(input_table_cell input_headers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_54a6e7774694bb5b"></a>
## `dom_html_table_cell_element_get_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `height` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_get_height ( dom_html_table_cell_element * table_cell , dom_string * * height )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_get_height`](../document.lm2#L33186):**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_height(input_table_cell input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8f0d2eda9a8362ba"></a>
## `dom_html_table_cell_element_get_no_wrap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_table_cell_element` | object dom_html_table_cell_element |
| `no_wrap` | `@native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_get_no_wrap ( dom_html_table_cell_element * ele , bool * no_wrap )
```

Получите свойство no_wrap.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_cell_element_get_no_wrap`](../document.lm2#L33097):**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_no_wrap(input_ele input_no_wrap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.c:315](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L315) · [html_tablecell_element.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L101)


<a id="method-capi_2b2ddcda1f3bd3ea"></a>
## `dom_html_table_cell_element_get_row_span`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | object dom_html_table_cell_element |
| `row_span` | `@dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_get_row_span ( dom_html_table_cell_element * table_cell , dom_ulong * row_span )
```

Получите свойство row_span.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_cell_element_get_row_span`](../document.lm2#L33083):**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_row_span(input_table_cell input_row_span)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.c:287](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L287) · [html_tablecell_element.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L95)


<a id="method-capi_81c0fa5bb5b7616e"></a>
## `dom_html_table_cell_element_get_scope`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `scope` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_get_scope ( dom_html_table_cell_element * table_cell , dom_string * * scope )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_get_scope`](../document.lm2#L33197):**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_scope(input_table_cell input_scope)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_951da6b1e9efd2ef"></a>
## `dom_html_table_cell_element_get_v_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `v_align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_get_v_align ( dom_html_table_cell_element * table_cell , dom_string * * v_align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_get_v_align`](../document.lm2#L33208):**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_v_align(input_table_cell input_v_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:77](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_86a09224c66186af"></a>
## `dom_html_table_cell_element_get_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `width` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_get_width ( dom_html_table_cell_element * table_cell , dom_string * * width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_get_width`](../document.lm2#L33219):**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_width(input_table_cell input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_16251a62351470e8"></a>
## `dom_html_table_cell_element_set_abbr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `abbr` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_set_abbr ( dom_html_table_cell_element * table_cell , dom_string * abbr )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_set_abbr`](../document.lm2#L32946):**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_abbr(input_table_cell input_abbr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_761932a50f00ae73"></a>
## `dom_html_table_cell_element_set_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_set_align ( dom_html_table_cell_element * table_cell , dom_string * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_set_align`](../document.lm2#L32957):**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_align(input_table_cell input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b363352cd55f243"></a>
## `dom_html_table_cell_element_set_axis`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `axis` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_set_axis ( dom_html_table_cell_element * table_cell , dom_string * axis )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_set_axis`](../document.lm2#L32968):**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_axis(input_table_cell input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd55cbd896cf7ec8"></a>
## `dom_html_table_cell_element_set_bg_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `bg_color` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_set_bg_color ( dom_html_table_cell_element * table_cell , dom_string * bg_color )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_set_bg_color`](../document.lm2#L32979):**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_bg_color(input_table_cell input_bg_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c10295c2f1675b29"></a>
## `dom_html_table_cell_element_set_ch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `ch` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_set_ch ( dom_html_table_cell_element * table_cell , dom_string * ch )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_set_ch`](../document.lm2#L33001):**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_ch(input_table_cell input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13906546941367b8"></a>
## `dom_html_table_cell_element_set_ch_off`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `ch_off` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_set_ch_off ( dom_html_table_cell_element * table_cell , dom_string * ch_off )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_set_ch_off`](../document.lm2#L32990):**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_ch_off(input_table_cell input_ch_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_159b4f81ac0ba10a"></a>
## `dom_html_table_cell_element_set_col_span`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | object dom_html_table_cell_element |
| `col_span` | `dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_set_col_span ( dom_html_table_cell_element * table_cell , dom_ulong col_span )
```

Установите свойство col_span.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_cell_element_set_col_span`](../document.lm2#L32893):**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_col_span(input_table_cell input_col_span)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.c:273](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L273) · [html_tablecell_element.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L92)


<a id="method-capi_370080f7cec285e7"></a>
## `dom_html_table_cell_element_set_headers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `headers` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_set_headers ( dom_html_table_cell_element * table_cell , dom_string * headers )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_set_headers`](../document.lm2#L33012):**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_headers(input_table_cell input_headers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e85be3f2f20ce6e9"></a>
## `dom_html_table_cell_element_set_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `height` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_set_height ( dom_html_table_cell_element * table_cell , dom_string * height )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_set_height`](../document.lm2#L33023):**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_height(input_table_cell input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf6e827514eb137c"></a>
## `dom_html_table_cell_element_set_no_wrap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_table_cell_element` | object dom_html_table_cell_element |
| `no_wrap` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_set_no_wrap ( dom_html_table_cell_element * ele , bool no_wrap )
```

Установите свойство no_wrap.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_cell_element_set_no_wrap`](../document.lm2#L32920):**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_no_wrap(input_ele input_no_wrap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.c:329](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L329) · [html_tablecell_element.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L104)


<a id="method-capi_be8b498e7419e589"></a>
## `dom_html_table_cell_element_set_row_span`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | object dom_html_table_cell_element |
| `row_span` | `dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_set_row_span ( dom_html_table_cell_element * table_cell , dom_ulong row_span )
```

Установите свойство row_span.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_cell_element_set_row_span`](../document.lm2#L32906):**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_row_span(input_table_cell input_row_span)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.c:301](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L301) · [html_tablecell_element.h:98](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L98)


<a id="method-capi_df498e9ac430510c"></a>
## `dom_html_table_cell_element_set_scope`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `scope` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_set_scope ( dom_html_table_cell_element * table_cell , dom_string * scope )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_set_scope`](../document.lm2#L33034):**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_scope(input_table_cell input_scope)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8297dd3719a733f4"></a>
## `dom_html_table_cell_element_set_v_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `v_align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_set_v_align ( dom_html_table_cell_element * table_cell , dom_string * v_align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_set_v_align`](../document.lm2#L33045):**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_v_align(input_table_cell input_v_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c29e0f4cf591fcf"></a>
## `dom_html_table_cell_element_set_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_cell` | `@dom_html_table_cell_element` | — |
| `width` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_cell_element_set_width ( dom_html_table_cell_element * table_cell , dom_string * width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_cell_element_set_width`](../document.lm2#L33056):**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_width(input_table_cell input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecell_element.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf086ae0d6395a37"></a>
## `dom_html_table_col_element_get_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_col` | `@dom_html_table_col_element` | — |
| `align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_col_element_get_align ( dom_html_table_col_element * table_col , dom_string * * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_col_element_get_align`](../document.lm2#L33300):**

```lm2
document\dom\libdom\dom_html_table_col_element_get_align(input_table_col input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c188e2f953473ffa"></a>
## `dom_html_table_col_element_get_ch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_col` | `@dom_html_table_col_element` | — |
| `ch` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_col_element_get_ch ( dom_html_table_col_element * table_col , dom_string * * ch )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_col_element_get_ch`](../document.lm2#L33322):**

```lm2
document\dom\libdom\dom_html_table_col_element_get_ch(input_table_col input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d1a97c9144dca986"></a>
## `dom_html_table_col_element_get_ch_off`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_col` | `@dom_html_table_col_element` | — |
| `ch_off` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_col_element_get_ch_off ( dom_html_table_col_element * table_col , dom_string * * ch_off )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_col_element_get_ch_off`](../document.lm2#L33311):**

```lm2
document\dom\libdom\dom_html_table_col_element_get_ch_off(input_table_col input_ch_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4be38122f1e9ea17"></a>
## `dom_html_table_col_element_get_span`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_col` | `@dom_html_table_col_element` | object dom_html_table_col_element |
| `span` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_col_element_get_span ( dom_html_table_col_element * table_col , int32_t * span )
```

Получить свойство ширины

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_col_element_get_span`](../document.lm2#L33288):**

```lm2
document\dom\libdom\dom_html_table_col_element_get_span(input_table_col input_span)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecol_element.c#L87) · [html_tablecol_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L48)


<a id="method-capi_34a9e439966816da"></a>
## `dom_html_table_col_element_get_v_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_col` | `@dom_html_table_col_element` | — |
| `v_align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_col_element_get_v_align ( dom_html_table_col_element * table_col , dom_string * * v_align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_col_element_get_v_align`](../document.lm2#L33333):**

```lm2
document\dom\libdom\dom_html_table_col_element_get_v_align(input_table_col input_v_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08845ddee151fd97"></a>
## `dom_html_table_col_element_get_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_col` | `@dom_html_table_col_element` | — |
| `width` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_col_element_get_width ( dom_html_table_col_element * table_col , dom_string * * width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_col_element_get_width`](../document.lm2#L33344):**

```lm2
document\dom\libdom\dom_html_table_col_element_get_width(input_table_col input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24f7aa8afa3d9984"></a>
## `dom_html_table_col_element_set_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_col` | `@dom_html_table_col_element` | — |
| `align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_col_element_set_align ( dom_html_table_col_element * table_col , dom_string * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_col_element_set_align`](../document.lm2#L33231):**

```lm2
document\dom\libdom\dom_html_table_col_element_set_align(input_table_col input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7138dffad50a6383"></a>
## `dom_html_table_col_element_set_ch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_col` | `@dom_html_table_col_element` | — |
| `ch` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_col_element_set_ch ( dom_html_table_col_element * table_col , dom_string * ch )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_col_element_set_ch`](../document.lm2#L33253):**

```lm2
document\dom\libdom\dom_html_table_col_element_set_ch(input_table_col input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b1e2d6f4ee2d606"></a>
## `dom_html_table_col_element_set_ch_off`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_col` | `@dom_html_table_col_element` | — |
| `ch_off` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_col_element_set_ch_off ( dom_html_table_col_element * table_col , dom_string * ch_off )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_col_element_set_ch_off`](../document.lm2#L33242):**

```lm2
document\dom\libdom\dom_html_table_col_element_set_ch_off(input_table_col input_ch_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35be6466d55cf723"></a>
## `dom_html_table_col_element_set_span`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_col` | `@dom_html_table_col_element` | object dom_html_table_col_element |
| `span` | `uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_col_element_set_span ( dom_html_table_col_element * table_col , uint32_t span )
```

Установите свойство ширины

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_col_element_set_span`](../document.lm2#L33357):**

```lm2
document\dom\libdom\dom_html_table_col_element_set_span(input_table_col input_span)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecol_element.c#L99) · [html_tablecol_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L51)


<a id="method-capi_7ae555027d82ab74"></a>
## `dom_html_table_col_element_set_v_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_col` | `@dom_html_table_col_element` | — |
| `v_align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_col_element_set_v_align ( dom_html_table_col_element * table_col , dom_string * v_align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_col_element_set_v_align`](../document.lm2#L33264):**

```lm2
document\dom\libdom\dom_html_table_col_element_set_v_align(input_table_col input_v_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ee5c98835baa2ed1"></a>
## `dom_html_table_col_element_set_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_col` | `@dom_html_table_col_element` | — |
| `width` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_col_element_set_width ( dom_html_table_col_element * table_col , dom_string * width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_col_element_set_width`](../document.lm2#L33275):**

```lm2
document\dom\libdom\dom_html_table_col_element_set_width(input_table_col input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablecol_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_187f090cba1fc744"></a>
## `dom_html_table_element_create_caption`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_element` | object dom_html_table_element |
| `caption` | `@@dom_html_element` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_create_caption ( dom_html_table_element * element , dom_html_element * * caption )
```

Получить или создать заголовок таблицы

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_element_create_caption`](../document.lm2#L33566):**

```lm2
document\dom\libdom\dom_html_table_element_create_caption(input_element input_caption)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:445](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L445) · [html_table_element.h:100](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L100)


<a id="method-capi_cb193551fd4a003f"></a>
## `dom_html_table_element_create_t_foot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_element` | object dom_html_table_element |
| `t_foot` | `@@dom_html_element` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_create_t_foot ( dom_html_table_element * element , dom_html_element * * t_foot )
```

Получите или создайте ножку стола

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_element_create_t_foot`](../document.lm2#L33579):**

```lm2
document\dom\libdom\dom_html_table_element_create_t_foot(input_element input_t_foot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:518](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L518) · [html_table_element.h:114](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L114)


<a id="method-capi_0f8b6e8b5e9792ac"></a>
## `dom_html_table_element_create_t_head`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_element` | object dom_html_table_element |
| `t_head` | `@@dom_html_element` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_create_t_head ( dom_html_table_element * element , dom_html_element * * t_head )
```

Получить или создать заголовок таблицы

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_element_create_t_head`](../document.lm2#L33592):**

```lm2
document\dom\libdom\dom_html_table_element_create_t_head(input_element input_t_head)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:594](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L594) · [html_table_element.h:107](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L107)


<a id="method-capi_bc91010144783839"></a>
## `dom_html_table_element_delete_caption`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_element` | object dom_html_table_element |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_delete_caption ( dom_html_table_element * element )
```

Удалить заголовок таблицы, если он существует.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_element_delete_caption`](../document.lm2#L36601):**

```lm2
document\dom\libdom\dom_html_table_element_delete_caption(input_element)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:491](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L491) · [html_table_element.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L104)


<a id="method-capi_087ff465031dc21e"></a>
## `dom_html_table_element_delete_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_element` | object dom_html_table_element |
| `index` | `int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_delete_row ( dom_html_table_element * element , int32_t index )
```

Удалить заголовок таблицы, если он существует.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_element_delete_row`](../document.lm2#L33371):**

```lm2
document\dom\libdom\dom_html_table_element_delete_row(input_element input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:903](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L903) · [html_table_element.h:125](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L125)


<a id="method-capi_980c7403605c795e"></a>
## `dom_html_table_element_delete_t_foot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_element` | object dom_html_table_element |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_delete_t_foot ( dom_html_table_element * element )
```

Удалить таблицу Foot, если она существует.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_element_delete_t_foot`](../document.lm2#L36608):**

```lm2
document\dom\libdom\dom_html_table_element_delete_t_foot(input_element)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:567](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L567) · [html_table_element.h:118](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L118)


<a id="method-capi_4e0dc51d82d56e0c"></a>
## `dom_html_table_element_delete_t_head`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_element` | object dom_html_table_element |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_delete_t_head ( dom_html_table_element * element )
```

Удалить заголовок таблицы, если он существует.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_element_delete_t_head`](../document.lm2#L36615):**

```lm2
document\dom\libdom\dom_html_table_element_delete_t_head(input_element)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:644](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L644) · [html_table_element.h:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L111)


<a id="method-capi_b473a89a2c0656dc"></a>
## `dom_html_table_element_get_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_get_align ( dom_html_table_element * table , dom_string * * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_get_align`](../document.lm2#L33642):**

```lm2
document\dom\libdom\dom_html_table_element_get_align(input_table input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa1a17cafd19030d"></a>
## `dom_html_table_element_get_bg_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `bg_color` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_get_bg_color ( dom_html_table_element * table , dom_string * * bg_color )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_get_bg_color`](../document.lm2#L33653):**

```lm2
document\dom\libdom\dom_html_table_element_get_bg_color(input_table input_bg_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:52](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_90388615679fec09"></a>
## `dom_html_table_element_get_border`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `border` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_get_border ( dom_html_table_element * table , dom_string * * border )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_get_border`](../document.lm2#L33664):**

```lm2
document\dom\libdom\dom_html_table_element_get_border(input_table input_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:58](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d1da6617797d345"></a>
## `dom_html_table_element_get_caption`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_element` | object dom_html_table_element |
| `caption` | `@@dom_html_table_caption_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_get_caption ( dom_html_table_element * element , dom_html_table_caption_element * * caption )
```

Получить заголовок Атрибут

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_get_caption`](../document.lm2#L33605):**

```lm2
document\dom\libdom\dom_html_table_element_get_caption(input_element input_caption)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L200) · [html_table_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L22)


<a id="method-capi_9fd8d3487d0075ad"></a>
## `dom_html_table_element_get_cell_padding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `cell_padding` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_get_cell_padding ( dom_html_table_element * table , dom_string * * cell_padding )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_get_cell_padding`](../document.lm2#L33675):**

```lm2
document\dom\libdom\dom_html_table_element_get_cell_padding(input_table input_cell_padding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e271bbf4f3079bac"></a>
## `dom_html_table_element_get_cell_spacing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `cell_spacing` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_get_cell_spacing ( dom_html_table_element * table , dom_string * * cell_spacing )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_get_cell_spacing`](../document.lm2#L33686):**

```lm2
document\dom\libdom\dom_html_table_element_get_cell_spacing(input_table input_cell_spacing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0bd4003bc448b5b9"></a>
## `dom_html_table_element_get_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `frame` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_get_frame ( dom_html_table_element * table , dom_string * * frame )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_get_frame`](../document.lm2#L33697):**

```lm2
document\dom\libdom\dom_html_table_element_get_frame(input_table input_frame)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35a323ac58e0482d"></a>
## `dom_html_table_element_get_rows`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_element` | object dom_html_table_element |
| `rows` | `@@dom_html_collection` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_get_rows ( dom_html_table_element * element , dom_html_collection * * rows )
```

Получить коллекцию строк

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_element_get_rows`](../document.lm2#L33539):**

```lm2
document\dom\libdom\dom_html_table_element_get_rows(input_element input_rows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:394](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L394) · [html_table_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L40)


<a id="method-capi_db010afe0722d046"></a>
## `dom_html_table_element_get_rules`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `rules` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_get_rules ( dom_html_table_element * table , dom_string * * rules )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_get_rules`](../document.lm2#L33708):**

```lm2
document\dom\libdom\dom_html_table_element_get_rules(input_table input_rules)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a2c8a5712c40c54"></a>
## `dom_html_table_element_get_summary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `summary` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_get_summary ( dom_html_table_element * table , dom_string * * summary )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_get_summary`](../document.lm2#L33719):**

```lm2
document\dom\libdom\dom_html_table_element_get_summary(input_table input_summary)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a372078298c5183"></a>
## `dom_html_table_element_get_t_bodies`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_element` | object dom_html_table_element |
| `t_bodies` | `@@dom_html_collection` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_get_t_bodies ( dom_html_table_element * element , dom_html_collection * * t_bodies )
```

Получите коллекцию tBodies.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_element_get_t_bodies`](../document.lm2#L33552):**

```lm2
document\dom\libdom\dom_html_table_element_get_t_bodies(input_element input_t_bodies)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:428](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L428) · [html_table_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L43)


<a id="method-capi_3c9bc747b814e911"></a>
## `dom_html_table_element_get_t_foot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_element` | object dom_html_table_element |
| `t_foot` | `@@dom_html_table_section_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_get_t_foot ( dom_html_table_element * element , dom_html_table_section_element * * t_foot )
```

Получите атрибут t_foot.

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_get_t_foot`](../document.lm2#L33618):**

```lm2
document\dom\libdom\dom_html_table_element_get_t_foot(input_element input_t_foot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:317](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L317) · [html_table_element.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L34)


<a id="method-capi_ffcb674566d17226"></a>
## `dom_html_table_element_get_t_head`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_element` | object dom_html_table_element |
| `t_head` | `@@dom_html_table_section_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_get_t_head ( dom_html_table_element * element , dom_html_table_section_element * * t_head )
```

Получите атрибут t_head.

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_get_t_head`](../document.lm2#L33630):**

```lm2
document\dom\libdom\dom_html_table_element_get_t_head(input_element input_t_head)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:259](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L259) · [html_table_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L28)


<a id="method-capi_1f627f46348f578d"></a>
## `dom_html_table_element_get_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `width` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_get_width ( dom_html_table_element * table , dom_string * * width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_get_width`](../document.lm2#L33730):**

```lm2
document\dom\libdom\dom_html_table_element_get_width(input_table input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:94](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff26a79e893e6a8b"></a>
## `dom_html_table_element_insert_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_element` | object dom_html_table_element |
| `index` | `int32_t` | index для вставки строки |
| `row_out` | `@@dom_html_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_insert_row ( dom_html_table_element * element , int32_t index , dom_html_element * * row_out )
```

Вставьте новую строку в таблицу

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_element_insert_row`](../document.lm2#L33387):**

```lm2
document\dom\libdom\dom_html_table_element_insert_row(input_element input_index input_row_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:730](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L730) · [html_table_element.h:121](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L121)


<a id="method-capi_9a401d3645173c02"></a>
## `dom_html_table_element_set_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_set_align ( dom_html_table_element * table , dom_string * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_set_align`](../document.lm2#L33437):**

```lm2
document\dom\libdom\dom_html_table_element_set_align(input_table input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f174fe0a00aa70e8"></a>
## `dom_html_table_element_set_bg_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `bg_color` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_set_bg_color ( dom_html_table_element * table , dom_string * bg_color )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_set_bg_color`](../document.lm2#L33448):**

```lm2
document\dom\libdom\dom_html_table_element_set_bg_color(input_table input_bg_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aa170241b3748787"></a>
## `dom_html_table_element_set_border`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `border` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_set_border ( dom_html_table_element * table , dom_string * border )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_set_border`](../document.lm2#L33459):**

```lm2
document\dom\libdom\dom_html_table_element_set_border(input_table input_border)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e7f265a2a9f1dc4"></a>
## `dom_html_table_element_set_caption`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_element` | object dom_html_table_element object dom_html_table_element |
| `caption` | `@dom_html_table_caption_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_set_caption ( dom_html_table_element * element , dom_html_table_caption_element * caption )
```

Установите атрибут заголовка

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_set_caption`](../document.lm2#L33400):**

```lm2
document\dom\libdom\dom_html_table_element_set_caption(input_element input_caption)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:227](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L227) · [html_table_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L25)


<a id="method-capi_e081becaa0e2ce3b"></a>
## `dom_html_table_element_set_cell_padding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `cell_padding` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_set_cell_padding ( dom_html_table_element * table , dom_string * cell_padding )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_set_cell_padding`](../document.lm2#L33470):**

```lm2
document\dom\libdom\dom_html_table_element_set_cell_padding(input_table input_cell_padding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:67](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e7c9642e4723831b"></a>
## `dom_html_table_element_set_cell_spacing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `cell_spacing` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_set_cell_spacing ( dom_html_table_element * table , dom_string * cell_spacing )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_set_cell_spacing`](../document.lm2#L33481):**

```lm2
document\dom\libdom\dom_html_table_element_set_cell_spacing(input_table input_cell_spacing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34592fcfe5e17ddf"></a>
## `dom_html_table_element_set_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `frame` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_set_frame ( dom_html_table_element * table , dom_string * frame )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_set_frame`](../document.lm2#L33492):**

```lm2
document\dom\libdom\dom_html_table_element_set_frame(input_table input_frame)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cb8e3b130c8d8b36"></a>
## `dom_html_table_element_set_rules`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `rules` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_set_rules ( dom_html_table_element * table , dom_string * rules )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_set_rules`](../document.lm2#L33503):**

```lm2
document\dom\libdom\dom_html_table_element_set_rules(input_table input_rules)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:85](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8eda634145b9bc91"></a>
## `dom_html_table_element_set_summary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `summary` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_set_summary ( dom_html_table_element * table , dom_string * summary )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_set_summary`](../document.lm2#L33514):**

```lm2
document\dom\libdom\dom_html_table_element_set_summary(input_table input_summary)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d850e5c0c7eb62e"></a>
## `dom_html_table_element_set_t_foot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_element` | object dom_html_table_element |
| `t_foot` | `@dom_html_table_section_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_set_t_foot ( dom_html_table_element * element , dom_html_table_section_element * t_foot )
```

Установите атрибут t_foot.

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_set_t_foot`](../document.lm2#L33413):**

```lm2
document\dom\libdom\dom_html_table_element_set_t_foot(input_element input_t_foot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:344](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L344) · [html_table_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L37)


<a id="method-capi_0e37df86724cf993"></a>
## `dom_html_table_element_set_t_head`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_element` | object dom_html_table_element object dom_html_table_element |
| `t_head` | `@dom_html_table_section_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_set_t_head ( dom_html_table_element * element , dom_html_table_section_element * t_head )
```

Установите атрибут t_head.

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_set_t_head`](../document.lm2#L33425):**

```lm2
document\dom\libdom\dom_html_table_element_set_t_head(input_element input_t_head)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.c:285](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L285) · [html_table_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L31)


<a id="method-capi_b730a65f92bf55cb"></a>
## `dom_html_table_element_set_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_element` | — |
| `width` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_element_set_width ( dom_html_table_element * table , dom_string * width )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_element_set_width`](../document.lm2#L33525):**

```lm2
document\dom\libdom\dom_html_table_element_set_width(input_table input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_table_element.h:97](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efa90f303973d442"></a>
## `dom_html_table_row_element_delete_cell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_row_element` | object dom_html_table_row_element |
| `index` | `int32_t` | index узла ячейки, который необходимо удалить. |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_row_element_delete_cell ( dom_html_table_row_element * element , int32_t index )
```

Удалить ячейку по заданному index

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_row_element_delete_cell`](../document.lm2#L33744):**

```lm2
document\dom\libdom\dom_html_table_row_element_delete_cell(input_element input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.c:426](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L426) · [html_tablerow_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L60)


<a id="method-capi_2703fab552c3eea1"></a>
## `dom_html_table_row_element_get_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_row_element` | — |
| `align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_row_element_get_align ( dom_html_table_row_element * table , dom_string * * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_row_element_get_align`](../document.lm2#L33869):**

```lm2
document\dom\libdom\dom_html_table_row_element_get_align(input_table input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c424fe25c67c51b"></a>
## `dom_html_table_row_element_get_bg_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_row_element` | — |
| `bg_color` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_row_element_get_bg_color ( dom_html_table_row_element * table , dom_string * * bg_color )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_row_element_get_bg_color`](../document.lm2#L33880):**

```lm2
document\dom\libdom\dom_html_table_row_element_get_bg_color(input_table input_bg_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_163e0611e5cfed46"></a>
## `dom_html_table_row_element_get_cells`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_row_element` | object dom_html_table_element |
| `cells` | `@@dom_html_collection` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_row_element_get_cells ( dom_html_table_row_element * element , dom_html_collection * * cells )
```

Получить коллекцию Cells

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_row_element_get_cells`](../document.lm2#L33857):**

```lm2
document\dom\libdom\dom_html_table_row_element_get_cells(input_element input_cells)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.c:343](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L343) · [html_tablerow_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L56)


<a id="method-capi_973a6ba63d42786e"></a>
## `dom_html_table_row_element_get_ch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_row_element` | — |
| `ch` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_row_element_get_ch ( dom_html_table_row_element * table , dom_string * * ch )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_row_element_get_ch`](../document.lm2#L33902):**

```lm2
document\dom\libdom\dom_html_table_row_element_get_ch(input_table input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d69ec8086a80cf5"></a>
## `dom_html_table_row_element_get_ch_off`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_row_element` | — |
| `ch_off` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_row_element_get_ch_off ( dom_html_table_row_element * table , dom_string * * ch_off )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_row_element_get_ch_off`](../document.lm2#L33891):**

```lm2
document\dom\libdom\dom_html_table_row_element_get_ch_off(input_table input_ch_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50a83641e22ef8f6"></a>
## `dom_html_table_row_element_get_row_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_row_element` | — |
| `index` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_row_element_get_row_index ( dom_html_table_row_element * table , int32_t * index )
```

Получить index строки в логическом порядке

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_row_element_get_row_index`](../document.lm2#L33830):**

```lm2
document\dom\libdom\dom_html_table_row_element_get_row_index(input_table input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.c:196](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L196) · [html_tablerow_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L50)


<a id="method-capi_30c67cd5cb2e7ed8"></a>
## `dom_html_table_row_element_get_section_row_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_row` | `@dom_html_table_row_element` | — |
| `section_row_index` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_row_element_get_section_row_index ( dom_html_table_row_element * table_row , int32_t * section_row_index )
```

Получить index строки в ее разделе

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_row_element_get_section_row_index`](../document.lm2#L33843):**

```lm2
document\dom\libdom\dom_html_table_row_element_get_section_row_index(input_table_row input_section_row_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.c:293](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L293) · [html_tablerow_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L53)


<a id="method-capi_5c15b3d51787e78c"></a>
## `dom_html_table_row_element_get_v_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_row_element` | — |
| `v_align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_row_element_get_v_align ( dom_html_table_row_element * table , dom_string * * v_align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_row_element_get_v_align`](../document.lm2#L33913):**

```lm2
document\dom\libdom\dom_html_table_row_element_get_v_align(input_table input_v_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cddb5d3527342110"></a>
## `dom_html_table_row_element_insert_cell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_row_element` | object dom_html_table_row_element |
| `index` | `int32_t` | index узла ячейки, который необходимо вставить. |
| `cell` | `@@dom_html_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_row_element_insert_cell ( dom_html_table_row_element * element , int32_t index , dom_html_element * * cell )
```

Вставить ячейку перед данным index

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_row_element_insert_cell`](../document.lm2#L33760):**

```lm2
document\dom\libdom\dom_html_table_row_element_insert_cell(input_element input_index input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.c:359](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L359) · [html_tablerow_element.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L64)


<a id="method-capi_39e3b69f1ab564c9"></a>
## `dom_html_table_row_element_set_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_row_element` | — |
| `align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_row_element_set_align ( dom_html_table_row_element * table , dom_string * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_row_element_set_align`](../document.lm2#L33772):**

```lm2
document\dom\libdom\dom_html_table_row_element_set_align(input_table input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23a87d7bcefc3f20"></a>
## `dom_html_table_row_element_set_bg_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_row_element` | — |
| `bg_color` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_row_element_set_bg_color ( dom_html_table_row_element * table , dom_string * bg_color )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_row_element_set_bg_color`](../document.lm2#L33783):**

```lm2
document\dom\libdom\dom_html_table_row_element_set_bg_color(input_table input_bg_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6089a2411282165e"></a>
## `dom_html_table_row_element_set_ch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_row_element` | — |
| `ch` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_row_element_set_ch ( dom_html_table_row_element * table , dom_string * ch )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_row_element_set_ch`](../document.lm2#L33805):**

```lm2
document\dom\libdom\dom_html_table_row_element_set_ch(input_table input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cde6fcf4f5237469"></a>
## `dom_html_table_row_element_set_ch_off`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_row_element` | — |
| `ch_off` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_row_element_set_ch_off ( dom_html_table_row_element * table , dom_string * ch_off )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_row_element_set_ch_off`](../document.lm2#L33794):**

```lm2
document\dom\libdom\dom_html_table_row_element_set_ch_off(input_table input_ch_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3a978eaa11178fc"></a>
## `dom_html_table_row_element_set_v_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@dom_html_table_row_element` | — |
| `v_align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_row_element_set_v_align ( dom_html_table_row_element * table , dom_string * v_align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_row_element_set_v_align`](../document.lm2#L33816):**

```lm2
document\dom\libdom\dom_html_table_row_element_set_v_align(input_table input_v_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablerow_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e3d4fee4b93ab51"></a>
## `dom_html_table_section_element_delete_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_section_element` | object dom_html_table_section_element |
| `index` | `int32_t` | index узла строки, который необходимо удалить. |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_section_element_delete_row ( dom_html_table_section_element * element , int32_t index )
```

Удалить строку по заданному index

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_section_element_delete_row`](../document.lm2#L33927):**

```lm2
document\dom\libdom\dom_html_table_section_element_delete_row(input_element input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.c:290](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablesection_element.c#L290) · [html_tablesection_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L54)


<a id="method-capi_20d7c17124f43f22"></a>
## `dom_html_table_section_element_get_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_section` | `@dom_html_table_section_element` | — |
| `align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_section_element_get_align ( dom_html_table_section_element * table_section , dom_string * * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_section_element_get_align`](../document.lm2#L34014):**

```lm2
document\dom\libdom\dom_html_table_section_element_get_align(input_table_section input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_986b151785d76786"></a>
## `dom_html_table_section_element_get_ch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_section` | `@dom_html_table_section_element` | — |
| `ch` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_section_element_get_ch ( dom_html_table_section_element * table_section , dom_string * * ch )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_section_element_get_ch`](../document.lm2#L34036):**

```lm2
document\dom\libdom\dom_html_table_section_element_get_ch(input_table_section input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_43d5d72ddba8fd81"></a>
## `dom_html_table_section_element_get_ch_off`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_section` | `@dom_html_table_section_element` | — |
| `ch_off` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_section_element_get_ch_off ( dom_html_table_section_element * table_section , dom_string * * ch_off )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_section_element_get_ch_off`](../document.lm2#L34025):**

```lm2
document\dom\libdom\dom_html_table_section_element_get_ch_off(input_table_section input_ch_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93dd0a21d9ba0bc3"></a>
## `dom_html_table_section_element_get_rows`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_section` | `@dom_html_table_section_element` | object dom_html_table_section_element |
| `rows` | `@@dom_html_collection` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_section_element_get_rows ( dom_html_table_section_element * table_section , dom_html_collection * * rows )
```

Получить коллекцию строк

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_section_element_get_rows`](../document.lm2#L34002):**

```lm2
document\dom\libdom\dom_html_table_section_element_get_rows(input_table_section input_rows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.c:207](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablesection_element.c#L207) · [html_tablesection_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L47)


<a id="method-capi_8062387995cf464d"></a>
## `dom_html_table_section_element_get_v_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_section` | `@dom_html_table_section_element` | — |
| `v_align` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_section_element_get_v_align ( dom_html_table_section_element * table_section , dom_string * * v_align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_section_element_get_v_align`](../document.lm2#L34047):**

```lm2
document\dom\libdom\dom_html_table_section_element_get_v_align(input_table_section input_v_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e43615b82e8308ca"></a>
## `dom_html_table_section_element_insert_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `element` | `@dom_html_table_section_element` | object dom_html_table_section_element |
| `index` | `int32_t` | index узла строки, который необходимо вставить. |
| `new_row` | `@@dom_html_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_section_element_insert_row ( dom_html_table_section_element * element , int32_t index , dom_html_element * * new_row )
```

Вставить строку перед данным index

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_table_section_element_insert_row`](../document.lm2#L33943):**

```lm2
document\dom\libdom\dom_html_table_section_element_insert_row(input_element input_index input_new_row)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.c:223](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablesection_element.c#L223) · [html_tablesection_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L50)


<a id="method-capi_bfed6a2cdfc1bd76"></a>
## `dom_html_table_section_element_set_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_section` | `@dom_html_table_section_element` | — |
| `align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_section_element_set_align ( dom_html_table_section_element * table_section , dom_string * align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_section_element_set_align`](../document.lm2#L33955):**

```lm2
document\dom\libdom\dom_html_table_section_element_set_align(input_table_section input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73da1feecc841468"></a>
## `dom_html_table_section_element_set_ch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_section` | `@dom_html_table_section_element` | — |
| `ch` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_section_element_set_ch ( dom_html_table_section_element * table_section , dom_string * ch )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_section_element_set_ch`](../document.lm2#L33977):**

```lm2
document\dom\libdom\dom_html_table_section_element_set_ch(input_table_section input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_97d0256dbb2d8e24"></a>
## `dom_html_table_section_element_set_ch_off`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_section` | `@dom_html_table_section_element` | — |
| `ch_off` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_section_element_set_ch_off ( dom_html_table_section_element * table_section , dom_string * ch_off )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_section_element_set_ch_off`](../document.lm2#L33966):**

```lm2
document\dom\libdom\dom_html_table_section_element_set_ch_off(input_table_section input_ch_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8f6ec26b6fe286b"></a>
## `dom_html_table_section_element_set_v_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table_section` | `@dom_html_table_section_element` | — |
| `v_align` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_table_section_element_set_v_align ( dom_html_table_section_element * table_section , dom_string * v_align )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_table_section_element_set_v_align`](../document.lm2#L33988):**

```lm2
document\dom\libdom\dom_html_table_section_element_set_v_align(input_table_section input_v_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_tablesection_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5834803e39f58b3d"></a>
## `dom_html_text_area_element_blur`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_text_area_element` | object формы |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_blur ( dom_html_text_area_element * ele )
```

Размытие этого элемента управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_text_area_element_blur`](../document.lm2#L36627):**

```lm2
document\dom\libdom\dom_html_text_area_element_blur(input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:464](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L464) · [html_text_area_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L78)


<a id="method-capi_58fa931c5f79750b"></a>
## `dom_html_text_area_element_focus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_text_area_element` | object формы |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_focus ( dom_html_text_area_element * ele )
```

Сосредоточьте этот элемент управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_text_area_element_focus`](../document.lm2#L36634):**

```lm2
document\dom\libdom\dom_html_text_area_element_focus(input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:484](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L484) · [html_text_area_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L79)


<a id="method-capi_3a4c98494b4f54d1"></a>
## `dom_html_text_area_element_get_access_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | — |
| `access_key` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_get_access_key ( dom_html_text_area_element * text_area , dom_string * * access_key )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_text_area_element_get_access_key`](../document.lm2#L34208):**

```lm2
document\dom\libdom\dom_html_text_area_element_get_access_key(input_text_area input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5b12ee2bdf69728"></a>
## `dom_html_text_area_element_get_cols`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | — |
| `cols` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_get_cols ( dom_html_text_area_element * text_area , int32_t * cols )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_text_area_element_get_cols`](../document.lm2#L34135):**

```lm2
document\dom\libdom\dom_html_text_area_element_get_cols(input_text_area input_cols)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e6ccc14cba74d18b"></a>
## `dom_html_text_area_element_get_default_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | object dom_html_text_area_element |
| `default_value` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_get_default_value ( dom_html_text_area_element * text_area , dom_string * * default_value )
```

Получите свойство defaultValue.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_text_area_element_get_default_value`](../document.lm2#L34221):**

```lm2
document\dom\libdom\dom_html_text_area_element_get_default_value(input_text_area input_default_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:164](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L164) · [html_text_area_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L18)


<a id="method-capi_849548b24122d699"></a>
## `dom_html_text_area_element_get_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | object dom_html_text_area_element |
| `disabled` | `@native_bool` | Возвращенный статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_get_disabled ( dom_html_text_area_element * text_area , bool * disabled )
```

Получить инвалидное имущество

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_text_area_element_get_disabled`](../document.lm2#L34171):**

```lm2
document\dom\libdom\dom_html_text_area_element_get_disabled(input_text_area input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:108](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L108) · [html_text_area_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L33)


<a id="method-capi_e0f4f75a52870ea2"></a>
## `dom_html_text_area_element_get_form`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | — |
| `form` | `@@dom_html_form_element` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_get_form ( dom_html_text_area_element * text_area , dom_html_form_element * * form )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_text_area_element_get_form`](../document.lm2#L34196):**

```lm2
document\dom\libdom\dom_html_text_area_element_get_form(input_text_area input_form)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2aadcf3288c98bc1"></a>
## `dom_html_text_area_element_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | — |
| `name` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_get_name ( dom_html_text_area_element * text_area , dom_string * * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_text_area_element_get_name`](../document.lm2#L34232):**

```lm2
document\dom\libdom\dom_html_text_area_element_get_name(input_text_area input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1dffd820ec8353b1"></a>
## `dom_html_text_area_element_get_read_only`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | object dom_html_text_area_element |
| `read_only` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_get_read_only ( dom_html_text_area_element * text_area , bool * read_only )
```

Получите свойство readOnly.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_text_area_element_get_read_only`](../document.lm2#L34184):**

```lm2
document\dom\libdom\dom_html_text_area_element_get_read_only(input_text_area input_read_only)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:136](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L136) · [html_text_area_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L57)


<a id="method-capi_f87ca8e1ec325103"></a>
## `dom_html_text_area_element_get_rows`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | — |
| `rows` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_get_rows ( dom_html_text_area_element * text_area , int32_t * rows )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_text_area_element_get_rows`](../document.lm2#L34146):**

```lm2
document\dom\libdom\dom_html_text_area_element_get_rows(input_text_area input_rows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a15595e2059bbaa"></a>
## `dom_html_text_area_element_get_tab_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | — |
| `tab_index` | `@int32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_get_tab_index ( dom_html_text_area_element * text_area , int32_t * tab_index )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_text_area_element_get_tab_index`](../document.lm2#L34157):**

```lm2
document\dom\libdom\dom_html_text_area_element_get_tab_index(input_text_area input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff68915e4fa87800"></a>
## `dom_html_text_area_element_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | — |
| `type` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_get_type ( dom_html_text_area_element * text_area , dom_string * * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_text_area_element_get_type`](../document.lm2#L34243):**

```lm2
document\dom\libdom\dom_html_text_area_element_get_type(input_text_area input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08a066ac532aea5a"></a>
## `dom_html_text_area_element_get_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | object dom_html_text_area_element |
| `value` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_get_value ( dom_html_text_area_element * text_area , dom_string * * value )
```

Получить свойство значения

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_text_area_element_get_value`](../document.lm2#L34256):**

```lm2
document\dom\libdom\dom_html_text_area_element_get_value(input_text_area input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:214](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L214) · [html_text_area_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L72)


<a id="method-capi_d1ba941f6b32a98c"></a>
## `dom_html_text_area_element_select`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_text_area_element` | object формы |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_select ( dom_html_text_area_element * ele )
```

Выберите этот элемент управления

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_text_area_element_select`](../document.lm2#L36641):**

```lm2
document\dom\libdom\dom_html_text_area_element_select(input_ele)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:504](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L504) · [html_text_area_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L80)


<a id="method-capi_3ced66a9ef5ea515"></a>
## `dom_html_text_area_element_set_access_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | — |
| `access_key` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_set_access_key ( dom_html_text_area_element * text_area , dom_string * access_key )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_text_area_element_set_access_key`](../document.lm2#L34086):**

```lm2
document\dom\libdom\dom_html_text_area_element_set_access_key(input_text_area input_access_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2671760ae9a61793"></a>
## `dom_html_text_area_element_set_cols`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | — |
| `cols` | `uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_set_cols ( dom_html_text_area_element * text_area , uint32_t cols )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_text_area_element_set_cols`](../document.lm2#L34268):**

```lm2
document\dom\libdom\dom_html_text_area_element_set_cols(input_text_area input_cols)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ebf24f00a2147ff0"></a>
## `dom_html_text_area_element_set_default_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | object dom_html_text_area_element |
| `default_value` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_set_default_value ( dom_html_text_area_element * text_area , dom_string * default_value )
```

Установите свойство defaultValue.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_text_area_element_set_default_value`](../document.lm2#L34099):**

```lm2
document\dom\libdom\dom_html_text_area_element_set_default_value(input_text_area input_default_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:192](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L192) · [html_text_area_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L21)


<a id="method-capi_db061440ab21df20"></a>
## `dom_html_text_area_element_set_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | object dom_html_text_area_element |
| `disabled` | `native_bool` | Статус |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_set_disabled ( dom_html_text_area_element * text_area , bool disabled )
```

Установить отключенное свойство

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_text_area_element_set_disabled`](../document.lm2#L34061):**

```lm2
document\dom\libdom\dom_html_text_area_element_set_disabled(input_text_area input_disabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:122](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L122) · [html_text_area_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L36)


<a id="method-capi_f5fd45fda6412908"></a>
## `dom_html_text_area_element_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | — |
| `name` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_set_name ( dom_html_text_area_element * text_area , dom_string * name )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_text_area_element_set_name`](../document.lm2#L34110):**

```lm2
document\dom\libdom\dom_html_text_area_element_set_name(input_text_area input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9063d959d5bb97d8"></a>
## `dom_html_text_area_element_set_read_only`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | object dom_html_text_area_element |
| `read_only` | `native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_set_read_only ( dom_html_text_area_element * text_area , bool read_only )
```

Установите свойство readOnly.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_text_area_element_set_read_only`](../document.lm2#L34074):**

```lm2
document\dom\libdom\dom_html_text_area_element_set_read_only(input_text_area input_read_only)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L150) · [html_text_area_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L60)


<a id="method-capi_49fdcdefee9fc2d4"></a>
## `dom_html_text_area_element_set_rows`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | — |
| `rows` | `uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_set_rows ( dom_html_text_area_element * text_area , uint32_t rows )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_text_area_element_set_rows`](../document.lm2#L34279):**

```lm2
document\dom\libdom\dom_html_text_area_element_set_rows(input_text_area input_rows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b867f43a4314063"></a>
## `dom_html_text_area_element_set_tab_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | — |
| `tab_index` | `uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_set_tab_index ( dom_html_text_area_element * text_area , uint32_t tab_index )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_text_area_element_set_tab_index`](../document.lm2#L34290):**

```lm2
document\dom\libdom\dom_html_text_area_element_set_tab_index(input_text_area input_tab_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1193afdccb8e0d41"></a>
## `dom_html_text_area_element_set_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text_area` | `@dom_html_text_area_element` | object dom_html_text_area_element |
| `value` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_text_area_element_set_value ( dom_html_text_area_element * text_area , dom_string * value )
```

Установите свойство значения

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_html_text_area_element_set_value`](../document.lm2#L34123):**

```lm2
document\dom\libdom\dom_html_text_area_element_set_value(input_text_area input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_text_area_element.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L247) · [html_text_area_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L75)


<a id="method-capi_69e11e43ba218a39"></a>
## `dom_html_title_element_get_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_title_element` | Титульный элемент |
| `text` | `@@dom_string` | Возвращенный текст |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_title_element_get_text ( dom_html_title_element * ele , dom_string * * text )
```

Получить текст заголовка

**Результат:** DOM_NO_ERR в случае успеха, присваивается dom_exception в случае неудачи.

**Форма вызова [`dom_html_title_element_get_text`](../document.lm2#L34318):**

```lm2
document\dom\libdom\dom_html_title_element_get_text(input_ele input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_title_element.c:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_title_element.c#L150) · [html_title_element.h:16](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_title_element.h#L16)


<a id="method-capi_7bc11c7bdbc4f44a"></a>
## `dom_html_title_element_set_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_title_element` | Титульный элемент |
| `text` | `@dom_string` | Текстовые данные, которые будут установлены |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_title_element_set_text ( dom_html_title_element * ele , dom_string * text )
```

Установить текст заголовка

**Результат:** DOM_NO_ERR в случае успеха, присваивается dom_exception в случае неудачи.

**Форма вызова [`dom_html_title_element_set_text`](../document.lm2#L34304):**

```lm2
document\dom\libdom\dom_html_title_element_set_text(input_ele input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_title_element.c:163](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_title_element.c#L163) · [html_title_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_title_element.h#L19)


<a id="method-capi_5a21269799c0bc0f"></a>
## `dom_html_u_list_element_get_compact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_u_list_element` | object dom_html_u_list_element |
| `compact` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_u_list_element_get_compact ( dom_html_u_list_element * ele , bool * compact )
```

Получите компактное свойство

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_u_list_element_get_compact`](../document.lm2#L34356):**

```lm2
document\dom\libdom\dom_html_u_list_element_get_compact(input_ele input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_ulist_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_ulist_element.c#L87) · [html_ulist_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_ulist_element.h#L17)


<a id="method-capi_0b4dad24fbf5bdd1"></a>
## `dom_html_u_list_element_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_u_list_element` | — |
| `type` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_u_list_element_get_type ( dom_html_u_list_element * ele , dom_string * * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_u_list_element_get_type`](../document.lm2#L34368):**

```lm2
document\dom\libdom\dom_html_u_list_element_get_type(input_ele input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_ulist_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_ulist_element.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_421dbc6c33a34347"></a>
## `dom_html_u_list_element_set_compact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_u_list_element` | object dom_html_u_list_element |
| `compact` | `native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_u_list_element_set_compact ( dom_html_u_list_element * ele , bool compact )
```

Установите компактное свойство

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_u_list_element_set_compact`](../document.lm2#L34331):**

```lm2
document\dom\libdom\dom_html_u_list_element_set_compact(input_ele input_compact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_ulist_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_ulist_element.c#L99) · [html_ulist_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_ulist_element.h#L20)


<a id="method-capi_99a536cc6e6a2cc9"></a>
## `dom_html_u_list_element_set_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@dom_html_u_list_element` | — |
| `type` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_html_u_list_element_set_type ( dom_html_u_list_element * ele , dom_string * type )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_html_u_list_element_set_type`](../document.lm2#L34343):**

```lm2
document\dom\libdom\dom_html_u_list_element_set_type(input_ele input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [html_ulist_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_ulist_element.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3c8fe2ca89d9eb33"></a>
## `dom_hubbub_fragment_parser_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `params` | `@dom_hubbub_parser_params` | parameter создания binding |
| `document` | `@dom_document` | pointer на место получения документа. |
| `parser` | `@@dom_hubbub_parser` | pointer на местоположение для получения instance. |
| `fragment` | `@@dom_document_fragment` | — |

**Тип результата LMX:** `dom_hubbub_error`.

```c
dom_hubbub_error dom_hubbub_fragment_parser_create ( dom_hubbub_parser_params * params , dom_document * document , dom_hubbub_parser * * parser , dom_document_fragment * * fragment )
```

Создайте instance parser Hubbub для фрагмента документа.

Создайте instance parser Hubbub

**Результат:** error code

**Форма вызова [`dom_hubbub_fragment_parser_create`](../document.lm2#L34430):**

```lm2
document\dom\libdom\dom_hubbub_fragment_parser_create(input_params input_document input_parser input_fragment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [parser.c:868](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L868) · [parser.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L73) · [parser.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L74)


<a id="method-capi_ab9d6a0f807683ea"></a>
## `dom_hubbub_parser_completed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@dom_hubbub_parser` | object parser |

**Тип результата LMX:** `dom_hubbub_error`.

```c
dom_hubbub_error dom_hubbub_parser_completed ( dom_hubbub_parser * parser )
```

Сообщите parser, что поток данных пуст.

Уведомить parser о завершении синтаксического анализа

**Результат:** DOM_HUBBUB_OK в случае успеха, DOM_HUBBUB_HUBBUB_ERR | <hubbub_error> on сбой базового parser DOMHUBBUB_UNKNOWN | <lwc_error>        on сбой libwapcaplet

**Форма вызова [`dom_hubbub_parser_completed`](../document.lm2#L36654):**

```lm2
document\dom\libdom\dom_hubbub_parser_completed(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [parser.c:1031](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L1031) · [parser.h:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L90) · [parser.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L91)


<a id="method-capi_22dd82d4acca2ccb"></a>
## `dom_hubbub_parser_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `params` | `@dom_hubbub_parser_params` | parameter создания binding |
| `parser` | `@@dom_hubbub_parser` | pointer на местоположение для получения instance. |
| `document` | `@@dom_document` | pointer на место получения документа. |

**Тип результата LMX:** `dom_hubbub_error`.

```c
dom_hubbub_error dom_hubbub_parser_create ( dom_hubbub_parser_params * params , dom_hubbub_parser * * parser , dom_document * * document )
```

Создайте instance parser Hubbub

**Результат:** error code

**Форма вызова [`dom_hubbub_parser_create`](../document.lm2#L34446):**

```lm2
document\dom\libdom\dom_hubbub_parser_create(input_params input_parser input_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [parser.c:741](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L741) · [parser.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L68) · [parser.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L69)


<a id="method-capi_0df3eae5fc69d9d3"></a>
## `dom_hubbub_parser_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@dom_hubbub_parser` | object parser Hubbub |

```c
void dom_hubbub_parser_destroy ( dom_hubbub_parser * parser )
```

Уничтожить instance parser Hubbub

**Нативный результат:** `void`.

**Форма вызова [`dom_hubbub_parser_destroy`](../document.lm2#L36663):**

```lm2
document\dom\libdom\dom_hubbub_parser_destroy(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [parser.c:992](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L992) · [parser.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L79) · [parser.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L80)


<a id="method-capi_bf9fbe7b242b8392"></a>
## `dom_hubbub_parser_get_encoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@dom_hubbub_parser` | object parser |
| `source` | `@dom_hubbub_encoding_source` | encoding_source |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * dom_hubbub_parser_get_encoding ( dom_hubbub_parser * parser , dom_hubbub_encoding_source * source )
```

Получить кодировку документа

Получить кодировку

**Результат:** имя кодировки

**Форма вызова [`dom_hubbub_parser_get_encoding`](../document.lm2#L34460):**

```lm2
document\dom\libdom\dom_hubbub_parser_get_encoding(input_parser input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [parser.c:1055](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L1055) · [parser.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L93) · [parser.h:94](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L94)


<a id="method-capi_c371a6fadd00e001"></a>
## `dom_hubbub_parser_insert_chunk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@dom_hubbub_parser` | — |
| `data` | `const_uint8_t_ptr` | — |
| `length` | `size_t` | — |

**Тип результата LMX:** `dom_hubbub_error`.

```c
dom_hubbub_error dom_hubbub_parser_insert_chunk ( dom_hubbub_parser * parser , const uint8_t * data , size_t length )
```

вставить данные в stream анализа, но не анализировать его

**Нативный результат:** `dom_hubbub_error`.

**Форма вызова [`dom_hubbub_parser_insert_chunk`](../document.lm2#L34398):**

```lm2
document\dom\libdom\dom_hubbub_parser_insert_chunk(input_parser input_data input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [parser.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L86) · [parser.h:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L87)


<a id="method-capi_b50c667beada9fea"></a>
## `dom_hubbub_parser_parse_chunk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@dom_hubbub_parser` | object parser |
| `data` | `const_uint8_t_ptr` | Данные для анализа |
| `len` | `size_t` | Длина данных, подлежащих анализу |

**Тип результата LMX:** `dom_hubbub_error`.

```c
dom_hubbub_error dom_hubbub_parser_parse_chunk ( dom_hubbub_parser * parser , const uint8_t * data , size_t len )
```

Разобрать фрагмент данных

Анализ данных с помощью parser Hubbub

**Результат:** DOM_HUBBUB_OK при успехе, DOM_HUBBUB_HUBBUB_ERR | <hubbub_error>  при сбое

**Форма вызова [`dom_hubbub_parser_parse_chunk`](../document.lm2#L34384):**

```lm2
document\dom\libdom\dom_hubbub_parser_parse_chunk(input_parser input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [parser.c:1010](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L1010) · [parser.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L82) · [parser.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L83)


<a id="method-capi_20f78fe091e31cbc"></a>
## `dom_hubbub_parser_pause`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@dom_hubbub_parser` | object parser |
| `pause` | `native_bool` | Состояние паузы, которое необходимо установить. |

**Тип результата LMX:** `dom_hubbub_error`.

```c
dom_hubbub_error dom_hubbub_parser_pause ( dom_hubbub_parser * parser , bool pause )
```

Установите состояние паузы анализа.

**Результат:** DOM_HUBBUB_OK при успехе, DOM_HUBBUB_HUBBUB_ERR | <hubbub_error>  при сбое

**Форма вызова [`dom_hubbub_parser_pause`](../document.lm2#L34412):**

```lm2
document\dom\libdom\dom_hubbub_parser_pause(input_parser input_pause)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [parser.h:97](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L97) · [parser.h:105](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L105)


<a id="method-capi_f40c68b8b1831ab1"></a>
## `dom_implementation_create_document`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `impl_type` | `uint32_t` | type object документа, который необходимо создать |
| `namespace` | `const_char_ptr` | namespace URI элемента документа. |
| `qname` | `const_char_ptr` | Полное имя элемента документа |
| `doctype` | `@struct_dom_document_type` | type документа, который нужно создать |
| `daf` | `dom_events_default_action_fetcher` | — |
| `daf_ctx` | `@` | — |
| `doc` | `@@struct_dom_document` | pointer на местоположение для получения результата |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_implementation_create_document ( uint32_t impl_type , const char * namespace , const char * qname , struct dom_document_type * doctype , dom_events_default_action_fetcher daf , void * daf_ctx , struct dom_document * * doc )
```

Создать узел документа

**Результат:** DOM_NO_ERR в случае успеха, DOM_INVALID_CHARACTER_ERR, если ::qname недействителен, DOM_NAMESPACE_ERR, если ::qname имеет неправильный формат, или если ::qname имеет префикс и ::namespace — NULL, или если ::qname — NULL и ::namespace — не NULL, или если ::qname имеет префикс "xml" и ::namespace не "http://www.w3.org/XML/1998/namespace", или если ::impl не поддерживает функцию "XML" и ::namespace не NULL,
DOM_WRONG_DOCUMENT_ERR    if ::doctype уже используется в документе или если он не был создан ::impl, DOM_NOT_SUPPORTED_ERR, если ::impl не поддерживает эту функцию "XML" и язык, представленный через Document, не поддерживают namespace XML.

На документ будет сделана ссылка, поэтому клиенту не нужно делать это явно. Клиент должен отменить ссылку на документ после завершения работы с ним.

**Форма вызова [`dom_implementation_create_document`](../document.lm2#L36380):**

```lm2
document\dom\libdom\dom_implementation_create_document(input_impl_type input_namespace input_qname input_doctype input_daf input_daf_ctx input_doc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [implementation.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/implementation.c#L123) · [implementation.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/implementation.h#L41)


<a id="method-capi_4488c29556c01d7a"></a>
## `dom_implementation_create_document_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `qname` | `const_char_ptr` | Полное имя type документа |
| `public_id` | `const_char_ptr` | Открытый идентификатор внешнего подмножества |
| `system_id` | `const_char_ptr` | Идентификатор системы внешнего подмножества |
| `doctype` | `@@struct_dom_document_type` | pointer на местоположение для получения результата |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_implementation_create_document_type ( const char * qname , const char * public_id , const char * system_id , struct dom_document_type * * doctype )
```

Создайте узел type документа

**Результат:** DOM_NO_ERR в случае успеха, DOM_INVALID_CHARACTER_ERR, если ::qname недействителен, DOM_NAMESPACE_ERR, если ::qname имеет неправильный формат, DOM_NOT_SUPPORTED_ERR, если ::impl не поддерживает функцию "XML", а язык, предоставляемый через Document, не поддерживает namespace XML.

Будет ссылка на тип документа, поэтому клиенту не нужно делать это явно. Клиент должен отменить ссылку на тип документа после завершения работы с ним.

**Форма вызова [`dom_implementation_create_document_type`](../document.lm2#L27382):**

```lm2
document\dom\libdom\dom_implementation_create_document_type(input_qname input_public_id input_system_id input_doctype)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [implementation.c:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/implementation.c#L41) · [implementation.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/implementation.h#L36)


<a id="method-capi_a9a5c73b94d1466f"></a>
## `dom_implementation_get_feature`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `feature` | `const_char_ptr` | Запрошенная функция |
| `version` | `const_char_ptr` | Номер версии функции |
| `object` | `@@` | pointer местоположения для получения object |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_implementation_get_feature ( const char * feature , const char * version , void * * object )
```

Получить специализированный object, реализующий указанную функцию и версию.

**Результат:** DOM_NO_ERR.

Любая memory, выделенная этим вызовом, должна быть выделена с использованием предоставленной function (де)распределения memory.

**Форма вызова [`dom_implementation_get_feature`](../document.lm2#L27435):**

```lm2
document\dom\libdom\dom_implementation_get_feature(input_feature input_version input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [implementation.c:274](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/implementation.c#L274) · [implementation.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/implementation.h#L49)


<a id="method-capi_57c64d260f55ed06"></a>
## `dom_implementation_has_feature`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `feature` | `const_char_ptr` | Функция для проверки |
| `version` | `const_char_ptr` | Номер версии функции, которую необходимо проверить. |
| `result` | `@native_bool` | pointer на местоположение для получения результата |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_implementation_has_feature ( const char * feature , const char * version , bool * result )
```

Проверьте, реализует ли реализация DOM определенную функцию и версию.

**Результат:** DOM_NO_ERR.

**Форма вызова [`dom_implementation_has_feature`](../document.lm2#L27418):**

```lm2
document\dom\libdom\dom_implementation_has_feature(input_feature input_version input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [implementation.c:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/implementation.c#L21) · [implementation.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/implementation.h#L32)


<a id="method-capi_a47c62e8957481e9"></a>
## `dom_namednodemap_get_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `map` | `@struct_dom_namednodemap` | — |
| `length` | `@dom_ulong` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_namednodemap_get_length ( struct dom_namednodemap * map , dom_ulong * length )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_namednodemap_get_length`](../document.lm2#L35785):**

```lm2
document\dom\libdom\dom_namednodemap_get_length(input_map input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [namednodemap.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/namednodemap.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_67b8bb3e99d85297"></a>
## `dom_namednodemap_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `map` | `@struct_dom_namednodemap` | — |

```c
void dom_namednodemap_ref ( struct dom_namednodemap * map )
```

**Нативный результат:** `void`.

**Форма вызова [`dom_namednodemap_ref`](../document.lm2#L36799):**

```lm2
document\dom\libdom\dom_namednodemap_ref(input_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [namednodemap.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/namednodemap.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f7ff4f9866357609"></a>
## `dom_namednodemap_unref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `map` | `@struct_dom_namednodemap` | — |

```c
void dom_namednodemap_unref ( struct dom_namednodemap * map )
```

**Нативный результат:** `void`.

**Форма вызова [`dom_namednodemap_unref`](../document.lm2#L36804):**

```lm2
document\dom\libdom\dom_namednodemap_unref(input_map)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [namednodemap.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/namednodemap.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e1105d10562346f1"></a>
## `dom_namespace_finalise`

### Аргументы

Без аргументов.

**Тип результата LMX:** `dom_exception`.

```c
extern dom_exception dom_namespace_finalise ( void )
```

Дополнительная function очистки namespace, вызываемая клиентом

Завершение компонента namespace

**Результат:** DOM_NO_ERR об успехе.

**Форма вызова [`dom_namespace_finalise`](../document.lm2#L36391):**

```lm2
document\dom\libdom\dom_namespace_finalise()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [namespace.c:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/utils/namespace.c#L80) · [dom.h:121](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/dom.h#L121) · [dom.h:122](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/dom.h#L122)


<a id="method-capi_571e8ede95aa0197"></a>
## `dom_node_append_child`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `new_child` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_append_child ( struct dom_node * node , struct dom_node * new_child , struct dom_node * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_append_child`](../document.lm2#L36152):**

```lm2
document\dom\libdom\dom_node_append_child(input_node input_new_child input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:368](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L368) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_b36efe0bf5e2dcb2"></a>
## `dom_node_clone_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `deep` | `native_bool` | — |
| `result` | `@@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_clone_node ( struct dom_node * node , bool deep , struct dom_node * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_clone_node`](../document.lm2#L35801):**

```lm2
document\dom\libdom\dom_node_clone_node(input_node input_deep input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:389](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L389) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_56d8e780256e6cb9"></a>
## `dom_node_compare_document_position`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `other` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@uint16_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_compare_document_position ( struct dom_node * node , struct dom_node * other , uint16_t * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_compare_document_position`](../document.lm2#L36223):**

```lm2
document\dom\libdom\dom_node_compare_document_position(input_node input_other input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:466](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L466) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_1d040cdf9138fd55"></a>
## `dom_node_get_attributes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@struct_dom_namednodemap` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_attributes ( struct dom_node * node , struct dom_namednodemap * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_attributes`](../document.lm2#L36097):**

```lm2
document\dom\libdom\dom_node_get_attributes(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:310](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L310) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_57e039b328d099c5"></a>
## `dom_node_get_base`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_base ( struct dom_node * node , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_base`](../document.lm2#L36027):**

```lm2
document\dom\libdom\dom_node_get_base(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:458](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L458) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_080387c3722b13e5"></a>
## `dom_node_get_child_nodes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@struct_dom_nodelist` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_child_nodes ( struct dom_node * node , struct dom_nodelist * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_child_nodes`](../document.lm2#L36110):**

```lm2
document\dom\libdom\dom_node_get_child_nodes(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:260](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L260) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_fa8f78be67036c4d"></a>
## `dom_node_get_feature`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `feature` | `@dom_string` | — |
| `version` | `@dom_string` | — |
| `result` | `@@` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_feature ( struct dom_node * node , dom_string * feature , dom_string * version , void * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_feature`](../document.lm2#L35904):**

```lm2
document\dom\libdom\dom_node_get_feature(input_node input_feature input_version input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:548](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L548) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_0cb5052cd6af8d82"></a>
## `dom_node_get_first_child`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_first_child ( struct dom_node * node , dom_node * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_first_child`](../document.lm2#L35982):**

```lm2
document\dom\libdom\dom_node_get_first_child(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:269](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L269) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_ab493a2295c1daad"></a>
## `dom_node_get_last_child`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_last_child ( struct dom_node * node , dom_node * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_last_child`](../document.lm2#L35990):**

```lm2
document\dom\libdom\dom_node_get_last_child(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:279](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L279) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_1b6d881c26fa5589"></a>
## `dom_node_get_local_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_local_name ( struct dom_node * node , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_local_name`](../document.lm2#L36034):**

```lm2
document\dom\libdom\dom_node_get_local_name(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:441](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L441) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_e71047728b35284c"></a>
## `dom_node_get_namespace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_namespace ( struct dom_node * node , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_namespace`](../document.lm2#L36041):**

```lm2
document\dom\libdom\dom_node_get_namespace(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:417](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L417) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_093a9868c9a72bb2"></a>
## `dom_node_get_next_sibling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_next_sibling ( struct dom_node * node , dom_node * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_next_sibling`](../document.lm2#L35998):**

```lm2
document\dom\libdom\dom_node_get_next_sibling(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L300) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_210eafb45f91a1c5"></a>
## `dom_node_get_node_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_node_name ( struct dom_node * node , dom_string * * result )
```

Все остальное виртуально.

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_node_name`](../document.lm2#L36049):**

```lm2
document\dom\libdom\dom_node_get_node_name(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:213](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L213) · [node.h:215](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L215) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_73715297532b9ccf"></a>
## `dom_node_get_node_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@dom_node_type` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_node_type ( struct dom_node * node , dom_node_type * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_node_type`](../document.lm2#L35814):**

```lm2
document\dom\libdom\dom_node_get_node_type(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:241](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L241) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_fa3cabe12f7f5788"></a>
## `dom_node_get_node_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_node_value ( struct dom_node * node , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_node_value`](../document.lm2#L36056):**

```lm2
document\dom\libdom\dom_node_get_node_value(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:223](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L223) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_b110d6b32efc671e"></a>
## `dom_node_get_owner_document`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@struct_dom_document` | Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_owner_document ( struct dom_node * node , struct dom_document * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_owner_document`](../document.lm2#L36084):**

```lm2
document\dom\libdom\dom_node_get_owner_document(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:319](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L319) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)


<a id="method-capi_5a25f8615153a5fe"></a>
## `dom_node_get_parent_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_parent_node ( struct dom_node * node , dom_node * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_parent_node`](../document.lm2#L36006):**

```lm2
document\dom\libdom\dom_node_get_parent_node(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:250](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L250) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_1ee5cc551640cbcc"></a>
## `dom_node_get_prefix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_prefix ( struct dom_node * node , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_prefix`](../document.lm2#L36063):**

```lm2
document\dom\libdom\dom_node_get_prefix(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:425](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L425) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_f8d9980dde4276ee"></a>
## `dom_node_get_previous_sibling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_previous_sibling ( struct dom_node * node , dom_node * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_previous_sibling`](../document.lm2#L36014):**

```lm2
document\dom\libdom\dom_node_get_previous_sibling(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:289](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L289) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_b8c3e80beea1d95b"></a>
## `dom_node_get_text_content`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_text_content ( struct dom_node * node , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_text_content`](../document.lm2#L36070):**

```lm2
document\dom\libdom\dom_node_get_text_content(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:479](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L479) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_0693377e376b43fe"></a>
## `dom_node_get_user_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@const_struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `key` | `@const_dom_string` | — |
| `result` | `@@` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_get_user_data ( const struct dom_node * node , const dom_string * key , void * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_get_user_data`](../document.lm2#L27547):**

```lm2
document\dom\libdom\dom_node_get_user_data(input_node input_key input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:570](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L570) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_c606949e6cd29336"></a>
## `dom_node_has_attributes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_has_attributes ( struct dom_node * node , bool * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_has_attributes`](../document.lm2#L35961):**

```lm2
document\dom\libdom\dom_node_has_attributes(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:449](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L449) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_08e217eec0ca2921"></a>
## `dom_node_has_child_nodes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_has_child_nodes ( struct dom_node * node , bool * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_has_child_nodes`](../document.lm2#L35968):**

```lm2
document\dom\libdom\dom_node_has_child_nodes(input_node input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:380](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L380) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_38b714e2c2f613c0"></a>
## `dom_node_insert_before`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `new_child` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `ref_child` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_insert_before ( struct dom_node * node , struct dom_node * new_child , struct dom_node * ref_child , struct dom_node * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_insert_before`](../document.lm2#L36207):**

```lm2
document\dom\libdom\dom_node_insert_before(input_node input_new_child input_ref_child input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:328](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L328) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_6256046e78004e45"></a>
## `dom_node_is_default_namespace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `namespace` | `@dom_string` | — |
| `result` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_is_default_namespace ( struct dom_node * node , dom_string * namespace , bool * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_is_default_namespace`](../document.lm2#L35919):**

```lm2
document\dom\libdom\dom_node_is_default_namespace(input_node input_namespace input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:517](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L517) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_9d2b6275dd0e2497"></a>
## `dom_node_is_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `other` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_is_equal ( struct dom_node * node , struct dom_node * other , bool * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_is_equal`](../document.lm2#L36126):**

```lm2
document\dom\libdom\dom_node_is_equal(input_node input_other input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:537](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L537) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_b39dfce6d99f001d"></a>
## `dom_node_is_same`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `other` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_is_same ( struct dom_node * node , struct dom_node * other , bool * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_is_same`](../document.lm2#L36135):**

```lm2
document\dom\libdom\dom_node_is_same(input_node input_other input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:497](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L497) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_2c168c97ae03f719"></a>
## `dom_node_is_supported`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `feature` | `@dom_string` | — |
| `version` | `@dom_string` | — |
| `result` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_is_supported ( struct dom_node * node , dom_string * feature , dom_string * version , bool * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_is_supported`](../document.lm2#L35887):**

```lm2
document\dom\libdom\dom_node_is_supported(input_node input_feature input_version input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:406](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L406) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_a94184cedc083eb4"></a>
## `dom_node_lookup_namespace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `prefix` | `@dom_string` | — |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_lookup_namespace ( struct dom_node * node , dom_string * prefix , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_lookup_namespace`](../document.lm2#L35948):**

```lm2
document\dom\libdom\dom_node_lookup_namespace(input_node input_prefix input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:528](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L528) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_1b974f96c24c5b2f"></a>
## `dom_node_lookup_prefix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `namespace` | `@dom_string` | — |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_lookup_prefix ( struct dom_node * node , dom_string * namespace , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_lookup_prefix`](../document.lm2#L35934):**

```lm2
document\dom\libdom\dom_node_lookup_prefix(input_node input_namespace input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:508](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L508) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_2fbd6617412bfa2e"></a>
## `dom_node_normalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_normalize ( struct dom_node * node )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_normalize`](../document.lm2#L36815):**

```lm2
document\dom\libdom\dom_node_normalize(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:399](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L399) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_823b3836420dc3d7"></a>
## `dom_node_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

**Тип результата LMX:** `@dom_node`.

```c
static inline dom_node * dom_node_ref ( dom_node * node )
```

method ref/unref определяют

**Нативный результат:** `dom_node *`.

**Форма вызова [`dom_node_ref`](../document.lm2#L36675):**

```lm2
document\dom\libdom\dom_node_ref(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:176](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L176) · [node.h:178](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L178) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_19e327571e16c6d6"></a>
## `dom_node_remove_child`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `old_child` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_remove_child ( struct dom_node * node , struct dom_node * old_child , struct dom_node * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_remove_child`](../document.lm2#L36168):**

```lm2
document\dom\libdom\dom_node_remove_child(input_node input_old_child input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:356](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L356) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_e02c5e957c94f6c1"></a>
## `dom_node_replace_child`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `new_child` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `old_child` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `result` | `@@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_replace_child ( struct dom_node * node , struct dom_node * new_child , struct dom_node * old_child , struct dom_node * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_replace_child`](../document.lm2#L36188):**

```lm2
document\dom\libdom\dom_node_replace_child(input_node input_new_child input_old_child input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:342](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L342) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_88cb3652d4196b50"></a>
## `dom_node_set_node_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `value` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_set_node_value ( struct dom_node * node , dom_string * value )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_set_node_value`](../document.lm2#L35851):**

```lm2
document\dom\libdom\dom_node_set_node_value(input_node input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:232](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L232) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_fdd8d890e9ca551b"></a>
## `dom_node_set_prefix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `prefix` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_set_prefix ( struct dom_node * node , dom_string * prefix )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_set_prefix`](../document.lm2#L35839):**

```lm2
document\dom\libdom\dom_node_set_prefix(input_node input_prefix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:433](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L433) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_55e6c234f11bfffb"></a>
## `dom_node_set_text_content`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `content` | `@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_set_text_content ( struct dom_node * node , dom_string * content )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_set_text_content`](../document.lm2#L35827):**

```lm2
document\dom\libdom\dom_node_set_text_content(input_node input_content)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:488](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L488) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_97fea49bd15a7131"></a>
## `dom_node_set_user_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@struct_dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |
| `key` | `@dom_string` | — |
| `data` | `@` | — |
| `handler` | `dom_user_data_handler` | — |
| `result` | `@@` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_set_user_data ( struct dom_node * node , dom_string * key , void * data , dom_user_data_handler handler , void * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_set_user_data`](../document.lm2#L35870):**

```lm2
document\dom\libdom\dom_node_set_user_data(input_node input_key input_data input_handler input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:558](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L558) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_ade14346b2c68f1a"></a>
## `dom_node_try_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_node_try_destroy ( dom_node * node )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_node_try_destroy`](../document.lm2#L36685):**

```lm2
document\dom\libdom\dom_node_try_destroy(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:188](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L188) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_38cef618b3afd847"></a>
## `dom_node_unref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@dom_node` | Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами. |

```c
static inline void dom_node_unref ( dom_node * node )
```

**Нативный результат:** `void`.

**Форма вызова [`dom_node_unref`](../document.lm2#L36694):**

```lm2
document\dom\libdom\dom_node_unref(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [node.h:195](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L195) · [node.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/node.h#L50)


<a id="method-capi_b5511ea8dacd187f"></a>
## `dom_nodelist_get_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@struct_dom_nodelist` | — |
| `length` | `@uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_nodelist_get_length ( struct dom_nodelist * list , uint32_t * length )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_nodelist_get_length`](../document.lm2#L36235):**

```lm2
document\dom\libdom\dom_nodelist_get_length(input_list input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nodelist.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/nodelist.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4acd69265d3223a8"></a>
## `dom_nodelist_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@struct_dom_nodelist` | — |

```c
void dom_nodelist_ref ( struct dom_nodelist * list )
```

**Нативный результат:** `void`.

**Форма вызова [`dom_nodelist_ref`](../document.lm2#L36824):**

```lm2
document\dom\libdom\dom_nodelist_ref(input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nodelist.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/nodelist.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aa536c721f5306ff"></a>
## `dom_nodelist_unref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@struct_dom_nodelist` | — |

```c
void dom_nodelist_unref ( struct dom_nodelist * list )
```

**Нативный результат:** `void`.

**Форма вызова [`dom_nodelist_unref`](../document.lm2#L36829):**

```lm2
document\dom\libdom\dom_nodelist_unref(input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nodelist.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/nodelist.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d1441c5225c1e03f"></a>
## `dom_string_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@dom_string` | — |
| `index` | `uint32_t` | Позиция персонажа |
| `ch` | `@uint32_t` | Символ UCS4 |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_string_at ( dom_string * str , uint32_t index , uint32_t * ch )
```

Получите символ UCS-4  по index позиции, index должен быть в [0, длина), а длину можно получить, вызвав dom_string_length.

Получите символ UCS4 по index позиции.

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_string_at`](../document.lm2#L34602):**

```lm2
document\dom\libdom\dom_string_at(input_str input_index input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:486](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L486) · [string.h:81](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L81) · [string.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L84)


<a id="method-capi_faf6f2a2f9a6c60e"></a>
## `dom_string_byte_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@const_dom_string` | object dom_string |

**Тип результата LMX:** `size_t`.

```c
size_t dom_string_byte_length ( const dom_string * str )
```

Получите длину этого dom_string в byte.

**Нативный результат:** `size_t`.

**Форма вызова [`dom_string_byte_length`](../document.lm2#L36434):**

```lm2
document\dom\libdom\dom_string_byte_length(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:906](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L906) · [string.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L78) · [string.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L79)


<a id="method-capi_f84968ec22e590a1"></a>
## `dom_string_caseless_isequal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `@const_dom_string` | Первая string для сравнения |
| `s2` | `@const_dom_string` | Вторая string для сравнения |

**Тип результата LMX:** `native_bool`.

```c
bool dom_string_caseless_isequal ( const dom_string * s1 , const dom_string * s2 )
```

Без учета регистра сравнить две string DOM

**Результат:** true, если string совпадают, в противном случае — false

**Форма вызова [`dom_string_caseless_isequal`](../document.lm2#L36405):**

```lm2
document\dom\libdom\dom_string_caseless_isequal(input_s1 input_s2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L247) · [string.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L55) · [string.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L56)


<a id="method-capi_d6c081f872517652"></a>
## `dom_string_caseless_lwc_isequal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `@const_dom_string` | Первая string для сравнения |
| `s2` | `@lwc_string` | Вторая string для сравнения |

**Тип результата LMX:** `native_bool`.

```c
bool dom_string_caseless_lwc_isequal ( const dom_string * s1 , lwc_string * s2 )
```

Сравнение string DOM и lwc_string без учета регистра

Без учета регистра сравнить string DOM с lwc_string

**Результат:** true, если string совпадают, в противном случае — false

Возвращает false, если любой из них равен NULL.

**Форма вызова [`dom_string_caseless_lwc_isequal`](../document.lm2#L27512):**

```lm2
document\dom\libdom\dom_string_caseless_lwc_isequal(input_s1 input_s2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:335](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L335) · [string.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L60) · [string.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L61)


<a id="method-capi_af30744b5e0f119f"></a>
## `dom_string_concat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `@dom_string` | Первая string |
| `s2` | `@dom_string` | Вторая string |
| `result` | `@@dom_string` | pointer на местоположение для получения результата |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_string_concat ( dom_string * s1 , dom_string * s2 , dom_string * * result )
```

Объединить две string dom

**Результат:** DOM_NO_ERR при успехе, DOM_NO_MEM_ERR при нехватке memory.

На возвращенную string будет сделана ссылка. Клиент должен разыменовать его, как только закончит с ним.

**Форма вызова [`dom_string_concat`](../document.lm2#L34508):**

```lm2
document\dom\libdom\dom_string_concat(input_s1 input_s2 input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:533](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L533) · [string.h:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L87) · [string.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L88)


<a id="method-capi_cc2e0c17fd035f7c"></a>
## `dom_string_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `const_uint8_t_ptr` | pointer на string символов |
| `len` | `size_t` | Длина string символов в byte |
| `str` | `@@dom_string` | pointer на местоположение для получения результата |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_string_create ( const uint8_t * ptr , size_t len , dom_string * * str )
```

Создайте string DOM из string символов.

**Результат:** DOM_NO_ERR при успехе, DOM_NO_MEM_ERR при нехватке memory.

На возвращаемую string уже будет ссылка, поэтому нет необходимости явно ссылаться на нее.

Переданная string символов будет скопирована для использования возвращенной string DOM.

**Форма вызова [`dom_string_create`](../document.lm2#L27453):**

```lm2
document\dom\libdom\dom_string_create(input_ptr input_len input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L75) · [string.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L43) · [string.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L44)


<a id="method-capi_cdab38d0e4071443"></a>
## `dom_string_create_interned`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `const_uint8_t_ptr` | pointer на string символов |
| `len` | `size_t` | Длина string символов в byte |
| `str` | `@@dom_string` | pointer на местоположение для получения результата |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_string_create_interned ( const uint8_t * ptr , size_t len , dom_string * * str )
```

Создайте внутреннюю string DOM из string символов.

**Результат:** DOM_NO_ERR при успехе, DOM_NO_MEM_ERR при нехватке memory.

На возвращаемую string уже будет ссылка, поэтому нет необходимости явно ссылаться на нее.

Переданная string символов будет скопирована для использования возвращенной string DOM.

**Форма вызова [`dom_string_create_interned`](../document.lm2#L27464):**

```lm2
document\dom\libdom\dom_string_create_interned(input_ptr input_len input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L123) · [string.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L46)


<a id="method-capi_e3d8eec69efbb889"></a>
## `dom_string_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@const_dom_string` | object dom_string |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * dom_string_data ( const dom_string * str )
```

Получите необработанные данные символов dom_string.

**Результат:** pointer string C

**Форма вызова [`dom_string_data`](../document.lm2#L36424):**

```lm2
document\dom\libdom\dom_string_data(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:887](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L887) · [string.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L71) · [string.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L76)


<a id="method-capi_bc4cc39fb54a9833"></a>
## `dom_string_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@dom_string` | — |

```c
void dom_string_destroy ( dom_string * str )
```

Уничтожить string DOM.

**Нативный результат:** `void`.

**Форма вызова [`dom_string_destroy`](../document.lm2#L36732):**

```lm2
document\dom\libdom\dom_string_destroy(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L32) · [string.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L33)


<a id="method-capi_d7c906152f506317"></a>
## `dom_string_hash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@dom_string` | string для вычисления хеша |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t dom_string_hash ( dom_string * str )
```

Вычислить хеш-значение из string dom

**Результат:** Хэш-значение, связанное со string

**Форма вызова [`dom_string_hash`](../document.lm2#L36716):**

```lm2
document\dom\libdom\dom_string_hash(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:844](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L844) · [string.h:113](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L113) · [string.h:114](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L114)


<a id="method-capi_07ca2307c14f2321"></a>
## `dom_string_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@dom_string` | string для поиска |
| `chr` | `uint32_t` | Значение UCS4, которое нужно искать |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t dom_string_index ( dom_string * str , uint32_t chr )
```

Получить index первого вхождения символа в string dom

**Результат:** index найденного символа или -1, если он не найден.

**Форма вызова [`dom_string_index`](../document.lm2#L34577):**

```lm2
document\dom\libdom\dom_string_index(input_str input_chr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:384](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L384) · [string.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L63) · [string.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L64)


<a id="method-capi_113604229fad01e0"></a>
## `dom_string_insert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `target` | `@dom_string` | pointer на string для вставки |
| `source` | `@dom_string` | pointer на string для вставки |
| `offset` | `uint32_t` | offset символов в месте вставки |
| `result` | `@@dom_string` | pointer на местоположение для получения результата |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_string_insert ( dom_string * target , dom_string * source , uint32_t offset , dom_string * * result )
```

Вставьте данные в string dom в заданном месте.

**Результат:** DOM_NO_ERR в случае успеха, DOM_NO_MEM_ERR в случае исчерпания memory, DOM_INDEX_SIZE_ERR, если ::offset > len(::target).

У возвращаемой string будет увеличено количество ссылок. Клиент должен разыменовать его, как только закончит с ним.

**Форма вызова [`dom_string_insert`](../document.lm2#L34528):**

```lm2
document\dom\libdom\dom_string_insert(input_target input_source input_offset input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:647](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L647) · [string.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L95) · [string.h:96](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L96)


<a id="method-capi_95246c1e7b569256"></a>
## `dom_string_intern`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@dom_string` | dom_string будет интернирован. |
| `lwcstr` | `@@struct_lwc_string_s` | Результат lwc_string |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_string_intern ( dom_string * str , struct lwc_string_s * * lwcstr )
```

Получить внутреннее представление string dom

Сделать dom_string интернированным

**Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

**Форма вызова [`dom_string_intern`](../document.lm2#L34563):**

```lm2
document\dom\libdom\dom_string_intern(input_str input_lwcstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:166](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L166) · [string.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L49) · [string.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L50)


<a id="method-capi_456e4765f59dd6fd"></a>
## `dom_string_isequal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `@const_dom_string` | Первая string для сравнения |
| `s2` | `@const_dom_string` | Вторая string для сравнения |

**Тип результата LMX:** `native_bool`.

```c
bool dom_string_isequal ( const dom_string * s1 , const dom_string * s2 )
```

Чувствительно к регистру сравнить две string DOM

**Результат:** true, если string совпадают, в противном случае — false

**Форма вызова [`dom_string_isequal`](../document.lm2#L36413):**

```lm2
document\dom\libdom\dom_string_isequal(input_s1 input_s2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L200) · [string.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L53) · [string.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L54)


<a id="method-capi_5d0f532024de640c"></a>
## `dom_string_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@dom_string` | string для измерения длины |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t dom_string_length ( dom_string * str )
```

Получить длину в символах string dom

**Результат:** Длина string, в символах

**Форма вызова [`dom_string_length`](../document.lm2#L36723):**

```lm2
document\dom\libdom\dom_string_length(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:463](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L463) · [string.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L68) · [string.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L69)


<a id="method-capi_f696c731d25c8f1e"></a>
## `dom_string_lwc_isequal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `@const_dom_string` | Первая string для сравнения |
| `s2` | `@lwc_string` | Вторая string для сравнения |

**Тип результата LMX:** `native_bool`.

```c
bool dom_string_lwc_isequal ( const dom_string * s1 , lwc_string * s2 )
```

Чувствительно к регистру сравнивайте string DOM и lwc_string.

Чувствительно к регистру сравнивайте string DOM со string lwc_string.

**Результат:** true, если string совпадают, в противном случае — false

Возвращает false, если любой из них равен NULL.

**Форма вызова [`dom_string_lwc_isequal`](../document.lm2#L27520):**

```lm2
document\dom\libdom\dom_string_lwc_isequal(input_s1 input_s2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L300) · [string.h:58](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L58) · [string.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L59)


<a id="method-capi_00e39f5757f8ffa0"></a>
## `dom_string_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@dom_string` | — |

**Тип результата LMX:** `@dom_string`.

```c
static inline dom_string * dom_string_ref ( dom_string * str )
```

Заявить ссылку на string DOM

**Нативный результат:** `dom_string *`.

**Форма вызова [`dom_string_ref`](../document.lm2#L36705):**

```lm2
document\dom\libdom\dom_string_ref(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L24) · [string.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L25)


<a id="method-capi_e879e4f0e423a822"></a>
## `dom_string_replace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `target` | `@dom_string` | pointer на string, в которой необходимо заменить раздел |
| `source` | `@dom_string` | pointer на string замены |
| `i1` | `uint32_t` | index символа начала заменяемого региона |
| `i2` | `uint32_t` | index символа конца региона для замены |
| `result` | `@@dom_string` | pointer на местоположение для получения результата |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_string_replace ( dom_string * target , dom_string * source , uint32_t i1 , uint32_t i2 , dom_string * * result )
```

Заменить часть string dom

**Результат:** DOM_NO_ERR в случае успеха, DOM_NO_MEM_ERR в случае исчерпания memory.

У возвращаемой string будет увеличено количество ссылок. Клиент должен разыменовать его, как только закончит с ним.

**Форма вызова [`dom_string_replace`](../document.lm2#L34549):**

```lm2
document\dom\libdom\dom_string_replace(input_target input_source input_i1 input_i2 input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:741](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L741) · [string.h:100](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L100) · [string.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L101)


<a id="method-capi_2777e29a91c328b2"></a>
## `dom_string_rindex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@dom_string` | string для поиска |
| `chr` | `uint32_t` | Значение UCS4, которое нужно искать |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t dom_string_rindex ( dom_string * str , uint32_t chr )
```

Получить index последнего вхождения символа в string dom

**Результат:** index найденного символа или -1, если он не найден.

**Форма вызова [`dom_string_rindex`](../document.lm2#L34585):**

```lm2
document\dom\libdom\dom_string_rindex(input_str input_chr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:421](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L421) · [string.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L65) · [string.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L66)


<a id="method-capi_02a86612b8add1fc"></a>
## `dom_string_substr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@dom_string` | string, из которой нужно извлечь |
| `i1` | `uint32_t` | index символа начала подстроки |
| `i2` | `uint32_t` | index символа конца подстроки |
| `result` | `@@dom_string` | pointer на местоположение для получения результата |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_string_substr ( dom_string * str , uint32_t i1 , uint32_t i2 , dom_string * * result )
```

Извлечь подстроку из string dom

**Результат:** DOM_NO_ERR при успехе, DOM_NO_MEM_ERR при нехватке memory.

У возвращаемой string будет увеличено количество ссылок. Клиент должен разыменовать его, как только закончит с ним.

**Форма вызова [`dom_string_substr`](../document.lm2#L34621):**

```lm2
document\dom\libdom\dom_string_substr(input_str input_i1 input_i2 input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:588](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L588) · [string.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L91) · [string.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L92)


<a id="method-capi_0f06760317d0337b"></a>
## `dom_string_tolower`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `source` | `@dom_string` | — |
| `ascii_only` | `native_bool` | Преобразовывать ли только [a-z] в [A-Z] |
| `lower` | `@@dom_string` | pointer результата для string в нижнем регистре.  Звонящий владеет реф. |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_string_tolower ( dom_string * source , bool ascii_only , dom_string * * lower )
```

Создать строчную версию данной string

Преобразовать данную string в нижний регистр

**Результат:** DOM_NO_ERR об успехе.

примечание: прямо сейчас вернет DOM_NOT_SUPPORTED_ERR, если ascii_only имеет значение false.

**Форма вызова [`dom_string_tolower`](../document.lm2#L34476):**

```lm2
document\dom\libdom\dom_string_tolower(input_source input_ascii_only input_lower)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:966](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L966) · [string.h:109](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L109) · [string.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L110)


<a id="method-capi_48bd23621b97dfda"></a>
## `dom_string_toupper`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `source` | `@dom_string` | — |
| `ascii_only` | `native_bool` | Преобразовывать ли только [a-z] в [A-Z] |
| `upper` | `@@dom_string` | pointer результата для string в верхнем регистре.  Звонящий владеет реф. |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_string_toupper ( dom_string * source , bool ascii_only , dom_string * * upper )
```

Создать версию заданной string в верхнем регистре

Преобразовать данную string в верхний регистр

**Результат:** DOM_NO_ERR об успехе.

примечание: прямо сейчас вернет DOM_NOT_SUPPORTED_ERR, если ascii_only имеет значение false.

**Форма вызова [`dom_string_toupper`](../document.lm2#L34491):**

```lm2
document\dom\libdom\dom_string_toupper(input_source input_ascii_only input_upper)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.c:920](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L920) · [string.h:105](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L105) · [string.h:106](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L106)


<a id="method-capi_fa4f38dd0dab1857"></a>
## `dom_string_unref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@dom_string` | — |

```c
static inline void dom_string_unref ( dom_string * str )
```

Освободите ссылку на string DOM.

**Нативный результат:** `void`.

**Форма вызова [`dom_string_unref`](../document.lm2#L36738):**

```lm2
document\dom\libdom\dom_string_unref(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [string.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L35) · [string.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L36)


<a id="method-capi_3f378121215aeb05"></a>
## `dom_text_get_is_element_content_whitespace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `@struct_dom_text` | — |
| `result` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_text_get_is_element_content_whitespace ( struct dom_text * text , bool * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_text_get_is_element_content_whitespace`](../document.lm2#L36261):**

```lm2
document\dom\libdom\dom_text_get_is_element_content_whitespace(input_text input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [text.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/text.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c86af1b45672283"></a>
## `dom_text_get_whole_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `@struct_dom_text` | — |
| `result` | `@@dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_text_get_whole_text ( struct dom_text * text , dom_string * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_text_get_whole_text`](../document.lm2#L36273):**

```lm2
document\dom\libdom\dom_text_get_whole_text(input_text input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [text.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/text.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8d42cd875f5abd9"></a>
## `dom_text_replace_whole_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `@struct_dom_text` | — |
| `content` | `@dom_string` | — |
| `result` | `@@struct_dom_text` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_text_replace_whole_text ( struct dom_text * text , dom_string * content , struct dom_text * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_text_replace_whole_text`](../document.lm2#L36249):**

```lm2
document\dom\libdom\dom_text_replace_whole_text(input_text input_content input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [text.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/text.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d04e245d860c7aed"></a>
## `dom_text_split_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `@struct_dom_text` | — |
| `offset` | `uint32_t` | — |
| `result` | `@@struct_dom_text` | — |

**Тип результата LMX:** `dom_exception`.

```c
static inline dom_exception dom_text_split_text ( struct dom_text * text , uint32_t offset , struct dom_text * * result )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_text_split_text`](../document.lm2#L36287):**

```lm2
document\dom\libdom\dom_text_split_text(input_text input_offset input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [text.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/text.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3345fb6d84dfe3b"></a>
## `dom_tokenlist_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@struct_dom_tokenlist` | — |
| `value` | `@struct_dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_tokenlist_add ( struct dom_tokenlist * list , struct dom_string * value )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_tokenlist_add`](../document.lm2#L36311):**

```lm2
document\dom\libdom\dom_tokenlist_add(input_list input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e428d7161f9f2d4"></a>
## `dom_tokenlist_contains`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@struct_dom_tokenlist` | — |
| `value` | `@struct_dom_string` | — |
| `contains` | `@native_bool` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_tokenlist_contains ( struct dom_tokenlist * list , struct dom_string * value , bool * contains )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_tokenlist_contains`](../document.lm2#L36337):**

```lm2
document\dom\libdom\dom_tokenlist_contains(input_list input_value input_contains)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9686a29f5088d874"></a>
## `dom_tokenlist_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ele` | `@struct_dom_element` | Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов. |
| `attr` | `@struct_dom_string` | — |
| `list` | `@@dom_tokenlist` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_tokenlist_create ( struct dom_element * ele , struct dom_string * attr , dom_tokenlist * * list )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_tokenlist_create`](../document.lm2#L35613):**

```lm2
document\dom\libdom\dom_tokenlist_create(input_ele input_attr input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L21) · [element.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/element.h#L27)


<a id="method-capi_83bfb8584b05765b"></a>
## `dom_tokenlist_get_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@struct_dom_tokenlist` | — |
| `length` | `@uint32_t` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_tokenlist_get_length ( struct dom_tokenlist * list , uint32_t * length )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_tokenlist_get_length`](../document.lm2#L36349):**

```lm2
document\dom\libdom\dom_tokenlist_get_length(input_list input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b730f70316d7ff2d"></a>
## `dom_tokenlist_get_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@struct_dom_tokenlist` | — |
| `value` | `@@struct_dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_tokenlist_get_value ( struct dom_tokenlist * list , struct dom_string * * value )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_tokenlist_get_value`](../document.lm2#L36299):**

```lm2
document\dom\libdom\dom_tokenlist_get_value(input_list input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_530eef5206da1e52"></a>
## `dom_tokenlist_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@struct_dom_tokenlist` | — |

```c
void dom_tokenlist_ref ( struct dom_tokenlist * list )
```

**Нативный результат:** `void`.

**Форма вызова [`dom_tokenlist_ref`](../document.lm2#L36838):**

```lm2
document\dom\libdom\dom_tokenlist_ref(input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ac9ab0a116bb9364"></a>
## `dom_tokenlist_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@struct_dom_tokenlist` | — |
| `value` | `@struct_dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_tokenlist_remove ( struct dom_tokenlist * list , struct dom_string * value )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_tokenlist_remove`](../document.lm2#L36317):**

```lm2
document\dom\libdom\dom_tokenlist_remove(input_list input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d5388a42dd20bc23"></a>
## `dom_tokenlist_set_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@struct_dom_tokenlist` | — |
| `value` | `@struct_dom_string` | — |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception dom_tokenlist_set_value ( struct dom_tokenlist * list , struct dom_string * value )
```

**Нативный результат:** `dom_exception`.

**Форма вызова [`dom_tokenlist_set_value`](../document.lm2#L36323):**

```lm2
document\dom\libdom\dom_tokenlist_set_value(input_list input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14d39661644dd59e"></a>
## `dom_tokenlist_unref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@struct_dom_tokenlist` | — |

```c
void dom_tokenlist_unref ( struct dom_tokenlist * list )
```

**Нативный результат:** `void`.

**Форма вызова [`dom_tokenlist_unref`](../document.lm2#L36843):**

```lm2
document\dom\libdom\dom_tokenlist_unref(input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tokenlist.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_76fc9df448c63c6b"></a>
## `dom_xml_parser_completed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@dom_xml_parser` | instance анализатора XML для уведомления |

**Тип результата LMX:** `dom_xml_error`.

```c
dom_xml_error dom_xml_parser_completed ( dom_xml_parser * parser )
```

Сообщите parser, что поток данных пуст.

**Результат:** DOM_XML_OK об успехе, DOM_XML_EXTERNAL_ERR | ошибка экспата при сбое

Это заставит все оставшиеся данные пройти через parser.

**Форма вызова [`dom_xml_parser_completed`](../document.lm2#L36751):**

```lm2
document\dom\libdom\dom_xml_parser_completed(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat_xmlparser.c:598](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L598) · [xmlparser.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L31) · [xmlparser.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L32)


<a id="method-capi_0540ac296697a9b0"></a>
## `dom_xml_parser_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `const_char_ptr` | Исходная кодировка или NULL |
| `int_enc` | `const_char_ptr` | Желаемая кодировка buffer документа (UTF-8  или UTF-16) |
| `msg` | `dom_msg` | function информационного сообщения |
| `mctx` | `@` | pointer на личные данные клиента |
| `document` | `@@dom_document` | Документ DOM |

**Тип результата LMX:** `@dom_xml_parser`.

```c
dom_xml_parser * dom_xml_parser_create ( const char * enc , const char * int_enc , dom_msg msg , void * mctx , dom_document * * document )
```

Создайте instance parser XML.

**Результат:** pointer на instance или NULL при исчерпании memory.

int_enc игнорируется, поскольку он сделан из пчел.

**Форма вызова [`dom_xml_parser_create`](../document.lm2#L27402):**

```lm2
document\dom\libdom\dom_xml_parser_create(input_enc input_int_enc input_msg input_mctx input_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat_xmlparser.c:466](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L466) · [xmlparser.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L20) · [xmlparser.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L21)


<a id="method-capi_0b769c88be061e49"></a>
## `dom_xml_parser_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@dom_xml_parser` | instance parser, который нужно уничтожить |

```c
void dom_xml_parser_destroy ( dom_xml_parser * parser )
```

Уничтожить instance parser XML.

**Нативный результат:** `void`.

**Форма вызова [`dom_xml_parser_destroy`](../document.lm2#L36760):**

```lm2
document\dom\libdom\dom_xml_parser_destroy(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat_xmlparser.c:560](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L560) · [xmlparser.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L24) · [xmlparser.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L25)


<a id="method-capi_44c49a2d77b62056"></a>
## `dom_xml_parser_parse_chunk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@dom_xml_parser` | instance анализатора XML, используемый для анализа. |
| `data` | `@uint8_t` | pointer на фрагмент данных |
| `len` | `size_t` | Длина фрагмента данных в byte |

**Тип результата LMX:** `dom_xml_error`.

```c
dom_xml_error dom_xml_parser_parse_chunk ( dom_xml_parser * parser , uint8_t * data , size_t len )
```

Разобрать фрагмент данных

**Результат:** DOM_XML_OK об успехе, DOM_XML_EXTERNAL_ERR | ошибка экспата при сбое

**Форма вызова [`dom_xml_parser_parse_chunk`](../document.lm2#L34637):**

```lm2
document\dom\libdom\dom_xml_parser_parse_chunk(input_parser input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat_xmlparser.c:575](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L575) · [xmlparser.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L27) · [xmlparser.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L28)


<a id="method-capi_8a40613bca4daeaf"></a>
## `libdom_treewalk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mask` | `enum_dom_walk_enable` | [in] mask стадий, для которых необходимо включить callback. |
| `cb` | `dom_walk_cb` | [in] callback клиента. |
| `root` | `@dom_node` | [in] Узел, с которого нужно начать прогулку. |
| `pw` | `@` | [in] Личные данные клиента. |

**Тип результата LMX:** `dom_exception`.

```c
dom_exception libdom_treewalk ( enum dom_walk_enable mask , dom_walk_cb cb , dom_node * root , void * pw )
```

Пройдите по поддереву DOM.

экспортированный интерфейс описан в include/dom/walk.h

**Результат:** false для досрочного прекращения ходьбы, в противном случае — true.

**Форма вызова [`libdom_treewalk`](../document.lm2#L27482):**

```lm2
document\dom\libdom\libdom_treewalk(input_mask input_cb input_root input_pw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [walk.c:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/utils/walk.c#L49) · [walk.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/walk.h#L50) · [walk.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/walk.h#L59)
