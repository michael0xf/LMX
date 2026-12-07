# bundles_extra:cute_aseprite — справка по методам

Закреплённая версия исходников: `1.04`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_eb71cc28916198ee"></a>
## `cute_aseprite_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aseprite` | `@ase_t` | — |

```c
void cute_aseprite_free ( ase_t * aseprite )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_aseprite_free`](../image.lm2#L76743):**

```lm2
image\sprite\cute_aseprite\cute_aseprite_free(input_aseprite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_aseprite.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L109)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b2567857a78fadec"></a>
## `cute_aseprite_load_from_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | — |
| `mem_ctx` | `@` | — |

**Тип результата LMX:** `@ase_t`.

```c
ase_t * cute_aseprite_load_from_file ( const char * path , void * mem_ctx )
```

**Нативный результат:** `ase_t *`.

**Форма вызова [`cute_aseprite_load_from_file`](../image.lm2#L76720):**

```lm2
image\sprite\cute_aseprite\cute_aseprite_load_from_file(input_path input_mem_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_aseprite.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_99b452c5565428c3"></a>
## `cute_aseprite_load_from_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memory` | `const_void_ptr` | — |
| `size` | `int` | — |
| `mem_ctx` | `@` | — |

**Тип результата LMX:** `@ase_t`.

```c
ase_t * cute_aseprite_load_from_memory ( const void * memory , int size , void * mem_ctx )
```

**Нативный результат:** `ase_t *`.

**Форма вызова [`cute_aseprite_load_from_memory`](../image.lm2#L76734):**

```lm2
image\sprite\cute_aseprite\cute_aseprite_load_from_memory(input_memory input_size input_mem_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_aseprite.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
