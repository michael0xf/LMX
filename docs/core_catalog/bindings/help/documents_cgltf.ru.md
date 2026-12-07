# documents:cgltf — справка по методам

Закреплённая версия исходников: `v1.15`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_26bdbde06744c159"></a>
## `cgltf_accessor_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |
| `object` | `const cgltf_accessor *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_accessor_index ( const cgltf_data * data , const cgltf_accessor * object )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_accessor_index(data := input_data; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:891](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L891)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a7cf4ba615bf17a"></a>
## `cgltf_accessor_read_float`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `accessor` | `const cgltf_accessor *` | Параметр исходного C-объявления. |
| `index` | `cgltf_size` | Параметр исходного C-объявления. |
| `out` | `cgltf_float *` | Параметр исходного C-объявления. |
| `element_size` | `cgltf_size` | Параметр исходного C-объявления. |

```c
cgltf_bool cgltf_accessor_read_float ( const cgltf_accessor * accessor , cgltf_size index , cgltf_float * out , cgltf_size element_size )
```

**Native result:** `cgltf_bool`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_accessor_read_float(accessor := input_accessor; index := input_index; out := input_out; element_size := input_element_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:875](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L875)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bfbd00176ce64d81"></a>
## `cgltf_accessor_read_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `accessor` | `const cgltf_accessor *` | Параметр исходного C-объявления. |
| `index` | `cgltf_size` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_accessor_read_index ( const cgltf_accessor * accessor , cgltf_size index )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_accessor_read_index(accessor := input_accessor; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:877](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L877)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0d34facfba52ca6"></a>
## `cgltf_accessor_read_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `accessor` | `const cgltf_accessor *` | Параметр исходного C-объявления. |
| `index` | `cgltf_size` | Параметр исходного C-объявления. |
| `out` | `cgltf_uint *` | Параметр исходного C-объявления. |
| `element_size` | `cgltf_size` | Параметр исходного C-объявления. |

```c
cgltf_bool cgltf_accessor_read_uint ( const cgltf_accessor * accessor , cgltf_size index , cgltf_uint * out , cgltf_size element_size )
```

**Native result:** `cgltf_bool`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_accessor_read_uint(accessor := input_accessor; index := input_index; out := input_out; element_size := input_element_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:876](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L876)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d8b78ada0ce5b661"></a>
## `cgltf_accessor_unpack_floats`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `accessor` | `const cgltf_accessor *` | Параметр исходного C-объявления. |
| `out` | `cgltf_float *` | Параметр исходного C-объявления. |
| `float_count` | `cgltf_size` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_accessor_unpack_floats ( const cgltf_accessor * accessor , cgltf_float * out , cgltf_size float_count )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_accessor_unpack_floats(accessor := input_accessor; out := input_out; float_count := input_float_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:883](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L883)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b650f772050df3e"></a>
## `cgltf_accessor_unpack_indices`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `accessor` | `const cgltf_accessor *` | Параметр исходного C-объявления. |
| `out` | `void *` | Параметр исходного C-объявления. |
| `out_component_size` | `cgltf_size` | Параметр исходного C-объявления. |
| `index_count` | `cgltf_size` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_accessor_unpack_indices ( const cgltf_accessor * accessor , void * out , cgltf_size out_component_size , cgltf_size index_count )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_accessor_unpack_indices(accessor := input_accessor; out := input_out; out_component_size := input_out_component_size; index_count := input_index_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:884](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L884)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ca5b42c229447fc"></a>
## `cgltf_animation_channel_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `animation` | `const cgltf_animation *` | Параметр исходного C-объявления. |
| `object` | `const cgltf_animation_channel *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_animation_channel_index ( const cgltf_animation * animation , const cgltf_animation_channel * object )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_animation_channel_index(animation := input_animation; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:904](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L904)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6fdee61f769c570"></a>
## `cgltf_animation_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |
| `object` | `const cgltf_animation *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_animation_index ( const cgltf_data * data , const cgltf_animation * object )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_animation_index(data := input_data; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:902](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L902)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eb2e8ffe4929340e"></a>
## `cgltf_animation_sampler_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `animation` | `const cgltf_animation *` | Параметр исходного C-объявления. |
| `object` | `const cgltf_animation_sampler *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_animation_sampler_index ( const cgltf_animation * animation , const cgltf_animation_sampler * object )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_animation_sampler_index(animation := input_animation; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:903](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L903)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db2f8b5a4264cf92"></a>
## `cgltf_buffer_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |
| `object` | `const cgltf_buffer *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_buffer_index ( const cgltf_data * data , const cgltf_buffer * object )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_buffer_index(data := input_data; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:893](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L893)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7334e23afc76799c"></a>
## `cgltf_buffer_view_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `view` | `const cgltf_buffer_view *` | Параметр исходного C-объявления. |

```c
const uint8_t * cgltf_buffer_view_data ( const cgltf_buffer_view * view )
```

