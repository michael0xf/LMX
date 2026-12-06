# Картографические данные

Картографические данные — библиотека cute_tiled.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\map`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_tiled | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L60727) | Чтение карт и наборов тайлов Tiled, просмотр слоёв, объектов и идентификаторов тайлов. |

<a id="purpose-parsing"></a>
## Чтение картографических данных

Tiled-карта содержит слои, объекты и наборы тайлов. Загрузка создаёт объект карты; в GID тайла отдельные биты задают отражение, поэтому флаги отделяют от собственно номера тайла.

| Аргументы | Назначение и использование |
| --- | --- |
| `mem_ctx`, `path`, `memory`, `size_in_bytes`, `map`, `tileset` | Файл или JSON в памяти с длиной в байтах; map/tileset выбирают загруженный объект, mem_ctx передаётся аллокаторам. |
| `tile_data_gid`, `flip_horizontal`, `flip_vertical`, `flip_diagonal` | GID тайла с битами отражения. Выходные flip_* получают отдельные флаги; unset_flags возвращает номер тайла без этих битов. |

- [`document\map\cute_tiled_free_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L60836)

  Free all dynamic memory associated with this external tileset.

  **Форма вызова:**

  ```lm2
  document\map\cute_tiled\cute_tiled_free_external_tileset(tileset := input_tileset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_tiled.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L186) · [cute_tiled.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_e09e1a54bf4a5f1f).

- [`document\map\cute_tiled_free_map`](../../docs/core_catalog/bindings/document.lm2#L60820)

  Free all dynamic memory associated with this map.

  **Форма вызова:**

  ```lm2
  document\map\cute_tiled\cute_tiled_free_map(map := input_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_tiled.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L162) · [cute_tiled.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_b46b2bb3d9a209b6).

- [`document\map\cute_tiled_get_flags`](../../docs/core_catalog/bindings/document.lm2#L60810)

  Helper for processing tile data in /ref `cute_tiled_layer_t` `data`. Flags are stored in the GID array `data` for flipping the image. Retrieves all three flag types.

  **Форма вызова:**

  ```lm2
  document\map\cute_tiled\cute_tiled_get_flags(tile_data_gid := input_tile_data_gid; flip_horizontal := input_flip_horizontal; flip_vertical := input_flip_vertical; flip_diagonal := input_flip_diagonal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_tiled.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L324) · [cute_tiled.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_0a9c35c8175b407f).

- [`document\map\cute_tiled_load_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L60764)

  Load an external tileset from disk, placed into heap allocated memory. `mem_ctx` can be NULL. It is used for custom allocations.

  **Форма вызова:**

  ```lm2
  document\map\cute_tiled\cute_tiled_load_external_tileset(path := input_path; mem_ctx := input_mem_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_tiled.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L167) · [cute_tiled.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_bacd8d415d2c5c6e).

- [`document\map\cute_tiled_load_external_tileset_from_memory`](../../docs/core_catalog/bindings/document.lm2#L60793)

  Load an external tileset from memory. `mem_ctx` can be NULL. It is used for custom allocations.

  **Форма вызова:**

  ```lm2
  document\map\cute_tiled\cute_tiled_load_external_tileset_from_memory(memory := input_memory; size_in_bytes := input_size_in_bytes; mem_ctx := input_mem_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_tiled.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L177) · [cute_tiled.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_f7d52b32b7b8e664).

- [`document\map\cute_tiled_load_map_from_file`](../../docs/core_catalog/bindings/document.lm2#L60751)

  Load a map from disk, placed into heap allocated memory. `mem_ctx` can be NULL. It is used for custom allocations.

  **Форма вызова:**

  ```lm2
  document\map\cute_tiled\cute_tiled_load_map_from_file(path := input_path; mem_ctx := input_mem_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_tiled.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L146) · [cute_tiled.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_30a34d217c53af01).

- [`document\map\cute_tiled_load_map_from_memory`](../../docs/core_catalog/bindings/document.lm2#L60779)

  Load a map from memory. `mem_ctx` can be NULL. It is used for custom allocations.

  **Форма вызова:**

  ```lm2
  document\map\cute_tiled\cute_tiled_load_map_from_memory(memory := input_memory; size_in_bytes := input_size_in_bytes; mem_ctx := input_mem_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_tiled.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L152) · [cute_tiled.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_597aeaa91faaf2d4).

- [`document\map\cute_tiled_reverse_layers`](../../docs/core_catalog/bindings/document.lm2#L60826)

  Reverses the layers order, so they appear in reverse-order from what is shown in the Tiled editor.

  **Форма вызова:**

  ```lm2
  document\map\cute_tiled\cute_tiled_reverse_layers(map := input_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_tiled.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L157) · [cute_tiled.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_62d9235ce830da8d).

- [`document\map\cute_tiled_unset_flags`](../../docs/core_catalog/bindings/document.lm2#L60737)

  Helper for processing tile data in /ref `cute_tiled_layer_t` `data`. Unsets all of the image flipping flags in the higher bit of /p `tile_data_gid`.

  **Пример LMX:**

  ```lm2
  document\map\cute_tiled\cute_tiled_unset_flags(1073741831)
  ```

  Source-grounded example from the component help. Expected result: 7. Execution: NOT_RUN.

  Источник: [cute_tiled.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L314) · [cute_tiled.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_1ff8f679298e1845).

<a id="example-capi_1ff8f679298e1845"></a>
### Пример: `document\map\cute_tiled_unset_flags`

Удаление бита вертикального отражения из GID тайла 0x40000007.

```lm2
Examples:
    usage:
        int: tile_data_gid 1073741831
        return: int
        run:
            return: document\map\cute_tiled_unset_flags(tile_data_gid := tile_data_gid)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_bundles_extra_cute_tiled\Examples\usage\run()
```

Проверка ожидает нативный результат: `7`.

[Пример LMX](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lm2#L41) · [Проверка LMX](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lm2#L53)

Статус исполнения проверок: `NOT_RUN`.

В исходниках проверок заданы следующие варианты:

| Аргументы | Результат |
| --- | --- |
| `tile_data_gid := 1073741831` | `7` |
| `tile_data_gid := 7` | `7` |
