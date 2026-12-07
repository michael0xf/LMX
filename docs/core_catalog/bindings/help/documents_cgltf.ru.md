# documents:cgltf — справка по методам

Закреплённая версия исходников: `v1.15`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_26bdbde06744c159"></a>
## `cgltf_accessor_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_accessor_233d732a42` | — |

```c
cgltf_size cgltf_accessor_index ( const cgltf_data * data , const cgltf_accessor * object )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_accessor_index`](../image.lm2#L65731):**

```lm2
image\scene\cgltf\cgltf_accessor_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:891](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L891)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a7cf4ba615bf17a"></a>
## `cgltf_accessor_read_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accessor` | `c.lmx_documents_cgltf_readonly_cgltf_accessor_233d732a42` | — |
| `index` | `c.cgltf_size` | — |
| `out` | `@c.cgltf_float` | — |
| `element_size` | `c.cgltf_size` | — |

```c
cgltf_bool cgltf_accessor_read_float ( const cgltf_accessor * accessor , cgltf_size index , cgltf_float * out , cgltf_size element_size )
```

**Native result:** `cgltf_bool`.

**Форма вызова [`cgltf_accessor_read_float`](../image.lm2#L65492):**

```lm2
image\scene\cgltf\cgltf_accessor_read_float(input_accessor input_index input_out input_element_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:875](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L875)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bfbd00176ce64d81"></a>
## `cgltf_accessor_read_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accessor` | `c.lmx_documents_cgltf_readonly_cgltf_accessor_233d732a42` | — |
| `index` | `c.cgltf_size` | — |

```c
cgltf_size cgltf_accessor_read_index ( const cgltf_accessor * accessor , cgltf_size index )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_accessor_read_index`](../image.lm2#L65504):**

```lm2
image\scene\cgltf\cgltf_accessor_read_index(input_accessor input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:877](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L877)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0d34facfba52ca6"></a>
## `cgltf_accessor_read_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accessor` | `c.lmx_documents_cgltf_readonly_cgltf_accessor_233d732a42` | — |
| `index` | `c.cgltf_size` | — |
| `out` | `@c.cgltf_uint` | — |
| `element_size` | `c.cgltf_size` | — |

```c
cgltf_bool cgltf_accessor_read_uint ( const cgltf_accessor * accessor , cgltf_size index , cgltf_uint * out , cgltf_size element_size )
```

**Native result:** `cgltf_bool`.

**Форма вызова [`cgltf_accessor_read_uint`](../image.lm2#L65476):**

```lm2
image\scene\cgltf\cgltf_accessor_read_uint(input_accessor input_index input_out input_element_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:876](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L876)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d8b78ada0ce5b661"></a>
## `cgltf_accessor_unpack_floats`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accessor` | `c.lmx_documents_cgltf_readonly_cgltf_accessor_233d732a42` | — |
| `out` | `@c.cgltf_float` | — |
| `float_count` | `c.cgltf_size` | — |

```c
cgltf_size cgltf_accessor_unpack_floats ( const cgltf_accessor * accessor , cgltf_float * out , cgltf_size float_count )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_accessor_unpack_floats`](../image.lm2#L65534):**

```lm2
image\scene\cgltf\cgltf_accessor_unpack_floats(input_accessor input_out input_float_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:883](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L883)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b650f772050df3e"></a>
## `cgltf_accessor_unpack_indices`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accessor` | `c.lmx_documents_cgltf_readonly_cgltf_accessor_233d732a42` | — |
| `out` | `@` | — |
| `out_component_size` | `c.cgltf_size` | — |
| `index_count` | `c.cgltf_size` | — |

```c
cgltf_size cgltf_accessor_unpack_indices ( const cgltf_accessor * accessor , void * out , cgltf_size out_component_size , cgltf_size index_count )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_accessor_unpack_indices`](../image.lm2#L65520):**

```lm2
image\scene\cgltf\cgltf_accessor_unpack_indices(input_accessor input_out input_out_component_size input_index_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:884](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L884)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ca5b42c229447fc"></a>
## `cgltf_animation_channel_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `animation` | `c.lmx_documents_cgltf_readonly_cgltf_animation_59c753a0ba` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_animation_channel_f1a9adde69` | — |

```c
cgltf_size cgltf_animation_channel_index ( const cgltf_animation * animation , const cgltf_animation_channel * object )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_animation_channel_index`](../image.lm2#L65546):**

```lm2
image\scene\cgltf\cgltf_animation_channel_index(input_animation input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:904](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L904)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6fdee61f769c570"></a>
## `cgltf_animation_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_animation_59c753a0ba` | — |

```c
cgltf_size cgltf_animation_index ( const cgltf_data * data , const cgltf_animation * object )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_animation_index`](../image.lm2#L65719):**

```lm2
image\scene\cgltf\cgltf_animation_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:902](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L902)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eb2e8ffe4929340e"></a>
## `cgltf_animation_sampler_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `animation` | `c.lmx_documents_cgltf_readonly_cgltf_animation_59c753a0ba` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_animation_sampler_c724c71477` | — |

```c
cgltf_size cgltf_animation_sampler_index ( const cgltf_animation * animation , const cgltf_animation_sampler * object )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_animation_sampler_index`](../image.lm2#L65558):**

```lm2
image\scene\cgltf\cgltf_animation_sampler_index(input_animation input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:903](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L903)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db2f8b5a4264cf92"></a>
## `cgltf_buffer_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_buffer_dfae081829` | — |

```c
cgltf_size cgltf_buffer_index ( const cgltf_data * data , const cgltf_buffer * object )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_buffer_index`](../image.lm2#L65683):**

```lm2
image\scene\cgltf\cgltf_buffer_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:893](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L893)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7334e23afc76799c"></a>
## `cgltf_buffer_view_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `c.lmx_documents_cgltf_readonly_cgltf_buffer_view_2ac8d75065` | — |

```c
const uint8_t * cgltf_buffer_view_data ( const cgltf_buffer_view * view )
```

**Native result:** `const uint8_t *`.

**Форма вызова [`cgltf_buffer_view_data`](../image.lm2#L65448):**

```lm2
image\scene\cgltf\cgltf_buffer_view_data(input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:871](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L871)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe3ca672e21d7856"></a>
## `cgltf_buffer_view_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_buffer_view_2ac8d75065` | — |

```c
cgltf_size cgltf_buffer_view_index ( const cgltf_data * data , const cgltf_buffer_view * object )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_buffer_view_index`](../image.lm2#L65659):**

```lm2
image\scene\cgltf\cgltf_buffer_view_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:892](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L892)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_528a5e1b0c4c5d28"></a>
## `cgltf_calc_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `c.cgltf_type` | — |
| `component_type` | `c.cgltf_component_type` | — |

```c
cgltf_size cgltf_calc_size ( cgltf_type type , cgltf_component_type component_type )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_calc_size`](../image.lm2#L65460):**

```lm2
image\scene\cgltf\cgltf_calc_size(input_type input_component_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:881](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L881)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0876fd4ae0781d18"></a>
## `cgltf_camera_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_camera_39bc243d07` | — |

```c
cgltf_size cgltf_camera_index ( const cgltf_data * data , const cgltf_camera * object )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_camera_index`](../image.lm2#L65695):**

```lm2
image\scene\cgltf\cgltf_camera_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:898](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L898)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_02de531a783504ac"></a>
## `cgltf_component_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `component_type` | `c.cgltf_component_type` | — |