**Native result:** `const uint8_t *`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_buffer_view_data(view := input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:871](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L871)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe3ca672e21d7856"></a>
## `cgltf_buffer_view_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |
| `object` | `const cgltf_buffer_view *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_buffer_view_index ( const cgltf_data * data , const cgltf_buffer_view * object )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_buffer_view_index(data := input_data; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:892](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L892)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_528a5e1b0c4c5d28"></a>
## `cgltf_calc_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `cgltf_type` | Параметр исходного C-объявления. |
| `component_type` | `cgltf_component_type` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_calc_size ( cgltf_type type , cgltf_component_type component_type )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_calc_size(type := input_type; component_type := input_component_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:881](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L881)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0876fd4ae0781d18"></a>
## `cgltf_camera_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |
| `object` | `const cgltf_camera *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_camera_index ( const cgltf_data * data , const cgltf_camera * object )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_camera_index(data := input_data; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:898](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L898)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_02de531a783504ac"></a>
## `cgltf_component_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `component_type` | `cgltf_component_type` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_component_size ( cgltf_component_type component_type )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_component_size(component_type := input_component_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:880](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L880)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec5d557425e57217"></a>
## `cgltf_copy_extras_json`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |
| `extras` | `const cgltf_extras *` | Параметр исходного C-объявления. |
| `dest` | `char *` | Параметр исходного C-объявления. |
| `dest_size` | `cgltf_size *` | Параметр исходного C-объявления. |

```c
cgltf_result cgltf_copy_extras_json ( const cgltf_data * data , const cgltf_extras * extras , char * dest , cgltf_size * dest_size )
```

эта function устарела и будет удалена в будущем; вместо этого используйте cgltf_extras::data

**Native result:** `cgltf_result`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_copy_extras_json(data := input_data; extras := input_extras; dest := input_dest; dest_size := input_dest_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:886](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L886) · [cgltf.h:887](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L887)


<a id="method-capi_4b7ac177013ac904"></a>
## `cgltf_decode_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `string` | `char *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_decode_string ( char * string )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_decode_string(string := input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:861](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L861)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50c98a9ff743973d"></a>
## `cgltf_decode_uri`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `uri` | `char *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_decode_uri ( char * uri )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_decode_uri(uri := input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:862](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L862)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_171cc78049b42f77"></a>
## `cgltf_find_accessor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `prim` | `const cgltf_primitive *` | Параметр исходного C-объявления. |
| `type` | `cgltf_attribute_type` | Параметр исходного C-объявления. |
| `index` | `cgltf_int` | Параметр исходного C-объявления. |

```c
const cgltf_accessor * cgltf_find_accessor ( const cgltf_primitive * prim , cgltf_attribute_type type , cgltf_int index )
```

**Native result:** `const cgltf_accessor *`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_find_accessor(prim := input_prim; type := input_type; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:873](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L873)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3584c5cfd7558263"></a>
## `cgltf_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `cgltf_data *` | Параметр исходного C-объявления. |

```c
void cgltf_free ( cgltf_data * data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_free(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:866](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L866)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e9d0f5097a81139"></a>
## `cgltf_image_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |
| `object` | `const cgltf_image *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_image_index ( const cgltf_data * data , const cgltf_image * object )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_image_index(data := input_data; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:894](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L894)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc6b95275a286c3b"></a>
## `cgltf_light_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |
| `object` | `const cgltf_light *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_light_index ( const cgltf_data * data , const cgltf_light * object )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_light_index(data := input_data; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:899](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L899)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ecfdbde1ed5c3ff"></a>
## `cgltf_load_buffer_base64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `options` | `const cgltf_options *` | Параметр исходного C-объявления. |
| `size` | `cgltf_size` | Параметр исходного C-объявления. |
| `base64` | `const char *` | Параметр исходного C-объявления. |
| `out_data` | `void * *` | Параметр исходного C-объявления. |

```c
cgltf_result cgltf_load_buffer_base64 ( const cgltf_options * options , cgltf_size size , const char * base64 , void * * out_data )
```

**Native result:** `cgltf_result`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_load_buffer_base64(options := input_options; size := input_size; base64 := input_base64; out_data := input_out_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:859](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L859)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d5ade72101be0f63"></a>
## `cgltf_load_buffers`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `options` | `const cgltf_options *` | Параметр исходного C-объявления. |
| `data` | `cgltf_data *` | Параметр исходного C-объявления. |
| `gltf_path` | `const char *` | Параметр исходного C-объявления. |

```c
cgltf_result cgltf_load_buffers ( const cgltf_options * options , cgltf_data * data , const char * gltf_path )
```

