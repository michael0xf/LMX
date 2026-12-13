# Картографические данные

Картографические данные — библиотека cute_tiled.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\map`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_tiled | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L66664) | Чтение карт и наборов тайлов Tiled, просмотр слоёв, объектов и идентификаторов тайлов. |

<a id="purpose-parsing"></a>
## Чтение картографических данных

Tiled-карта содержит слои, объекты и наборы тайлов. Загрузка создаёт объект карты; в GID тайла отдельные биты задают отражение, поэтому флаги отделяют от собственно номера тайла.

| Аргументы | Назначение и использование |
| --- | --- |
| `mem_ctx`, `path`, `memory`, `size_in_bytes`, `map`, `tileset` | Файл или JSON в памяти с длиной в байтах; map/tileset выбирают загруженный объект, mem_ctx передаётся аллокаторам. |
| `tile_data_gid`, `flip_horizontal`, `flip_vertical`, `flip_diagonal` | GID тайла с битами отражения. Выходные flip_* получают отдельные флаги; unset_flags возвращает номер тайла без этих битов. |

- [`document\map\cute_tiled_free_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L66796)

  Освободите всю динамическую memory, связанную с этим внешним набором плиток.

  **Форма вызова [`cute_tiled_free_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L66796):**

  ```lm2
  document\map\cute_tiled\cute_tiled_free_external_tileset(input_tileset)
  ```

  **Реализация в заголовке:** [cute_tiled.h:3173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3173) · [Адаптер LMX: document.lm2:66790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66790)

  Источник: [cute_tiled.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:66790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66790) · [cute_tiled.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:66790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66790)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_e09e1a54bf4a5f1f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_free_map`](../../docs/core_catalog/bindings/document.lm2#L66778)

  Освободите всю динамическую memory, связанную с этой картой.

  **Форма вызова [`cute_tiled_free_map`](../../docs/core_catalog/bindings/document.lm2#L66778):**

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

  **Реализация в заголовке:** [cute_tiled.h:3140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3140) · [Адаптер LMX: document.lm2:66772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66772)

  Источник: [cute_tiled.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-162) · [Адаптер LMX: document.lm2:66772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66772) · [cute_tiled.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:66772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66772)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_b46b2bb3d9a209b6).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_get_flags`](../../docs/core_catalog/bindings/document.lm2#L66767)

  Помощник для обработки данных тайла в /ref `cute_tiled_layer_t` `data`. flag хранятся в array GID `data` для переворачивания изображения. Получает все три type flag.

  **Форма вызова [`cute_tiled_get_flags`](../../docs/core_catalog/bindings/document.lm2#L66767):**

  ```lm2
  document\map\cute_tiled\cute_tiled_get_flags(input_tile_data_gid input_flip_horizontal input_flip_vertical input_flip_diagonal)
  ```

  **Реализация в заголовке:** [cute_tiled.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-328) · [Адаптер LMX: document.lm2:66755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66755)

  Источник: [cute_tiled.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-324) · [Адаптер LMX: document.lm2:66755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66755) · [cute_tiled.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-328) · [Адаптер LMX: document.lm2:66755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66755)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_0a9c35c8175b407f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_load_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L66721)

  Загрузите внешний набор тайлов с диска, помещенный в выделенную heap memory. `mem_ctx` может быть NULL. Он используется для пользовательских распределений.

  **Форма вызова [`cute_tiled_load_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L66721):**

  ```lm2
  document\map\cute_tiled\cute_tiled_load_external_tileset(input_path input_mem_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что эта function *совершенно необязательна* и полезна только в том случае, если вы хотите намеренно загружать наборы тайлов извне с вашей карты. Если да, рассмотрите возможность определения `CUTE_TILED_NO_EXTERNAL_TILESET_WARNING`, чтобы отключить предупреждения об отсутствии встроенных наборов плиток.

  </details>

  **Реализация в заголовке:** [cute_tiled.h:3146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3146) · [Адаптер LMX: document.lm2:66712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66712)

  Источник: [cute_tiled.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:66712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66712) · [cute_tiled.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:66712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66712)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_bacd8d415d2c5c6e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_load_external_tileset_from_memory`](../../docs/core_catalog/bindings/document.lm2#L66750)

  Загрузите внешний набор тайлов из memory. `mem_ctx` может быть NULL. Он используется для пользовательских распределений.

  **Форма вызова [`cute_tiled_load_external_tileset_from_memory`](../../docs/core_catalog/bindings/document.lm2#L66750):**

  ```lm2
  document\map\cute_tiled\cute_tiled_load_external_tileset_from_memory(input_memory input_size_in_bytes input_mem_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что эта function *совершенно необязательна* и полезна только в том случае, если вы хотите намеренно загружать наборы тайлов извне с вашей карты. Если да, рассмотрите возможность определения `CUTE_TILED_NO_EXTERNAL_TILESET_WARNING`, чтобы отключить предупреждения об отсутствии встроенных наборов плиток.

  </details>

  **Реализация в заголовке:** [cute_tiled.h:3163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3163) · [Адаптер LMX: document.lm2:66740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66740)

  Источник: [cute_tiled.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-177) · [Адаптер LMX: document.lm2:66740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66740) · [cute_tiled.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-184) · [Адаптер LMX: document.lm2:66740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66740)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_f7d52b32b7b8e664).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_load_map_from_file`](../../docs/core_catalog/bindings/document.lm2#L66708)

  Загрузите карту с диска, помещенную в выделенную heap memory. `mem_ctx` может быть NULL. Он используется для пользовательских распределений.

  **Форма вызова [`cute_tiled_load_map_from_file`](../../docs/core_catalog/bindings/document.lm2#L66708):**

  ```lm2
  document\map\cute_tiled\cute_tiled_load_map_from_file(input_path input_mem_ctx)
  ```

  **Реализация в заголовке:** [cute_tiled.h:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-1445) · [Адаптер LMX: document.lm2:66699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66699)

  Источник: [cute_tiled.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:66699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66699) · [cute_tiled.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:66699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66699)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_30a34d217c53af01).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_load_map_from_memory`](../../docs/core_catalog/bindings/document.lm2#L66736)

  Загрузите карту из memory. `mem_ctx` может быть NULL. Он используется для пользовательских распределений.

  **Форма вызова [`cute_tiled_load_map_from_memory`](../../docs/core_catalog/bindings/document.lm2#L66736):**

  ```lm2
  document\map\cute_tiled\cute_tiled_load_map_from_memory(input_memory input_size_in_bytes input_mem_ctx)
  ```

  **Реализация в заголовке:** [cute_tiled.h:3091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3091) · [Адаптер LMX: document.lm2:66726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66726)

  Источник: [cute_tiled.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:66726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66726) · [cute_tiled.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-155) · [Адаптер LMX: document.lm2:66726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66726)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_597aeaa91faaf2d4).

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
          []char: json := "{\"height\":1,\"width\":2,\"infinite\":false,\"orientation\":\"orthogonal\",\"tileheight\":16,\"tilewidth\":16,\"type\":\"map\",\"layers\":[{\"data\":[1,2],\"height\":1,\"width\":2,\"name\":\"ground\",\"opacity\":1,\"type\":\"tilelayer\",\"visible\":true,\"x\":0,\"y\":0}],\"tilesets\":[]}"
          @document\map\cute_tiled\cute_tiled_map_t: map := document\map\cute_tiled\cute_tiled_load_map_from_memory(@json[0] Standard\strlen(@json[0]) 0)
          Standard\assert(map != 0 && map\width = 2 && map\height = 1)
          Standard\assert(map\tilewidth = 16 && map\tileheight = 16)
          Standard\assert(map\layers != 0 && map\layers\data_count = 2)
          Standard\assert(map\layers\data[0] = 1 && map\layers\data[1] = 2)
          document\map\cute_tiled\cute_tiled_free_map(map)
          Standard\puts("Tiled: 2x1 cells, tile IDs 1 and 2")
          return: 0
  ```

  Получим размеры 2 × 1, размер тайла 16 × 16 и идентификаторы 1 и 2. После чтения карта освобождается одним вызовом.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tiled_map.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tiled_map.lm3&lang=ru&ref=main#line-1)

- [`document\map\cute_tiled_reverse_layers`](../../docs/core_catalog/bindings/document.lm2#L66785)

  Меняет порядок слоев на обратный, поэтому они отображаются в порядке, обратном тому, который отображается в редакторе плиток.

  **Форма вызова [`cute_tiled_reverse_layers`](../../docs/core_catalog/bindings/document.lm2#L66785):**

  ```lm2
  document\map\cute_tiled\cute_tiled_reverse_layers(input_map)
  ```

  **Реализация в заголовке:** [cute_tiled.h:3067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-3067) · [Адаптер LMX: document.lm2:66772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66772)

  Источник: [cute_tiled.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-157) · [Адаптер LMX: document.lm2:66772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66772) · [cute_tiled.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:66772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66772)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_62d9235ce830da8d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_unset_flags`](../../docs/core_catalog/bindings/document.lm2#L66694)

  Помощник для обработки данных фрагмента в /ref `cute_tiled_layer_t` `data`. Снимает все flag переворачивания изображения в старшем bit /p `tile_data_gid`.

  **Пример LMX:**

  ```lm2
  document\map\cute_tiled\cute_tiled_unset_flags(1073741831)
  ```

  Ожидаемый результат — `7`.

  **Форма вызова [`cute_tiled_unset_flags`](../../docs/core_catalog/bindings/document.lm2#L66694):**

  ```lm2
  document\map\cute_tiled\cute_tiled_unset_flags(input_tile_data_gid)
  ```

  **Реализация в заголовке:** [cute_tiled.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:66687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66687)

  Источник: [cute_tiled.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:66687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66687) · [cute_tiled.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:66687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66687)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_1ff8f679298e1845).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0) · [Репозиторий: cute_tiled](https://github.com/RandyGaul/cute_headers)

<a id="example-capi_1ff8f679298e1845"></a>
### Пример на LMX · `cute_tiled_unset_flags`

Код плитки карты `0x40000007` объединяет номер 7 с признаком вертикального отражения. Для поиска изображения нужны только биты номера.

```lm2
TileNumber:
    return: int
    run:
        int: encodedTile := 0x40000007
        return: document\map\cute_tiled\cute_tiled_unset_flags(encodedTile)
```

После удаления флагов получаем 7. Признак отражения можно прочитать из исходного кода перед отрисовкой.

[`cute_tiled_unset_flags`](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#method-capi_1ff8f679298e1845) · [Исходные данные](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lm2#L42) · [Проверка вызова](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lm2#L54)

**Практические примеры**

- [Прочитать клеточный слой карты Tiled](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#scenario-more_systems_tiled_map)
