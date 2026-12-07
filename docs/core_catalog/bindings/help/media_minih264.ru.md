# media:minih264 — справка по методам

Закреплённая версия исходников: `207dee34b6996cc51570ca3b92f2f98c76176749`. Лицензия: CC0-1.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_dc0749b163baf200"></a>
## `H264E_encode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `H264E_persist_t *` | Параметр исходного C-объявления. |
| `scratch` | `H264E_scratch_t *` | Параметр исходного C-объявления. |
| `run_param` | `const H264E_run_param_t *` | Параметр исходного C-объявления. |
| `frame` | `H264E_io_yuv_t *` | Параметр исходного C-объявления. |
| `coded_data` | `unsigned char * *` | Параметр исходного C-объявления. |
| `sizeof_coded_data` | `int *` | Параметр исходного C-объявления. |

```c
int H264E_encode ( H264E_persist_t * enc , H264E_scratch_t * scratch , const H264E_run_param_t * run_param , H264E_io_yuv_t * frame , unsigned char * * coded_data , int * sizeof_coded_data )
```

Кодирование одного видеокадра

output buffer находится в рабочей области RAM.

**Результат:** -ноль в случае успеха
-error code (H264E_STATUS_*), в случае неудачи

**Форма вызова:**

```lm2
video\minih264\H264E_encode(enc := input_enc; scratch := input_scratch; run_param := input_run_param; frame := input_frame; coded_data := input_coded_data; sizeof_coded_data := input_sizeof_coded_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minih264e.h:282](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L282) · [minih264e.h:291](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L291)


<a id="method-capi_2f2d699135e1cf63"></a>
## `H264E_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `H264E_persist_t *` | Параметр исходного C-объявления. |
| `param` | `const H264E_create_param_t *` | Параметр исходного C-объявления. |

```c
int H264E_init ( H264E_persist_t * enc , const H264E_create_param_t * param )
```

Инициализировать сеанс кодирования

**Результат:** -ноль в случае успеха
-error code (H264E_STATUS_*), в случае неудачи

**Форма вызова:**

```lm2
video\minih264\H264E_init(enc := input_enc; param := input_param)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minih264e.h:270](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L270) · [minih264e.h:277](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L277)


<a id="method-capi_27a199f78f570bbc"></a>
## `H264E_set_vbv_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `H264E_persist_t *` | Параметр исходного C-объявления. |
| `vbv_size_bytes` | `int` | Параметр исходного C-объявления. |
| `vbv_fullness_bytes` | `int` | Параметр исходного C-объявления. |

```c
void H264E_set_vbv_state ( H264E_persist_t * enc , int vbv_size_bytes , int vbv_fullness_bytes )
```

Это function "hack" для установки внутреннего состояния управления скоростью. Обратите внимание, что кодер позволяет приложению полностью игнорировать управление скоростью, поэтому эту function следует использовать только ленивым программистам, которые просто хотят изменить размер VBV, не реализуя пользовательское управление скоростью.

Обратите внимание, что уровень H.264 определяется размером VBV при инициализации.

**Native result:** `void`.

**Форма вызова:**

```lm2
video\minih264\H264E_set_vbv_state(enc := input_enc; vbv_size_bytes := input_vbv_size_bytes; vbv_fullness_bytes := input_vbv_fullness_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minih264e.h:300](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L300) · [minih264e.h:308](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L308)


<a id="method-capi_456860c95259f83f"></a>
## `H264E_sizeof`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `param` | `const H264E_create_param_t *` | Параметр исходного C-объявления. |
| `sizeof_persist` | `int *` | Параметр исходного C-объявления. |
| `sizeof_scratch` | `int *` | Параметр исходного C-объявления. |

```c
int H264E_sizeof ( const H264E_create_param_t * param , int * sizeof_persist , int * sizeof_scratch )
```

Возвращает требования к постоянной и рабочей memory для заданных параметров кодирования.

**Результат:** -ноль в случае успеха
-error code (H264E_STATUS_*), в случае неудачи

пример:

int sizeof_persist, sizeof_scratch, error;
H264E_persist_t * enc;
H264E_scratch_t * scratch;

error = H264E_sizeof(param, &sizeof_persist, &sizeof_scratch);
if (!error)
{
enc     = malloc(sizeof_persist);
scratch = malloc(sizeof_scratch);
error = H264E_init(enc, param);
}

**Форма вызова:**

```lm2
video\minih264\H264E_sizeof(param := input_param; sizeof_persist := input_sizeof_persist; sizeof_scratch := input_sizeof_scratch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minih264e.h:242](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L242) · [minih264e.h:264](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L264)