**Native result:** `cgltf_result`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_load_buffers(options := input_options; data := input_data; gltf_path := input_gltf_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:854](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L854)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7279770fd6922458"></a>
## `cgltf_material_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |
| `object` | `const cgltf_material *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_material_index ( const cgltf_data * data , const cgltf_material * object )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_material_index(data := input_data; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:890](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L890)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6fd247c65a86bf2c"></a>
## `cgltf_mesh_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |
| `object` | `const cgltf_mesh *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_mesh_index ( const cgltf_data * data , const cgltf_mesh * object )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_mesh_index(data := input_data; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:889](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L889)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6765d7f87c6fcb47"></a>
## `cgltf_node_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |
| `object` | `const cgltf_node *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_node_index ( const cgltf_data * data , const cgltf_node * object )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_node_index(data := input_data; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:900](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L900)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_943678db7a8db365"></a>
## `cgltf_node_transform_local`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `const cgltf_node *` | Параметр исходного C-объявления. |
| `out_matrix` | `cgltf_float *` | Параметр исходного C-объявления. |

```c
void cgltf_node_transform_local ( const cgltf_node * node , cgltf_float * out_matrix )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_node_transform_local(node := input_node; out_matrix := input_out_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:868](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L868)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc4a7701e044c46e"></a>
## `cgltf_node_transform_world`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `const cgltf_node *` | Параметр исходного C-объявления. |
| `out_matrix` | `cgltf_float *` | Параметр исходного C-объявления. |

```c
void cgltf_node_transform_world ( const cgltf_node * node , cgltf_float * out_matrix )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_node_transform_world(node := input_node; out_matrix := input_out_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:869](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L869)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e4d6da9bdb099c2"></a>
## `cgltf_num_components`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `cgltf_type` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_num_components ( cgltf_type type )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_num_components(type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:879](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L879)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_638011558c3e39a9"></a>
## `cgltf_parse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `options` | `const cgltf_options *` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `size` | `cgltf_size` | Параметр исходного C-объявления. |
| `out_data` | `cgltf_data * *` | Параметр исходного C-объявления. |

```c
cgltf_result cgltf_parse ( const cgltf_options * options , const void * data , cgltf_size size , cgltf_data * * out_data )
```

**Native result:** `cgltf_result`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_parse(options := input_options; data := input_data; size := input_size; out_data := input_out_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:843](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L843)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e31ea90af83e755"></a>
## `cgltf_parse_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `options` | `const cgltf_options *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `out_data` | `cgltf_data * *` | Параметр исходного C-объявления. |

```c
cgltf_result cgltf_parse_file ( const cgltf_options * options , const char * path , cgltf_data * * out_data )
```

**Native result:** `cgltf_result`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_parse_file(options := input_options; path := input_path; out_data := input_out_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:849](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L849)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11b85207d942ff09"></a>
## `cgltf_sampler_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |
| `object` | `const cgltf_sampler *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_sampler_index ( const cgltf_data * data , const cgltf_sampler * object )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_sampler_index(data := input_data; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:896](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L896)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6aae2e916ef147b3"></a>
## `cgltf_scene_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |
| `object` | `const cgltf_scene *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_scene_index ( const cgltf_data * data , const cgltf_scene * object )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_scene_index(data := input_data; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:901](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L901)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_05c1d324e7c8a5c5"></a>
## `cgltf_skin_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |
| `object` | `const cgltf_skin *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_skin_index ( const cgltf_data * data , const cgltf_skin * object )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_skin_index(data := input_data; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:897](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L897)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5cabe6041b41d7de"></a>
## `cgltf_texture_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |
| `object` | `const cgltf_texture *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_texture_index ( const cgltf_data * data , const cgltf_texture * object )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_texture_index(data := input_data; object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:895](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L895)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fba943c21f20a301"></a>
## `cgltf_validate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `cgltf_data *` | Параметр исходного C-объявления. |

```c
cgltf_result cgltf_validate ( cgltf_data * data )
```

**Native result:** `cgltf_result`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_validate(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:864](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L864)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f19bd2a52afdf8d9"></a>
## `cgltf_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `options` | `const cgltf_options *` | Параметр исходного C-объявления. |
| `buffer` | `char *` | Параметр исходного C-объявления. |
| `size` | `cgltf_size` | Параметр исходного C-объявления. |
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |

```c
cgltf_size cgltf_write ( const cgltf_options * options , char * buffer , cgltf_size size , const cgltf_data * data )
```

**Native result:** `cgltf_size`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_write(options := input_options; buffer := input_buffer; size := input_size; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf_write.h:43](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f9bda05ccc3cd4b0"></a>
## `cgltf_write_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `options` | `const cgltf_options *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `data` | `const cgltf_data *` | Параметр исходного C-объявления. |

```c
cgltf_result cgltf_write_file ( const cgltf_options * options , const char * path , const cgltf_data * data )
```

**Native result:** `cgltf_result`.

**Форма вызова:**

```lm2
image\scene\cgltf\cgltf_write_file(options := input_options; path := input_path; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf_write.h:42](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