```c
cgltf_size cgltf_component_size ( cgltf_component_type component_type )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_component_size`](../image.lm2#L65428):**

```lm2
image\scene\cgltf\cgltf_component_size(input_component_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:880](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L880)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec5d557425e57217"></a>
## `cgltf_copy_extras_json`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `extras` | `c.lmx_documents_cgltf_readonly_cgltf_extras_7a3447b305` | — |
| `dest` | `@char` | — |
| `dest_size` | `@c.cgltf_size` | — |

```c
cgltf_result cgltf_copy_extras_json ( const cgltf_data * data , const cgltf_extras * extras , char * dest , cgltf_size * dest_size )
```

эта function устарела и будет удалена в будущем; вместо этого используйте cgltf_extras::data

**Native result:** `cgltf_result`.

**Форма вызова [`cgltf_copy_extras_json`](../image.lm2#L65599):**

```lm2
image\scene\cgltf\cgltf_copy_extras_json(input_data input_extras input_dest input_dest_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:886](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L886) · [cgltf.h:887](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L887)


<a id="method-capi_4b7ac177013ac904"></a>
## `cgltf_decode_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `@char` | — |

```c
cgltf_size cgltf_decode_string ( char * string )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_decode_string`](../image.lm2#L65892):**

```lm2
image\scene\cgltf\cgltf_decode_string(input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:861](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L861)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50c98a9ff743973d"></a>
## `cgltf_decode_uri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@char` | — |

```c
cgltf_size cgltf_decode_uri ( char * uri )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_decode_uri`](../image.lm2#L65901):**

```lm2
image\scene\cgltf\cgltf_decode_uri(input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:862](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L862)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_171cc78049b42f77"></a>
## `cgltf_find_accessor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prim` | `c.lmx_documents_cgltf_readonly_cgltf_primitive_6f80614091` | — |
| `type` | `c.cgltf_attribute_type` | — |
| `index` | `c.cgltf_int` | — |

```c
const cgltf_accessor * cgltf_find_accessor ( const cgltf_primitive * prim , cgltf_attribute_type type , cgltf_int index )
```

**Native result:** `const cgltf_accessor *`.

**Форма вызова [`cgltf_find_accessor`](../image.lm2#L65864):**

```lm2
image\scene\cgltf\cgltf_find_accessor(input_prim input_type input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:873](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L873)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3584c5cfd7558263"></a>
## `cgltf_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@c.cgltf_data` | — |

```c
void cgltf_free ( cgltf_data * data )
```

**Native result:** `void`.

**Форма вызова [`cgltf_free`](../image.lm2#L65882):**

```lm2
image\scene\cgltf\cgltf_free(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:866](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L866)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e9d0f5097a81139"></a>
## `cgltf_image_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_image_045ff9e694` | — |

```c
cgltf_size cgltf_image_index ( const cgltf_data * data , const cgltf_image * object )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_image_index`](../image.lm2#L65635):**

```lm2
image\scene\cgltf\cgltf_image_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:894](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L894)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc6b95275a286c3b"></a>
## `cgltf_light_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_light_fd1038aa19` | — |

```c
cgltf_size cgltf_light_index ( const cgltf_data * data , const cgltf_light * object )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_light_index`](../image.lm2#L65707):**

```lm2
image\scene\cgltf\cgltf_light_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:899](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L899)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ecfdbde1ed5c3ff"></a>
## `cgltf_load_buffer_base64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `c.lmx_documents_cgltf_readonly_cgltf_options_1a79f93886` | — |
| `size` | `c.cgltf_size` | — |
| `base64` | `c.lmx_documents_cgltf_readonly_char_7f4ccf108b` | — |
| `out_data` | `@@` | — |

```c
cgltf_result cgltf_load_buffer_base64 ( const cgltf_options * options , cgltf_size size , const char * base64 , void * * out_data )
```

**Native result:** `cgltf_result`.

**Форма вызова [`cgltf_load_buffer_base64`](../image.lm2#L65776):**

```lm2
image\scene\cgltf\cgltf_load_buffer_base64(input_options input_size input_base64 input_out_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:859](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L859)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d5ade72101be0f63"></a>
## `cgltf_load_buffers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `c.lmx_documents_cgltf_readonly_cgltf_options_1a79f93886` | — |
| `data` | `@c.cgltf_data` | — |
| `gltf_path` | `c.lmx_documents_cgltf_readonly_char_7f4ccf108b` | — |

```c
cgltf_result cgltf_load_buffers ( const cgltf_options * options , cgltf_data * data , const char * gltf_path )
```

**Native result:** `cgltf_result`.

**Форма вызова [`cgltf_load_buffers`](../image.lm2#L65834):**

```lm2
image\scene\cgltf\cgltf_load_buffers(input_options input_data input_gltf_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:854](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L854)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7279770fd6922458"></a>
## `cgltf_material_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_material_627716442e` | — |

```c
cgltf_size cgltf_material_index ( const cgltf_data * data , const cgltf_material * object )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_material_index`](../image.lm2#L65671):**

```lm2
image\scene\cgltf\cgltf_material_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:890](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L890)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6fd247c65a86bf2c"></a>
## `cgltf_mesh_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_mesh_3ce60b4296` | — |

```c
cgltf_size cgltf_mesh_index ( const cgltf_data * data , const cgltf_mesh * object )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_mesh_index`](../image.lm2#L65582):**

```lm2
image\scene\cgltf\cgltf_mesh_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:889](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L889)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6765d7f87c6fcb47"></a>
## `cgltf_node_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_node_21a1443267` | — |

```c
cgltf_size cgltf_node_index ( const cgltf_data * data , const cgltf_node * object )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_node_index`](../image.lm2#L65623):**

```lm2
image\scene\cgltf\cgltf_node_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:900](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L900)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_943678db7a8db365"></a>
## `cgltf_node_transform_local`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `c.lmx_documents_cgltf_readonly_cgltf_node_21a1443267` | — |
| `out_matrix` | `@c.cgltf_float` | — |

```c
void cgltf_node_transform_local ( const cgltf_node * node , cgltf_float * out_matrix )
```

**Native result:** `void`.

**Форма вызова [`cgltf_node_transform_local`](../image.lm2#L65754):**

```lm2
image\scene\cgltf\cgltf_node_transform_local(input_node input_out_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:868](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L868)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc4a7701e044c46e"></a>
## `cgltf_node_transform_world`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `c.lmx_documents_cgltf_readonly_cgltf_node_21a1443267` | — |
| `out_matrix` | `@c.cgltf_float` | — |

```c
void cgltf_node_transform_world ( const cgltf_node * node , cgltf_float * out_matrix )
```

**Native result:** `void`.

**Форма вызова [`cgltf_node_transform_world`](../image.lm2#L65760):**

```lm2
image\scene\cgltf\cgltf_node_transform_world(input_node input_out_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:869](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L869)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e4d6da9bdb099c2"></a>
## `cgltf_num_components`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `c.cgltf_type` | — |

```c
cgltf_size cgltf_num_components ( cgltf_type type )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_num_components`](../image.lm2#L65438):**

```lm2
image\scene\cgltf\cgltf_num_components(input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:879](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L879)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_638011558c3e39a9"></a>
## `cgltf_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `c.lmx_documents_cgltf_readonly_cgltf_options_1a79f93886` | — |
| `data` | `c.lmx_documents_cgltf_readonly_void_1a5545e8fd` | — |
| `size` | `c.cgltf_size` | — |
| `out_data` | `@@c.cgltf_data` | — |

```c
cgltf_result cgltf_parse ( const cgltf_options * options , const void * data , cgltf_size size , cgltf_data * * out_data )
```

**Native result:** `cgltf_result`.

**Форма вызова [`cgltf_parse`](../image.lm2#L65792):**

```lm2
image\scene\cgltf\cgltf_parse(input_options input_data input_size input_out_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:843](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L843)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e31ea90af83e755"></a>
## `cgltf_parse_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `c.lmx_documents_cgltf_readonly_cgltf_options_1a79f93886` | — |
| `path` | `c.lmx_documents_cgltf_readonly_char_7f4ccf108b` | — |
| `out_data` | `@@c.cgltf_data` | — |

```c
cgltf_result cgltf_parse_file ( const cgltf_options * options , const char * path , cgltf_data * * out_data )
```

**Native result:** `cgltf_result`.

**Форма вызова [`cgltf_parse_file`](../image.lm2#L65806):**

```lm2
image\scene\cgltf\cgltf_parse_file(input_options input_path input_out_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:849](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L849)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11b85207d942ff09"></a>
## `cgltf_sampler_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_sampler_c34a9a2aa9` | — |

```c
cgltf_size cgltf_sampler_index ( const cgltf_data * data , const cgltf_sampler * object )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_sampler_index`](../image.lm2#L65570):**

```lm2
image\scene\cgltf\cgltf_sampler_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:896](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L896)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6aae2e916ef147b3"></a>
## `cgltf_scene_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_scene_d9593fc15a` | — |

```c
cgltf_size cgltf_scene_index ( const cgltf_data * data , const cgltf_scene * object )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_scene_index`](../image.lm2#L65743):**

```lm2
image\scene\cgltf\cgltf_scene_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:901](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L901)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_05c1d324e7c8a5c5"></a>
## `cgltf_skin_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_skin_5d399cedaa` | — |

```c
cgltf_size cgltf_skin_index ( const cgltf_data * data , const cgltf_skin * object )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_skin_index`](../image.lm2#L65647):**

```lm2
image\scene\cgltf\cgltf_skin_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:897](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L897)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5cabe6041b41d7de"></a>
## `cgltf_texture_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_texture_126a6d3999` | — |

```c
cgltf_size cgltf_texture_index ( const cgltf_data * data , const cgltf_texture * object )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_texture_index`](../image.lm2#L65611):**

```lm2
image\scene\cgltf\cgltf_texture_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:895](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L895)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fba943c21f20a301"></a>
## `cgltf_validate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@c.cgltf_data` | — |

```c
cgltf_result cgltf_validate ( cgltf_data * data )
```

**Native result:** `cgltf_result`.

**Форма вызова [`cgltf_validate`](../image.lm2#L65874):**

```lm2
image\scene\cgltf\cgltf_validate(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf.h:864](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L864)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f19bd2a52afdf8d9"></a>
## `cgltf_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `c.lmx_documents_cgltf_readonly_cgltf_options_1a79f93886` | — |
| `buffer` | `@char` | — |
| `size` | `c.cgltf_size` | — |
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |

```c
cgltf_size cgltf_write ( const cgltf_options * options , char * buffer , cgltf_size size , const cgltf_data * data )
```

**Native result:** `cgltf_size`.

**Форма вызова [`cgltf_write`](../image.lm2#L65850):**

```lm2
image\scene\cgltf\cgltf_write(input_options input_buffer input_size input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf_write.h:43](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f9bda05ccc3cd4b0"></a>
## `cgltf_write_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `c.lmx_documents_cgltf_readonly_cgltf_options_1a79f93886` | — |
| `path` | `c.lmx_documents_cgltf_readonly_char_7f4ccf108b` | — |
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |

```c
cgltf_result cgltf_write_file ( const cgltf_options * options , const char * path , const cgltf_data * data )
```

**Native result:** `cgltf_result`.

**Форма вызова [`cgltf_write_file`](../image.lm2#L65820):**

```lm2
image\scene\cgltf\cgltf_write_file(input_options input_path input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cgltf_write.h:42](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
