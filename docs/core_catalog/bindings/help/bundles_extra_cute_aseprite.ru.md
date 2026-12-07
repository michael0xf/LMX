# bundles_extra:cute_aseprite — справка по методам

Закреплённая версия исходников: `1.04`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_eb71cc28916198ee"></a>
## `cute_aseprite_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aseprite` | `ase_t *` | Параметр исходного C-объявления. |

```c
void cute_aseprite_free ( ase_t * aseprite )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\sprite\cute_aseprite\cute_aseprite_free(aseprite := input_aseprite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_aseprite.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L109)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b2567857a78fadec"></a>
## `cute_aseprite_load_from_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const char *` | Параметр исходного C-объявления. |
| `mem_ctx` | `void *` | Параметр исходного C-объявления. |

```c
ase_t * cute_aseprite_load_from_file ( const char * path , void * mem_ctx )
```

**Native result:** `ase_t *`.

**Форма вызова:**

```lm2
image\sprite\cute_aseprite\cute_aseprite_load_from_file(path := input_path; mem_ctx := input_mem_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_aseprite.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_99b452c5565428c3"></a>
## `cute_aseprite_load_from_memory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `memory` | `const void *` | Параметр исходного C-объявления. |
| `size` | `int` | Параметр исходного C-объявления. |
| `mem_ctx` | `void *` | Параметр исходного C-объявления. |

```c
ase_t * cute_aseprite_load_from_memory ( const void * memory , int size , void * mem_ctx )
```

**Native result:** `ase_t *`.

**Форма вызова:**

```lm2
image\sprite\cute_aseprite\cute_aseprite_load_from_memory(memory := input_memory; size := input_size; mem_ctx := input_mem_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_aseprite.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
