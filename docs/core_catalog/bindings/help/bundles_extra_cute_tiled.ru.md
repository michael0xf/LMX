# bundles_extra:cute_tiled — справка по методам

Закреплённая версия исходников: `1.06`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

<a id="example"></a>
## Пример на LMX · `cute_tiled_unset_flags`

Код плитки карты `0x40000007` объединяет номер 7 с признаком вертикального отражения. Для поиска изображения нужны только биты номера.

```lm2
TileNumber:
    return: int
    run:
        int: encodedTile 0x40000007
        return: document\map\cute_tiled\cute_tiled_unset_flags(encodedTile)
```

После удаления флагов получаем 7. Признак отражения можно прочитать из исходного кода перед отрисовкой.

[`cute_tiled_unset_flags`](#method-capi_1ff8f679298e1845)

## Практические примеры

- [Прочитать клеточный слой карты Tiled](#scenario-more_systems_tiled_map)

## Примеры вызовов

[`cute_tiled_free_map`](#worked-capi_b46b2bb3d9a209b6)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_e09e1a54bf4a5f1f"></a>
## `cute_tiled_free_external_tileset`

Освободите всю динамическую memory, связанную с этим внешним набором плиток.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tileset` | `@cute_tiled_tileset_t` | Разобранный внешний набор тайлов с определениями тайлов, сведениями об изображении и свойствами для освобождения. † |

```c
void cute_tiled_free_external_tileset ( cute_tiled_tileset_t * tileset )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_tiled_free_external_tileset`](../document.lm2#L66741):**

```lm2
document\map\cute_tiled\cute_tiled_free_external_tileset(input_tileset)
```

**Реализация в заголовке:** [cute_tiled.h:3173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3173)

Источник: [cute_tiled.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L186) · [cute_tiled.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L189)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b46b2bb3d9a209b6"></a>
## `cute_tiled_free_map`

Освободите всю динамическую memory, связанную с этой картой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `map` | `@cute_tiled_map_t` | Разобранная карта с размерами, наборами тайлов, слоями и данными объектов и свойств. † |

```c
void cute_tiled_free_map ( cute_tiled_map_t * map )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_tiled_free_map`](../document.lm2#L66725):**

```lm2
document\map\cute_tiled\cute_tiled_free_map(input_map)
```

<a id="worked-capi_b46b2bb3d9a209b6"></a>
**Пример на LMX · `cute_tiled_free_map`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    document\map\cute_tiled\cute_tiled_free_map(map)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `cute_tiled_free_map`.

**Реализация в заголовке:** [cute_tiled.h:3140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3140)

Источник: [cute_tiled.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L162) · [cute_tiled.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L165)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0a9c35c8175b407f"></a>
## `cute_tiled_get_flags`

Помощник для обработки данных тайла в /ref `cute_tiled_layer_t` `data`. flag хранятся в array GID `data` для переворачивания изображения. Получает все три type flag.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tile_data_gid` | `int` | Упакованный глобальный идентификатор тайла с номером тайла и битами отражения. † |
| `flip_horizontal` | `@int` | Принимает признак горизонтального отражения тайла. † |
| `flip_vertical` | `@int` | Принимает признак вертикального отражения тайла. † |
| `flip_diagonal` | `@int` | Принимает признак диагонального отражения тайла. † |

```c
static CUTE_TILED_INLINE void cute_tiled_get_flags ( int tile_data_gid , int * flip_horizontal , int * flip_vertical , int * flip_diagonal )
```

**Нативный результат:** `CUTE_TILED_INLINE void`.

**Форма вызова [`cute_tiled_get_flags`](../document.lm2#L66715):**

```lm2
document\map\cute_tiled\cute_tiled_get_flags(input_tile_data_gid input_flip_horizontal input_flip_vertical input_flip_diagonal)
```

**Реализация в заголовке:** [cute_tiled.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-328)

Источник: [cute_tiled.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L324) · [cute_tiled.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L328)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_bacd8d415d2c5c6e"></a>
## `cute_tiled_load_external_tileset`

Загрузите внешний набор тайлов с диска, помещенный в выделенную heap memory. `mem_ctx` может быть NULL. Он используется для пользовательских распределений.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `mem_ctx` | `@` | Контекст приложения, передаваемый обработчикам выделения памяти загрузчика тайлов. † |

**Тип результата LMX:** `@cute_tiled_tileset_t`.

```c
cute_tiled_tileset_t * cute_tiled_load_external_tileset ( const char * path , void * mem_ctx )
```

**Нативный результат:** `cute_tiled_tileset_t *`.

**Форма вызова [`cute_tiled_load_external_tileset`](../document.lm2#L66669):**

```lm2
document\map\cute_tiled\cute_tiled_load_external_tileset(input_path input_mem_ctx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обратите внимание, что эта function *совершенно необязательна* и полезна только в том случае, если вы хотите намеренно загружать наборы тайлов извне с вашей карты. Если да, рассмотрите возможность определения `CUTE_TILED_NO_EXTERNAL_TILESET_WARNING`, чтобы отключить предупреждения об отсутствии встроенных наборов плиток.

</details>

**Реализация в заголовке:** [cute_tiled.h:3146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3146)

Источник: [cute_tiled.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L167) · [cute_tiled.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L175)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f7d52b32b7b8e664"></a>
## `cute_tiled_load_external_tileset_from_memory`

Загрузите внешний набор тайлов из memory. `mem_ctx` может быть NULL. Он используется для пользовательских распределений.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memory` | `const_void_ptr` | Байты JSON карты либо внешнего набора тайлов для разбора. † |
| `size_in_bytes` | `int` | Число доступных входных байтов JSON. † |
| `mem_ctx` | `@` | Контекст приложения, передаваемый обработчикам выделения памяти загрузчика тайлов. † |

**Тип результата LMX:** `@cute_tiled_tileset_t`.

```c
cute_tiled_tileset_t * cute_tiled_load_external_tileset_from_memory ( const void * memory , int size_in_bytes , void * mem_ctx )
```

**Нативный результат:** `cute_tiled_tileset_t *`.

**Форма вызова [`cute_tiled_load_external_tileset_from_memory`](../document.lm2#L66698):**

```lm2
document\map\cute_tiled\cute_tiled_load_external_tileset_from_memory(input_memory input_size_in_bytes input_mem_ctx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обратите внимание, что эта function *совершенно необязательна* и полезна только в том случае, если вы хотите намеренно загружать наборы тайлов извне с вашей карты. Если да, рассмотрите возможность определения `CUTE_TILED_NO_EXTERNAL_TILESET_WARNING`, чтобы отключить предупреждения об отсутствии встроенных наборов плиток.

</details>

**Реализация в заголовке:** [cute_tiled.h:3163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3163)

Источник: [cute_tiled.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L177) · [cute_tiled.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L184)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_30a34d217c53af01"></a>
## `cute_tiled_load_map_from_file`

Загрузите карту с диска, помещенную в выделенную heap memory. `mem_ctx` может быть NULL. Он используется для пользовательских распределений.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `mem_ctx` | `@` | Контекст приложения, передаваемый обработчикам выделения памяти загрузчика тайлов. † |

**Тип результата LMX:** `@cute_tiled_map_t`.

```c
cute_tiled_map_t * cute_tiled_load_map_from_file ( const char * path , void * mem_ctx )
```

**Нативный результат:** `cute_tiled_map_t *`.

**Форма вызова [`cute_tiled_load_map_from_file`](../document.lm2#L66656):**

```lm2
document\map\cute_tiled\cute_tiled_load_map_from_file(input_path input_mem_ctx)
```

**Реализация в заголовке:** [cute_tiled.h:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-1445)

Источник: [cute_tiled.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L146) · [cute_tiled.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L150)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_597aeaa91faaf2d4"></a>
## `cute_tiled_load_map_from_memory`

Загрузите карту из memory. `mem_ctx` может быть NULL. Он используется для пользовательских распределений.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memory` | `const_void_ptr` | Байты JSON карты либо внешнего набора тайлов для разбора. † |
| `size_in_bytes` | `int` | Число доступных входных байтов JSON. † |
| `mem_ctx` | `@` | Контекст приложения, передаваемый обработчикам выделения памяти загрузчика тайлов. † |

**Тип результата LMX:** `@cute_tiled_map_t`.

```c
cute_tiled_map_t * cute_tiled_load_map_from_memory ( const void * memory , int size_in_bytes , void * mem_ctx )
```

**Нативный результат:** `cute_tiled_map_t *`.

**Форма вызова [`cute_tiled_load_map_from_memory`](../document.lm2#L66684):**

```lm2
document\map\cute_tiled\cute_tiled_load_map_from_memory(input_memory input_size_in_bytes input_mem_ctx)
```

**Реализация в заголовке:** [cute_tiled.h:3091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3091)

Источник: [cute_tiled.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L152) · [cute_tiled.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L155)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)

<a id="scenario-more_systems_tiled_map"></a>
**Прочитать клеточный слой карты Tiled**

Разберём JSON карты Tiled шириной в две клетки и высотой в одну. Слой хранит идентификаторы тайлов — изображений, размещаемых в клетках карты.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"

MoreSystemsTiledMap:
    return: int
    run:
        []char: json "{\"height\":1,\"width\":2,\"infinite\":false,\"orientation\":\"orthogonal\",\"tileheight\":16,\"tilewidth\":16,\"type\":\"map\",\"layers\":[{\"data\":[1,2],\"height\":1,\"width\":2,\"name\":\"ground\",\"opacity\":1,\"type\":\"tilelayer\",\"visible\":true,\"x\":0,\"y\":0}],\"tilesets\":[]}"
        @document\map\cute_tiled\cute_tiled_map_t: map document\map\cute_tiled\cute_tiled_load_map_from_memory(@json[0] Standard\strlen(@json[0]) 0)
        Standard\assert(map != 0 && map\width = 2 && map\height = 1)
        Standard\assert(map\tilewidth = 16 && map\tileheight = 16)
        Standard\assert(map\layers != 0 && map\layers\data_count = 2)
        Standard\assert(map\layers\data[0] = 1 && map\layers\data[1] = 2)
        document\map\cute_tiled\cute_tiled_free_map(map)
        Standard\puts("Tiled: 2x1 cells, tile IDs 1 and 2")
        return: 0
```

Получим размеры 2 × 1, размер тайла 16 × 16 и идентификаторы 1 и 2. После чтения карта освобождается одним вызовом.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tiled_map.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tiled_map.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_62d9235ce830da8d"></a>
## `cute_tiled_reverse_layers`

Меняет порядок слоев на обратный, поэтому они отображаются в порядке, обратном тому, который отображается в редакторе плиток.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `map` | `@cute_tiled_map_t` | Разобранная карта с размерами, наборами тайлов, слоями и данными объектов и свойств. † |

```c
void cute_tiled_reverse_layers ( cute_tiled_map_t * map )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_tiled_reverse_layers`](../document.lm2#L66731):**

```lm2
document\map\cute_tiled\cute_tiled_reverse_layers(input_map)
```

**Реализация в заголовке:** [cute_tiled.h:3067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3067)

Источник: [cute_tiled.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L157) · [cute_tiled.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L160)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1ff8f679298e1845"></a>
## `cute_tiled_unset_flags`

Помощник для обработки данных фрагмента в /ref `cute_tiled_layer_t` `data`. Снимает все flag переворачивания изображения в старшем bit /p `tile_data_gid`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tile_data_gid` | `int` | Упакованный глобальный идентификатор тайла с номером тайла и битами отражения. † |

**Тип результата LMX:** `int`.

```c
static CUTE_TILED_INLINE int cute_tiled_unset_flags ( int tile_data_gid )
```

**Нативный результат:** `CUTE_TILED_INLINE int`.

**Пример LMX:**

```lm2
document\map\cute_tiled\cute_tiled_unset_flags(1073741831)
```

Ожидаемый результат — `7`.

**Форма вызова [`cute_tiled_unset_flags`](../document.lm2#L66642):**

```lm2
document\map\cute_tiled\cute_tiled_unset_flags(input_tile_data_gid)
```

**Реализация в заголовке:** [cute_tiled.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-318)

Источник: [cute_tiled.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L314) · [cute_tiled.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L318)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)
