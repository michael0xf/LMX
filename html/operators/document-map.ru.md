# Картографические данные

Картографические данные — библиотека cute_tiled.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.map`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| cute_tiled | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L66018) | Чтение карт и наборов тайлов Tiled, просмотр слоёв, объектов и идентификаторов тайлов. |

<a id="purpose-parsing"></a>
## Чтение картографических данных

Tiled-карта содержит слои, объекты и наборы тайлов. Загрузка создаёт объект карты; в GID тайла отдельные биты задают отражение, поэтому флаги отделяют от собственно номера тайла.

| Аргументы | Назначение и использование |
| --- | --- |
| `mem_ctx`, `path`, `memory`, `size_in_bytes`, `map`, `tileset` | Файл или JSON в памяти с длиной в байтах; map/tileset выбирают загруженный объект, mem_ctx передаётся аллокаторам. |
| `tile_data_gid`, `flip_horizontal`, `flip_vertical`, `flip_diagonal` | GID тайла с битами отражения. Выходные flip_* получают отдельные флаги; unset_flags возвращает номер тайла без этих битов. |

- [`document.map\cute_tiled_free_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L66129)

  Освободите всю динамическую memory, связанную с этим внешним набором плиток.

  **Форма вызова [`cute_tiled_free_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L66129):**

  ```lm2
  document.map\cute_tiled\cute_tiled_free_external_tileset(input_tileset)
  ```

  **Реализация в заголовке:** [cute_tiled.h:3173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3173) · [LMX adapter: document.lm2:66123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66123)

  Источник: [cute_tiled.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-186) · [LMX adapter: document.lm2:66123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66123) · [cute_tiled.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-189) · [LMX adapter: document.lm2:66123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66123)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_e09e1a54bf4a5f1f).

  <a id="reading-method-capi_e09e1a54bf4a5f1f"></a>

  [По теме: Как tile map строит игровой мир из cells, layers и объектов](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru)

- [`document.map\cute_tiled_free_map`](../../docs/core_catalog/bindings/document.lm2#L66111)

  Освободите всю динамическую memory, связанную с этой картой.

  **Форма вызова [`cute_tiled_free_map`](../../docs/core_catalog/bindings/document.lm2#L66111):**

  ```lm2
  document.map\cute_tiled\cute_tiled_free_map(input_map)
  ```

  <a id="worked-capi_b46b2bb3d9a209b6"></a>
  **Пример на LMX · `cute_tiled_free_map`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      document.map\cute_tiled\cute_tiled_free_map(map)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `cute_tiled_free_map`.

  **Реализация в заголовке:** [cute_tiled.h:3140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3140) · [LMX adapter: document.lm2:66105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66105)

  Источник: [cute_tiled.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-162) · [LMX adapter: document.lm2:66105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66105) · [cute_tiled.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-165) · [LMX adapter: document.lm2:66105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66105)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_b46b2bb3d9a209b6).

  <a id="reading-method-capi_b46b2bb3d9a209b6"></a>

  [По теме: Как tile map строит игровой мир из cells, layers и объектов](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru)

- [`document.map\cute_tiled_get_flags`](../../docs/core_catalog/bindings/document.lm2#L66100)

  Помощник для обработки данных тайла в /ref `cute_tiled_layer_t` `data`. flag хранятся в array GID `data` для переворачивания изображения. Получает все три type flag.

  **Форма вызова [`cute_tiled_get_flags`](../../docs/core_catalog/bindings/document.lm2#L66100):**

  ```lm2
  document.map\cute_tiled\cute_tiled_get_flags(input_tile_data_gid input_flip_horizontal input_flip_vertical input_flip_diagonal)
  ```

  **Реализация в заголовке:** [cute_tiled.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-328) · [LMX adapter: document.lm2:66090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66090)

  Источник: [cute_tiled.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-324) · [LMX adapter: document.lm2:66090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66090) · [cute_tiled.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-328) · [LMX adapter: document.lm2:66090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66090)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_0a9c35c8175b407f).

  <a id="reading-method-capi_0a9c35c8175b407f"></a>

  [По теме: Как tile map строит игровой мир из cells, layers и объектов](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru)

- [`document.map\cute_tiled_load_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L66056)

  Загрузите внешний набор тайлов с диска, помещенный в выделенную heap memory. `mem_ctx` может быть NULL. Он используется для пользовательских распределений.

  **Форма вызова [`cute_tiled_load_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L66056):**

  ```lm2
  document.map\cute_tiled\cute_tiled_load_external_tileset(input_path input_mem_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что эта function *совершенно необязательна* и полезна только в том случае, если вы хотите намеренно загружать наборы тайлов извне с вашей карты. Если да, рассмотрите возможность определения `CUTE_TILED_NO_EXTERNAL_TILESET_WARNING`, чтобы отключить предупреждения об отсутствии встроенных наборов плиток.

  </details>

  **Реализация в заголовке:** [cute_tiled.h:3146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3146) · [LMX adapter: document.lm2:66047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66047)

  Источник: [cute_tiled.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-167) · [LMX adapter: document.lm2:66047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66047) · [cute_tiled.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-175) · [LMX adapter: document.lm2:66047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66047)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_bacd8d415d2c5c6e).

  <a id="reading-method-capi_bacd8d415d2c5c6e"></a>

  [По теме: Как tile map строит игровой мир из cells, layers и объектов](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru)

- [`document.map\cute_tiled_load_external_tileset_from_memory`](../../docs/core_catalog/bindings/document.lm2#L66085)

  Загрузите внешний набор тайлов из memory. `mem_ctx` может быть NULL. Он используется для пользовательских распределений.

  **Форма вызова [`cute_tiled_load_external_tileset_from_memory`](../../docs/core_catalog/bindings/document.lm2#L66085):**

  ```lm2
  document.map\cute_tiled\cute_tiled_load_external_tileset_from_memory(input_memory input_size_in_bytes input_mem_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что эта function *совершенно необязательна* и полезна только в том случае, если вы хотите намеренно загружать наборы тайлов извне с вашей карты. Если да, рассмотрите возможность определения `CUTE_TILED_NO_EXTERNAL_TILESET_WARNING`, чтобы отключить предупреждения об отсутствии встроенных наборов плиток.

  </details>

  **Реализация в заголовке:** [cute_tiled.h:3163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3163) · [LMX adapter: document.lm2:66075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66075)

  Источник: [cute_tiled.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-177) · [LMX adapter: document.lm2:66075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66075) · [cute_tiled.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-184) · [LMX adapter: document.lm2:66075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66075)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_f7d52b32b7b8e664).

  <a id="reading-method-capi_f7d52b32b7b8e664"></a>

  [По теме: Как tile map строит игровой мир из cells, layers и объектов](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru)

- [`document.map\cute_tiled_load_map_from_file`](../../docs/core_catalog/bindings/document.lm2#L66043)

  Загрузите карту с диска, помещенную в выделенную heap memory. `mem_ctx` может быть NULL. Он используется для пользовательских распределений.

  **Форма вызова [`cute_tiled_load_map_from_file`](../../docs/core_catalog/bindings/document.lm2#L66043):**

  ```lm2
  document.map\cute_tiled\cute_tiled_load_map_from_file(input_path input_mem_ctx)
  ```

  **Реализация в заголовке:** [cute_tiled.h:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-1445) · [LMX adapter: document.lm2:66034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66034)

  Источник: [cute_tiled.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-146) · [LMX adapter: document.lm2:66034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66034) · [cute_tiled.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-150) · [LMX adapter: document.lm2:66034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66034)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_30a34d217c53af01).

  <a id="reading-method-capi_30a34d217c53af01"></a>

  [По теме: Как tile map строит игровой мир из cells, layers и объектов](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru)

- [`document.map\cute_tiled_load_map_from_memory`](../../docs/core_catalog/bindings/document.lm2#L66071)

  Загрузите карту из memory. `mem_ctx` может быть NULL. Он используется для пользовательских распределений.

  **Форма вызова [`cute_tiled_load_map_from_memory`](../../docs/core_catalog/bindings/document.lm2#L66071):**

  ```lm2
  document.map\cute_tiled\cute_tiled_load_map_from_memory(input_memory input_size_in_bytes input_mem_ctx)
  ```

  **Реализация в заголовке:** [cute_tiled.h:3091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3091) · [LMX adapter: document.lm2:66061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66061)

  Источник: [cute_tiled.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-152) · [LMX adapter: document.lm2:66061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66061) · [cute_tiled.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-155) · [LMX adapter: document.lm2:66061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66061)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_597aeaa91faaf2d4).

  <a id="reading-method-capi_597aeaa91faaf2d4"></a>

  [По теме: Как tile map строит игровой мир из cells, layers и объектов](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru)

  <a id="scenario-more_systems_tiled_map"></a>
  **Прочитать клеточный слой карты Tiled**

  Разберём JSON карты Tiled шириной в две клетки и высотой в одну. Слой хранит идентификаторы тайлов — изображений, размещаемых в клетках карты.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsTiledMap:
      return: int
      run:
          json :[]char "{\"height\":1,\"width\":2,\"infinite\":false,\"orientation\":\"orthogonal\",\"tileheight\":16,\"tilewidth\":16,\"type\":\"map\",\"layers\":[{\"data\":[1,2],\"height\":1,\"width\":2,\"name\":\"ground\",\"opacity\":1,\"type\":\"tilelayer\",\"visible\":true,\"x\":0,\"y\":0}],\"tilesets\":[]}"
          map :@document.map\cute_tiled\cute_tiled_map_t document.map\cute_tiled\cute_tiled_load_map_from_memory(@json[0] Standard\strlen(@json[0]) 0)
          Standard\assert(map != 0 && map\width = 2 && map\height = 1)
          Standard\assert(map\tilewidth = 16 && map\tileheight = 16)
          Standard\assert(map\layers != 0 && map\layers\data_count = 2)
          Standard\assert(map\layers\data[0] = 1 && map\layers\data[1] = 2)
          document.map\cute_tiled\cute_tiled_free_map(map)
          Standard\puts("Tiled: 2x1 cells, tile IDs 1 and 2")
          return: 0
  ```

  Получим размеры 2 × 1, размер тайла 16 × 16 и идентификаторы 1 и 2. После чтения карта освобождается одним вызовом.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tiled_map.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tiled_map.lm3&lang=ru&ref=main#line-1)

- [`document.map\cute_tiled_reverse_layers`](../../docs/core_catalog/bindings/document.lm2#L66118)

  Меняет порядок слоев на обратный, поэтому они отображаются в порядке, обратном тому, который отображается в редакторе плиток.

  **Форма вызова [`cute_tiled_reverse_layers`](../../docs/core_catalog/bindings/document.lm2#L66118):**

  ```lm2
  document.map\cute_tiled\cute_tiled_reverse_layers(input_map)
  ```

  **Реализация в заголовке:** [cute_tiled.h:3067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3067) · [LMX adapter: document.lm2:66105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66105)

  Источник: [cute_tiled.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-157) · [LMX adapter: document.lm2:66105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66105) · [cute_tiled.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-160) · [LMX adapter: document.lm2:66105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66105)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_62d9235ce830da8d).

  <a id="reading-method-capi_62d9235ce830da8d"></a>

  [По теме: Как tile map строит игровой мир из cells, layers и объектов](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru)

- [`document.map\cute_tiled_unset_flags`](../../docs/core_catalog/bindings/document.lm2#L66029)

  Помощник для обработки данных фрагмента в /ref `cute_tiled_layer_t` `data`. Снимает все flag переворачивания изображения в старшем bit /p `tile_data_gid`.

  **Пример LMX:**

  ```lm2
  document.map\cute_tiled\cute_tiled_unset_flags(1073741831)
  ```

  Ожидаемый результат — `7`.

  **Форма вызова [`cute_tiled_unset_flags`](../../docs/core_catalog/bindings/document.lm2#L66029):**

  ```lm2
  document.map\cute_tiled\cute_tiled_unset_flags(input_tile_data_gid)
  ```

  **Реализация в заголовке:** [cute_tiled.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-318) · [LMX adapter: document.lm2:66022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66022)

  Источник: [cute_tiled.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-314) · [LMX adapter: document.lm2:66022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66022) · [cute_tiled.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-318) · [LMX adapter: document.lm2:66022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66022)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_1ff8f679298e1845).

  <a id="reading-method-capi_1ff8f679298e1845"></a>

  [По теме: Как tile map строит игровой мир из cells, layers и объектов](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru)

<a id="example-capi_1ff8f679298e1845"></a>
### Пример на LMX · `cute_tiled_unset_flags`

Код плитки карты `0x40000007` объединяет номер 7 с признаком вертикального отражения. Для поиска изображения нужны только биты номера.

```lm2
TileNumber:
    return: int
    run:
        encodedTile :int 0x40000007
        return: document.map\cute_tiled\cute_tiled_unset_flags(encodedTile)
```

После удаления флагов получаем 7. Признак отражения можно прочитать из исходного кода перед отрисовкой.

[`cute_tiled_unset_flags`](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_1ff8f679298e1845) · [Исходные данные](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lm2#L42) · [Проверка вызова](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lm2#L54)

**Практические примеры**

- [Прочитать клеточный слой карты Tiled](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#scenario-more_systems_tiled_map)
