# graphics:gifdec — справка по методам

Закреплённая версия исходников: `1dcbae193635`. Лицензия: Заявление о передаче в общественное достояние в исходном README.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_4de055fe79192dc9"></a>
## `gd_close_gif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@gd_GIF` | — |

```c
void gd_close_gif ( gd_GIF * gif )
```

**Нативный результат:** `void`.

**Форма вызова [`gd_close_gif`](../image.lm2#L2687):**

```lm2
image\gifdec\gd_close_gif(input_gif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gifdec.h:50](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_close_gif](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L50)


<a id="method-capi_d4936fc32c91ea9e"></a>
## `gd_get_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@gd_GIF` | — |

**Тип результата LMX:** `int`.

```c
int gd_get_frame ( gd_GIF * gif )
```

Вернуть 1, если получен frame; 0, если есть прицеп GIF; -1 в случае ошибки.

**Нативный результат:** `int`.

**Форма вызова [`gd_get_frame`](../image.lm2#L2679):**

```lm2
image\gifdec\gd_get_frame(input_gif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gifdec.c:484](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.c#L484) · [gifdec.h:46](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L46)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_get_frame](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L46)


<a id="method-capi_f3edcc8f2606fd75"></a>
## `gd_is_bgcolor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@gd_GIF` | — |
| `color` | `uint8_t_array_3_parameter` | — |

**Тип результата LMX:** `int`.

```c
int gd_is_bgcolor ( gd_GIF * gif , uint8_t color [ 3 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`gd_is_bgcolor`](../image.lm2#L2668):**

```lm2
image\gifdec\gd_is_bgcolor(input_gif input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gifdec.h:48](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_is_bgcolor](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L48)


<a id="method-capi_3f53eb9c0fa1f275"></a>
## `gd_open_gif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fname` | `const_char_ptr` | — |

**Тип результата LMX:** `@gd_GIF`.

```c
gd_GIF * gd_open_gif ( const char * fname )
```

**Нативный результат:** `gd_GIF *`.

**Форма вызова [`gd_open_gif`](../image.lm2#L2635):**

```lm2
image\gifdec\gd_open_gif(input_fname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gifdec.h:45](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_open_gif](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L45)


<a id="method-capi_7201a249ce2ea2f3"></a>
## `gd_render_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@gd_GIF` | — |
| `buffer` | `@uint8_t` | — |

```c
void gd_render_frame ( gd_GIF * gif , uint8_t * buffer )
```

**Нативный результат:** `void`.

**Форма вызова [`gd_render_frame`](../image.lm2#L2656):**

```lm2
image\gifdec\gd_render_frame(input_gif input_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gifdec.h:47](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_render_frame](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L47)


<a id="method-capi_873df9178571cf2c"></a>
## `gd_rewind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@gd_GIF` | — |

```c
void gd_rewind ( gd_GIF * gif )
```

**Нативный результат:** `void`.

**Форма вызова [`gd_rewind`](../image.lm2#L2692):**

```lm2
image\gifdec\gd_rewind(input_gif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gifdec.h:49](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_rewind](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L49)
