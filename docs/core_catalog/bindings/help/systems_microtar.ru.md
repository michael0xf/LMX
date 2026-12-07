# systems:microtar — справка по методам

Закреплённая версия исходников: `v0.1.0`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_cca171f37c2023c0"></a>
## `mtar_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tar` | `mtar_t *` | Параметр исходного C-объявления. |

```c
int mtar_close ( mtar_t * tar )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\microtar\mtar_close(tar := input_tar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:66](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_111876a16fbcacac"></a>
## `mtar_finalize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tar` | `mtar_t *` | Параметр исходного C-объявления. |

```c
int mtar_finalize ( mtar_t * tar )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\microtar\mtar_finalize(tar := input_tar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:79](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11a12f4594220cea"></a>
## `mtar_find`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tar` | `mtar_t *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |
| `h` | `mtar_header_t *` | Параметр исходного C-объявления. |

```c
int mtar_find ( mtar_t * tar , const char * name , mtar_header_t * h )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\microtar\mtar_find(tar := input_tar; name := input_name; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:71](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d1ae9b003cb45e02"></a>
## `mtar_next`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tar` | `mtar_t *` | Параметр исходного C-объявления. |

```c
int mtar_next ( mtar_t * tar )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\microtar\mtar_next(tar := input_tar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:70](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0ee291788cf66b28"></a>
## `mtar_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tar` | `mtar_t *` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `mode` | `const char *` | Параметр исходного C-объявления. |

```c
int mtar_open ( mtar_t * tar , const char * filename , const char * mode )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\microtar\mtar_open(tar := input_tar; filename := input_filename; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:65](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_423c7d59fa1ed388"></a>
## `mtar_read_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tar` | `mtar_t *` | Параметр исходного C-объявления. |
| `ptr` | `void *` | Параметр исходного C-объявления. |
| `size` | `unsigned` | Параметр исходного C-объявления. |

```c
int mtar_read_data ( mtar_t * tar , void * ptr , unsigned size )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\microtar\mtar_read_data(tar := input_tar; ptr := input_ptr; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:73](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_77ed8f2eca2347c3"></a>
## `mtar_read_header`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tar` | `mtar_t *` | Параметр исходного C-объявления. |
| `h` | `mtar_header_t *` | Параметр исходного C-объявления. |

```c
int mtar_read_header ( mtar_t * tar , mtar_header_t * h )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\microtar\mtar_read_header(tar := input_tar; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:72](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_06b4c6c00e0ad7a1"></a>
## `mtar_rewind`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tar` | `mtar_t *` | Параметр исходного C-объявления. |

```c
int mtar_rewind ( mtar_t * tar )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\microtar\mtar_rewind(tar := input_tar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:69](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a978d58cd6b21922"></a>
## `mtar_seek`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tar` | `mtar_t *` | Параметр исходного C-объявления. |
| `pos` | `unsigned` | Параметр исходного C-объявления. |

```c
int mtar_seek ( mtar_t * tar , unsigned pos )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\microtar\mtar_seek(tar := input_tar; pos := input_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:68](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e87b93434283606d"></a>
## `mtar_strerror`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `err` | `int` | Параметр исходного C-объявления. |

```c
const char * mtar_strerror ( int err )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
archive\microtar\mtar_strerror(err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:63](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a77791e16179c5fb"></a>
## `mtar_write_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tar` | `mtar_t *` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `size` | `unsigned` | Параметр исходного C-объявления. |

```c
int mtar_write_data ( mtar_t * tar , const void * data , unsigned size )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\microtar\mtar_write_data(tar := input_tar; data := input_data; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:78](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d1c70396ff66794"></a>
## `mtar_write_dir_header`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tar` | `mtar_t *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |

```c
int mtar_write_dir_header ( mtar_t * tar , const char * name )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\microtar\mtar_write_dir_header(tar := input_tar; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:77](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b20585f4eb9815a5"></a>
## `mtar_write_file_header`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tar` | `mtar_t *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |
| `size` | `unsigned` | Параметр исходного C-объявления. |

```c
int mtar_write_file_header ( mtar_t * tar , const char * name , unsigned size )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\microtar\mtar_write_file_header(tar := input_tar; name := input_name; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:76](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d312216e6c118e2"></a>
## `mtar_write_header`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tar` | `mtar_t *` | Параметр исходного C-объявления. |
| `h` | `const mtar_header_t *` | Параметр исходного C-объявления. |

```c
int mtar_write_header ( mtar_t * tar , const mtar_header_t * h )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\microtar\mtar_write_header(tar := input_tar; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:75](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
