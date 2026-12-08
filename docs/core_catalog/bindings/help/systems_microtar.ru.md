# systems:microtar — справка по методам

Закреплённая версия исходников: `v0.1.0`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_cca171f37c2023c0"></a>
## `mtar_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | — |

**Тип результата LMX:** `int`.

```c
int mtar_close ( mtar_t * tar )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_close`](../archive.lm2#L8329):**

```lm2
archive\microtar\mtar_close(input_tar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:66](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_close](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L66)


<a id="method-capi_111876a16fbcacac"></a>
## `mtar_finalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | — |

**Тип результата LMX:** `int`.

```c
int mtar_finalize ( mtar_t * tar )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_finalize`](../archive.lm2#L8334):**

```lm2
archive\microtar\mtar_finalize(input_tar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:79](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_finalize](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L79)


<a id="method-capi_11a12f4594220cea"></a>
## `mtar_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | — |
| `name` | `const_char_ptr` | — |
| `h` | `@mtar_header_t` | — |

**Тип результата LMX:** `int`.

```c
int mtar_find ( mtar_t * tar , const char * name , mtar_header_t * h )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_find`](../archive.lm2#L8221):**

```lm2
archive\microtar\mtar_find(input_tar input_name input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:71](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_find](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L71)


<a id="method-capi_d1ae9b003cb45e02"></a>
## `mtar_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | — |

**Тип результата LMX:** `int`.

```c
int mtar_next ( mtar_t * tar )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_next`](../archive.lm2#L8339):**

```lm2
archive\microtar\mtar_next(input_tar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:70](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_next](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L70)


<a id="method-capi_0ee291788cf66b28"></a>
## `mtar_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | — |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `mode` | `const_char_ptr` | — |

**Тип результата LMX:** `int`.

```c
int mtar_open ( mtar_t * tar , const char * filename , const char * mode )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_open`](../archive.lm2#L8207):**

```lm2
archive\microtar\mtar_open(input_tar input_filename input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:65](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L65)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_open](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L65)


<a id="method-capi_423c7d59fa1ed388"></a>
## `mtar_read_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | — |
| `ptr` | `@` | — |
| `size` | `uint` | — |

**Тип результата LMX:** `int`.

```c
int mtar_read_data ( mtar_t * tar , void * ptr , unsigned size )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_read_data`](../archive.lm2#L8263):**

```lm2
archive\microtar\mtar_read_data(input_tar input_ptr input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:73](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_read_data](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L73)


<a id="method-capi_77ed8f2eca2347c3"></a>
## `mtar_read_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | — |
| `h` | `@mtar_header_t` | — |

**Тип результата LMX:** `int`.

```c
int mtar_read_header ( mtar_t * tar , mtar_header_t * h )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_read_header`](../archive.lm2#L8287):**

```lm2
archive\microtar\mtar_read_header(input_tar input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:72](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_read_header](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L72)


<a id="method-capi_06b4c6c00e0ad7a1"></a>
## `mtar_rewind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | — |

**Тип результата LMX:** `int`.

```c
int mtar_rewind ( mtar_t * tar )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_rewind`](../archive.lm2#L8344):**

```lm2
archive\microtar\mtar_rewind(input_tar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:69](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_rewind](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L69)


<a id="method-capi_a978d58cd6b21922"></a>
## `mtar_seek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | — |
| `pos` | `uint` | — |

**Тип результата LMX:** `int`.

```c
int mtar_seek ( mtar_t * tar , unsigned pos )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_seek`](../archive.lm2#L8299):**

```lm2
archive\microtar\mtar_seek(input_tar input_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:68](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_seek](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L68)


<a id="method-capi_e87b93434283606d"></a>
## `mtar_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `int` | — |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * mtar_strerror ( int err )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mtar_strerror`](../archive.lm2#L8181):**

```lm2
archive\microtar\mtar_strerror(input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:63](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_strerror](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L63)


<a id="method-capi_a77791e16179c5fb"></a>
## `mtar_write_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | — |
| `data` | `const_void_ptr` | — |
| `size` | `uint` | — |

**Тип результата LMX:** `int`.

```c
int mtar_write_data ( mtar_t * tar , const void * data , unsigned size )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_write_data`](../archive.lm2#L8249):**

```lm2
archive\microtar\mtar_write_data(input_tar input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:78](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_write_data](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L78)


<a id="method-capi_5d1c70396ff66794"></a>
## `mtar_write_dir_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | — |
| `name` | `const_char_ptr` | — |

**Тип результата LMX:** `int`.

```c
int mtar_write_dir_header ( mtar_t * tar , const char * name )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_write_dir_header`](../archive.lm2#L8193):**

```lm2
archive\microtar\mtar_write_dir_header(input_tar input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:77](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_write_dir_header](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L77)


<a id="method-capi_b20585f4eb9815a5"></a>
## `mtar_write_file_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | — |
| `name` | `const_char_ptr` | — |
| `size` | `uint` | — |

**Тип результата LMX:** `int`.

```c
int mtar_write_file_header ( mtar_t * tar , const char * name , unsigned size )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_write_file_header`](../archive.lm2#L8235):**

```lm2
archive\microtar\mtar_write_file_header(input_tar input_name input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:76](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_write_file_header](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L76)


<a id="method-capi_6d312216e6c118e2"></a>
## `mtar_write_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | — |
| `h` | `@const_mtar_header_t` | — |

**Тип результата LMX:** `int`.

```c
int mtar_write_header ( mtar_t * tar , const mtar_header_t * h )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_write_header`](../archive.lm2#L8275):**

```lm2
archive\microtar\mtar_write_header(input_tar input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [microtar.h:75](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_write_header](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L75)
