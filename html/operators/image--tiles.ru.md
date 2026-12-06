# Плитки, воксели и связность

Плитки, воксели и связность — библиотеки cute_png и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L67935) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L1977) | Работа с PNG и распаковка DEFLATE. |

<a id="purpose-tiles"></a>
## Плитки, воксели и связность

Плиточная карта собирается из повторяемых фрагментов, атлас размещает фрагменты в одном изображении, а воксельная сетка хранит объём. Проверка связности отвечает на отдельный вопрос: соединены ли две клетки допустимым путём.

<a id="family-tiles-atlas"></a>
### Построение атласа

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `atlasWidth`, `atlasHeight` | Ширина и высота создаваемого атласа в пикселях. |
| `pngs`, `png_count` | Массив исходных изображений и число изображений. |
| `imgs_out` | Выходной массив описаний размещённых изображений; подготовьте запись на каждый вход. |

- [`image\cp_make_atlas`](../../docs/core_catalog/bindings/image.lm2#L2117)

  Constructs an atlas image in-memory. The atlas pixels are stored in the returned image. free the pixels when done with them. The user must provide an array of cp_atlas_image_t for the `imgs` param. `imgs` holds information about uv coordinates for an associated image in the `pngs` array. Output image has NULL pixels buffer in the event of errors.

  **Форма вызова:**

  ```lm2
  image\cute_png\cp_make_atlas(atlasWidth := input_atlasWidth; atlasHeight := input_atlasHeight; pngs := input_pngs; png_count := input_png_count; imgs_out := input_imgs_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_png.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L157) · [cute_png.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_51dcaf983d581812).

<a id="family-tiles-connect"></a>
### Связность клеток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `g`, `map`, `w`, `h` | Сетка связности, исходная карта и её размеры. |
| `x`, `y`, `x1`, `y1`, `x2`, `y2` | Координаты клетки или двух проверяемых клеток. |
| `solid` | Признак занятой клетки при обновлении карты. |

- [`image\stbcc_get_unique_id`](../../docs/core_catalog/bindings/image.lm2#L69344)

  get a unique id for the connected component this is in; it's not necessarily small, you'll need a hash table or something to remap it (or just use

  **Форма вызова:**

  ```lm2
  image\stb\stbcc_get_unique_id(g := input_g; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_connected_components.h:133](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L133) · [stb_connected_components.h:135](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9c40e5826bd2e1d6).

- [`image\stbcc_grid_sizeof`](../../docs/core_catalog/bindings/image.lm2#L70268)

  ///////////////////////////////////////////////////////////////////////////////////////

  **Форма вызова:**

  ```lm2
  image\stb\stbcc_grid_sizeof()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [stb_connected_components.h:95](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L95) · [stb_connected_components.h:101](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f4f68748e9e2c5b4).

- [`image\stbcc_init_grid`](../../docs/core_catalog/bindings/image.lm2#L69314)

  initialize the grid, value of map[] is 0 = traversable, non-0 is solid

  **Форма вызова:**

  ```lm2
  image\stb\stbcc_init_grid(g := input_g; map := input_map; w := input_w; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_connected_components.h:103](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L103) · [stb_connected_components.h:104](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_467a2d02c0bdd49f).

- [`image\stbcc_query_grid_node_connection`](../../docs/core_catalog/bindings/image.lm2#L69379)

  query if two grid squares are reachable from each other

  **Форма вызова:**

  ```lm2
  image\stb\stbcc_query_grid_node_connection(g := input_g; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_connected_components.h:116](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L116) · [stb_connected_components.h:117](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_10bfab31d13a94a6).

- [`image\stbcc_update_batch_begin`](../../docs/core_catalog/bindings/image.lm2#L70365)

  ///////////////////////////////////////////////////////////////////////////////////////

  **Форма вызова:**

  ```lm2
  image\stb\stbcc_update_batch_begin(g := input_g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_connected_components.h:120](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L120) · [stb_connected_components.h:127](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_487151b028e10e0b).

- [`image\stbcc_update_batch_end`](../../docs/core_catalog/bindings/image.lm2#L70370)

  **Форма вызова:**

  ```lm2
  image\stb\stbcc_update_batch_end(g := input_g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_connected_components.h:128](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_bec6d8d551a229a3).

- [`image\stbcc_update_grid`](../../docs/core_catalog/bindings/image.lm2#L69360)

  ///////////////////////////////////////////////////////////////////////////////////////

  **Форма вызова:**

  ```lm2
  image\stb\stbcc_update_grid(g := input_g; x := input_x; y := input_y; solid := input_solid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_connected_components.h:107](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L107) · [stb_connected_components.h:114](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_becf28a738447ad2).

- [`image\stbcc_query_grid_open`](../../docs/core_catalog/bindings/image.lm2#L69329)

  query the grid data structure for whether a given square is open or not

  **Форма вызова:**

  ```lm2
  image\stb\stbcc_query_grid_open(g := input_g; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_connected_components.h:130](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L130) · [stb_connected_components.h:131](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f782f266dbbe23e2).

<a id="family-tiles-tiles"></a>
### Создание и использование плиток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c`, `ts` | Настройки генерации и набор плиток. |
| `data`, `pixels`, `w`, `h`, `stride_in_bytes` | Пиксельные данные, размеры изображения и шаг строки в байтах. |
| `weighting` | Весовые коэффициенты выбора вариантов плиток. |

- [`image\stbhw_build_tileset_from_image`](../../docs/core_catalog/bindings/image.lm2#L69433)

  build a tileset from an image that conforms to a template created by this library. (you allocate storage for stbhw_tileset and function fills it out; memory for individual tiles are malloc()ed). returns non-zero on success, 0 on error

  **Форма вызова:**

  ```lm2
  image\stb\stbhw_build_tileset_from_image(ts := input_ts; pixels := input_pixels; stride_in_bytes := input_stride_in_bytes; w := input_w; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_herringbone_wang_tile.h:179](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L179) · [stb_herringbone_wang_tile.h:183](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1a428404bb9918e3).

- [`image\stbhw_free_tileset`](../../docs/core_catalog/bindings/image.lm2#L70380)

  free a tileset built by stbhw_build_tileset_from_image

  **Форма вызова:**

  ```lm2
  image\stb\stbhw_free_tileset(ts := input_ts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_herringbone_wang_tile.h:186](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L186) · [stb_herringbone_wang_tile.h:187](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_88cde5c564e536f0).

- [`image\stbhw_generate_image`](../../docs/core_catalog/bindings/image.lm2#L69456)

  generate a map that is w * h pixels (3-bytes each) returns non-zero on success, 0 on error not thread-safe (uses a global data structure to avoid memory management) weighting should be NULL, as non-NULL weighting is currently untested

  **Форма вызова:**

  ```lm2
  image\stb\stbhw_generate_image(ts := input_ts; weighting := input_weighting; pixels := input_pixels; stride_in_bytes := input_stride_in_bytes; w := input_w; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_herringbone_wang_tile.h:189](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L189) · [stb_herringbone_wang_tile.h:193](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8db19f06df79f425).

- [`image\stbhw_get_last_error`](../../docs/core_catalog/bindings/image.lm2#L70254)

  returns description of last error produced by any function (not thread-safe)

  **Форма вызова:**

  ```lm2
  image\stb\stbhw_get_last_error()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [stb_herringbone_wang_tile.h:176](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L176) · [stb_herringbone_wang_tile.h:177](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_cacd7946fdd106cd).

- [`image\stbhw_get_template_size`](../../docs/core_catalog/bindings/image.lm2#L69412)

  computes the size needed for the template image

  **Форма вызова:**

  ```lm2
  image\stb\stbhw_get_template_size(c := input_c; w := input_w; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_herringbone_wang_tile.h:247](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L247) · [stb_herringbone_wang_tile.h:248](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0853a51ca9ccf512).

- [`image\stbhw_make_template`](../../docs/core_catalog/bindings/image.lm2#L69398)

  generates a template image, assuming data is 3*w*h bytes long, RGB format

  **Форма вызова:**

  ```lm2
  image\stb\stbhw_make_template(c := input_c; data := input_data; w := input_w; h := input_h; stride_in_bytes := input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_herringbone_wang_tile.h:250](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L250) · [stb_herringbone_wang_tile.h:251](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_d6e525df10f9f125).

<a id="family-tiles-voxel"></a>
### Воксельные блоки и mesh

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `info`, `uniform` | uniform выбирает параметр shader, info получает сведения для его установки. |
| `mm`, `mesh` | Построитель mesh и номер извлекаемого mesh. |
| `x`, `y`, `z`, `x0`, `y0`, `z0`, `x1`, `y1`, `z1` | Координаты и границы обрабатываемого воксельного блока. |
| `buffer`, `len`, `slot` | Выходной буфер mesh, его размер и номер подключаемого буфера. |
| `x_stride_in_elements`, `y_stride_in_elements` | Шаги входной сетки по осям в элементах. |
| `transform` | Выходное преобразование mesh и описание требуемого uniform. |

- [`image\stbvox_get_buffer_count`](../../docs/core_catalog/bindings/image.lm2#L70409)

  Call this to set the buffer into which stbvox will write the mesh it creates. It can build more than one mesh in parallel (distinguished by the 'mesh' parameter), and each mesh can be made up of more than one buffer (distinguished by the 'slot' parameter).

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_get_buffer_count(mm := input_mm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_voxel_render.h:364](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L364) · [stb_voxel_render.h:388](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c23a3aa620f90f15).

- [`image\stbvox_get_buffer_size_per_quad`](../../docs/core_catalog/bindings/image.lm2#L70037)

  Returns the number of buffers needed per mesh as described above.

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_get_buffer_size_per_quad(mm := input_mm; slot := input_slot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_voxel_render.h:389](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L389) · [stb_voxel_render.h:391](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_cad5b81aac518059).

- [`image\stbvox_get_fragment_shader`](../../docs/core_catalog/bindings/image.lm2#L70231)

  Returns the (currently GLSL-only) vertex shader.

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_get_fragment_shader()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [stb_voxel_render.h:517](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L517) · [stb_voxel_render.h:519](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L519)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9323da8a4d91dc5f).

- [`image\stbvox_get_input_description`](../../docs/core_catalog/bindings/image.lm2#L70428)

  Selects which mesh the mesher will output to (see previous function) if the input doesn't specify a per-voxel selector. (I doubt this is useful, but it's here just in case.)

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_get_input_description(mm := input_mm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_voxel_render.h:398](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L398) · [stb_voxel_render.h:402](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L402)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_47a5add2bf4f4318).

- [`image\stbvox_get_quad_count`](../../docs/core_catalog/bindings/image.lm2#L70011)

  Call this function to create mesh data for the currently configured set of input data. This appends to the currently configured mesh output buffer. Returns 1 on success. If there is not enough room in the buffer, it outputs as much as it can, and returns 0; you need to switch output buffers (either by calling stbvox_set_buffer to set new buffers, or by copying the data out and calling stbvox_reset_buffers), and then call this function again without changing any of the input parameters.

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_get_quad_count(mm := input_mm; mesh := input_mesh)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_voxel_render.h:447](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L447) · [stb_voxel_render.h:464](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L464)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_894c56fd76f583d9).

- [`image\stbvox_get_transform`](../../docs/core_catalog/bindings/image.lm2#L69995)

  Returns the bounds for the mesh in global coordinates. Use this for e.g. frustum culling the mesh. @BUG: this just uses the values from stbvox_set_input_range(), so if you build by appending multiple values, this will be wrong, and you need to set stbvox_set_input_range() to the full size. Someday this will switch to tracking the actual bounds of the *mesh*, though.

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_get_transform(mm := input_mm; transform := input_transform)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_voxel_render.h:485](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L485) · [stb_voxel_render.h:492](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_33173954bd4faaad).

- [`image\stbvox_get_uniform_info`](../../docs/core_catalog/bindings/image.lm2#L70129)

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_get_uniform_info(info := input_info; uniform := input_uniform)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_voxel_render.h:532](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4e6ed1e86da81520).

- [`image\stbvox_get_vertex_shader`](../../docs/core_catalog/bindings/image.lm2#L70245)

  Call this function if you're done with the current output buffer but want to reuse it (e.g. you're done appending with stbvox_make_mesh and you've copied the data out to your graphics API so can reuse the buffer).

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_get_vertex_shader()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [stb_voxel_render.h:506](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L506) · [stb_voxel_render.h:516](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L516)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f74867018c1588ee).

- [`image\stbvox_init_mesh_maker`](../../docs/core_catalog/bindings/image.lm2#L70438)

  ///////////////////////////////////////////////////////////////////////////

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_init_mesh_maker(mm := input_mm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_voxel_render.h:247](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L247) · [stb_voxel_render.h:358](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_96928e739589ca31).

- [`image\stbvox_make_mesh`](../../docs/core_catalog/bindings/image.lm2#L70417)

  This sets the range of values in the 3D array for the voxels that the mesh generator will convert. The lower values are inclusive, the higher values are exclusive, so (0,0,0) to (16,16,16) generates mesh data associated with voxels up to (15,15,15) but no higher.

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_make_mesh(mm := input_mm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_voxel_render.h:416](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L416) · [stb_voxel_render.h:446](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L446)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_48c07bffc0480c33).

- [`image\stbvox_reset_buffers`](../../docs/core_catalog/bindings/image.lm2#L70447)

  Returns the 'transform' data for the shader uniforms. It is your job to set this to the shader before drawing the mesh. It is the only uniform that needs to change per-mesh. Note that it is not a 3x3 matrix, but rather a scale to decode fixed point numbers as floats, a translate from relative to global space, and a special translation for texture coordinate generation that avoids floating-point precision issues. @TODO: currently we add the global translation to the vertex, than multiply by modelview, but this means if camera location and vertex are far from the origin, we lose precision. Need to make a special modelview with the translation (or some of it) factored out to avoid this.

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_reset_buffers(mm := input_mm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_voxel_render.h:493](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L493) · [stb_voxel_render.h:505](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L505)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_352cb68408eab05c).

- [`image\stbvox_set_buffer`](../../docs/core_catalog/bindings/image.lm2#L70117)

  Call this function to initialize a mesh-maker context structure used to build meshes. You should have one context per thread that's building meshes.

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_set_buffer(mm := input_mm; mesh := input_mesh; slot := input_slot; buffer := input_buffer; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_voxel_render.h:359](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L359) · [stb_voxel_render.h:363](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1ff5891f545ded51).

- [`image\stbvox_set_default_mesh`](../../docs/core_catalog/bindings/image.lm2#L70025)

  Returns how much of a given buffer will get used per quad. This allows you to choose correct relative sizes for each buffer, although the values are fixed based on the configuration you've selected at compile time, and the details are described in stbvox_set_buffer.

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_set_default_mesh(mm := input_mm; mesh := input_mesh)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_voxel_render.h:392](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L392) · [stb_voxel_render.h:397](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e807f3f0c7e7629b).

- [`image\stbvox_set_input_range`](../../docs/core_catalog/bindings/image.lm2#L70097)

  This sets the stride between successive elements of the 3D arrays in the stbvox_input_description. Z values are always stored consecutively. (The preferred coordinate system for stbvox is X right, Y forwards, Z up.)

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_set_input_range(mm := input_mm; x0 := input_x0; y0 := input_y0; z0 := input_z0; x1 := input_x1; y1 := input_y1; z1 := input_z1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_voxel_render.h:411](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L411) · [stb_voxel_render.h:415](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8bb6498540afc200).

- [`image\stbvox_set_input_stride`](../../docs/core_catalog/bindings/image.lm2#L70054)

  This function call returns a pointer to the stbvox_input_description part of stbvox_mesh_maker (which you should otherwise treat as opaque). You zero this structure, then fill out the relevant pointers to the data describing your voxel object/world.

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_set_input_stride(mm := input_mm; x_stride_in_elements := input_x_stride_in_elements; y_stride_in_elements := input_y_stride_in_elements)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_voxel_render.h:403](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L403) · [stb_voxel_render.h:410](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_5f1ff31e3abe52cd).

- [`image\stbvox_set_mesh_coordinates`](../../docs/core_catalog/bindings/image.lm2#L70073)

  Returns the number of quads in the mesh currently generated by mm. This is the sum of all consecutive stbvox_make_mesh runs appending to the same buffer. 'mesh' distinguishes between the multiple user meshes available via 'selector' or stbvox_set_default_mesh.

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_set_mesh_coordinates(mm := input_mm; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_voxel_render.h:465](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L465) · [stb_voxel_render.h:480](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_7a680001d3816fa5).

<a id="family-tiles-editor"></a>
### Редактирование карты плиток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tm`, `map_x`, `map_y`, `map_layers`, `max_x`, `max_y`, `max_tiles` | Карта редактора, её размеры, слои и ёмкость набора плиток. |
| `x`, `y`, `destx`, `desty`, `tile`, `id`, `layer`, `layermask`, `n`, `category`, `layername`, `val` | Координаты клетки, плитка, слой и изменяемое свойство. |
| `sdl_event`, `act`, `down`, `left`, `right`, `shifted`, `scrollkey`, `vscroll` | Входное событие, действие редактора и состояние клавиш/кнопок. |
| `x0`, `y0`, `x1`, `y1`, `xoffset`, `yoffset`, `xscale`, `yscale`, `spacing_x`, `spacing_y`, `palette_spacing_x`, `palette_spacing_y` | Область вывода, смещения, масштаб и расстояния между плитками карты и палитры. |
| `time_in_seconds_since_last_frame` | Время после предыдущего кадра в секундах. |

- [`image\stbte_action`](../../docs/core_catalog/bindings/image.lm2#L69686)

  **Форма вызова:**

  ```lm2
  image\stb\stbte_action(tm := input_tm; act := input_act)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:438](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_715d3351c35f2904).

- [`image\stbte_clear_map`](../../docs/core_catalog/bindings/image.lm2#L70390)

  set the dimensions of the level, overrides previous stbte_create_map() values or anything the user has changed

  **Форма вызова:**

  ```lm2
  image\stb\stbte_clear_map(tm := input_tm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:467](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L467) · [stb_tilemap_editor.h:470](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_dabac9fe3dccbdce).

- [`image\stbte_create_map`](../../docs/core_catalog/bindings/image.lm2#L68070)

  /////

  **Форма вызова:**

  ```lm2
  image\stb\stbte_create_map(map_x := input_map_x; map_y := input_map_y; map_layers := input_map_layers; spacing_x := input_spacing_x; spacing_y := input_spacing_y; max_tiles := input_max_tiles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:362](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L362) · [stb_tilemap_editor.h:367](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_511292a4e83e5d18).

- [`image\stbte_define_tile`](../../docs/core_catalog/bindings/image.lm2#L69725)

  create an editable tilemap map_x : dimensions of map horizontally (user can change this in editor), <= STBTE_MAX_TILEMAP_X map_y : dimensions of map vertically (user can change this in editor) <= STBTE_MAX_TILEMAP_Y map_layers : number of layers to use (fixed), <= STBTE_MAX_LAYERS spacing_x : initial horizontal distance between left edges of map tiles in stb_tilemap_editor pixels spacing_y : initial vertical distance between top edges of map tiles in stb_tilemap_editor pixels max_tiles : maximum number of tiles that can defined

  **Форма вызова:**

  ```lm2
  image\stb\stbte_define_tile(tm := input_tm; id := input_id; layermask := input_layermask; category := input_category)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:368](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L368) · [stb_tilemap_editor.h:378](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4fb3a4259d2c5406).

- [`image\stbte_draw`](../../docs/core_catalog/bindings/image.lm2#L70396)

  call this once to set the size; if you resize, call it again

  **Форма вызова:**

  ```lm2
  image\stb\stbte_draw(tm := input_tm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:388](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L388) · [stb_tilemap_editor.h:396](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L396)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_806236b1268dae8d).

- [`image\stbte_get_dimensions`](../../docs/core_catalog/bindings/image.lm2#L69965)

  /////////////

  **Форма вызова:**

  ```lm2
  image\stb\stbte_get_dimensions(tm := input_tm; max_x := input_max_x; max_y := input_max_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:440](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L440) · [stb_tilemap_editor.h:451](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a7605ed409c7cf0d).

- [`image\stbte_get_link`](../../docs/core_catalog/bindings/image.lm2#L69951)

  get the property array associated with the tile at x,y. this is an array of floats that is STBTE_MAX_PROPERTIES in length; you have to interpret the slots according to the semantics you've chosen

  **Форма вызова:**

  ```lm2
  image\stb\stbte_get_link(tm := input_tm; x := input_x; y := input_y; destx := input_destx; desty := input_desty)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:459](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L459) · [stb_tilemap_editor.h:463](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_af3317934b98a7f6).

- [`image\stbte_get_properties`](../../docs/core_catalog/bindings/image.lm2#L69807)

  returns an array of shorts that is 'map_layers' in length. each short is either one of the tile_id values from define_tile, or STBTE_EMPTY.

  **Форма вызова:**

  ```lm2
  image\stb\stbte_get_properties(tm := input_tm; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:455](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L455) · [stb_tilemap_editor.h:458](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L458)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4a0d48d8520c0ff9).

- [`image\stbte_get_tile`](../../docs/core_catalog/bindings/image.lm2#L69792)

  get the dimensions of the level, since the user can change them

  **Форма вызова:**

  ```lm2
  image\stb\stbte_get_tile(tm := input_tm; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:452](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L452) · [stb_tilemap_editor.h:454](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L454)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2c4cadb7c10b5f9c).

- [`image\stbte_mouse_button`](../../docs/core_catalog/bindings/image.lm2#L69932)

  **Форма вызова:**

  ```lm2
  image\stb\stbte_mouse_button(tm := input_tm; x := input_x; y := input_y; right := input_right; down := input_down; shifted := input_shifted; scrollkey := input_scrollkey)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:411](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_5fc3b37f804d5b6f).

- [`image\stbte_mouse_move`](../../docs/core_catalog/bindings/image.lm2#L69911)

  otherwise, hook these up explicitly:

  **Форма вызова:**

  ```lm2
  image\stb\stbte_mouse_move(tm := input_tm; x := input_x; y := input_y; shifted := input_shifted; scrollkey := input_scrollkey)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:409](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L409) · [stb_tilemap_editor.h:410](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4d8c6aeb7b46cccf).

- [`image\stbte_mouse_sdl`](../../docs/core_catalog/bindings/image.lm2#L69706)

  /////////

  **Форма вызова:**

  ```lm2
  image\stb\stbte_mouse_sdl(tm := input_tm; sdl_event := input_sdl_event; xscale := input_xscale; yscale := input_yscale; xoffset := input_xoffset; yoffset := input_yoffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:400](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L400) · [stb_tilemap_editor.h:407](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f6f9ee0790aaa186).

- [`image\stbte_mouse_wheel`](../../docs/core_catalog/bindings/image.lm2#L69822)

  **Форма вызова:**

  ```lm2
  image\stb\stbte_mouse_wheel(tm := input_tm; x := input_x; y := input_y; vscroll := input_vscroll)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:412](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6d06964fb6fff5d4).

- [`image\stbte_set_background_tile`](../../docs/core_catalog/bindings/image.lm2#L69737)

  set a link going from x,y to destx,desty. to force no link, use destx=desty=-1

  **Форма вызова:**

  ```lm2
  image\stb\stbte_set_background_tile(tm := input_tm; id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:481](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L481) · [stb_tilemap_editor.h:489](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9588c99fd0c14ae8).

- [`image\stbte_set_dimensions`](../../docs/core_catalog/bindings/image.lm2#L69778)

  returns an array of map_layers shorts. each short is either one of the tile_id values from define_tile, or STBTE_EMPTY

  **Форма вызова:**

  ```lm2
  image\stb\stbte_set_dimensions(tm := input_tm; max_x := input_max_x; max_y := input_max_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:1200](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L1200) · [stb_tilemap_editor.h:466](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ec07c5eec417aa7c).

- [`image\stbte_set_display`](../../docs/core_catalog/bindings/image.lm2#L68138)

  call this repeatedly for each tile to install the tile definitions into the editable tilemap tm : tilemap created by stbte_create_map id : unique identifier for each tile, 0 <= id < 32768 layermask : bitmask of which layers tile is allowed on: 1 = layer 0, 255 = layers 0..7 (note that onscreen, the editor numbers the layers from 1 not 0) layer 0 is the furthest back, layer 1 is just in front of layer 0, etc category : which category this tile is grouped in

  **Форма вызова:**

  ```lm2
  image\stb\stbte_set_display(x0 := input_x0; y0 := input_y0; x1 := input_x1; y1 := input_y1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:379](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L379) · [stb_tilemap_editor.h:387](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4df59943f9f126f7).

- [`image\stbte_set_layername`](../../docs/core_catalog/bindings/image.lm2#L69763)

  call this to set the spacing of map tiles and the spacing of palette tiles. if you rescale your display, call it again (e.g. you can implement map zooming yourself)

  **Форма вызова:**

  ```lm2
  image\stb\stbte_set_layername(tm := input_tm; layer := input_layer; layername := input_layername)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:498](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L498) · [stb_tilemap_editor.h:501](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_d7c89bc5cab91b33).

- [`image\stbte_set_link`](../../docs/core_catalog/bindings/image.lm2#L69894)

  set the value of the n'th slot of the tile at x,y

  **Форма вызова:**

  ```lm2
  image\stb\stbte_set_link(tm := input_tm; x := input_x; y := input_y; destx := input_destx; desty := input_desty)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:478](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L478) · [stb_tilemap_editor.h:480](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1191b307ec9adde5).

- [`image\stbte_set_property`](../../docs/core_catalog/bindings/image.lm2#L69859)

  tile is your tile_id from define_tile, or STBTE_EMPTY

  **Форма вызова:**

  ```lm2
  image\stb\stbte_set_property(tm := input_tm; x := input_x; y := input_y; n := input_n; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:475](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L475) · [stb_tilemap_editor.h:477](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e09398c2769cea36).

- [`image\stbte_set_sidewidths`](../../docs/core_catalog/bindings/image.lm2#L68050)

  selects the tile to fill the bottom layer with and used to clear bottom tiles to; should be same ID as

  **Форма вызова:**

  ```lm2
  image\stb\stbte_set_sidewidths(left := input_left; right := input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:490](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L490) · [stb_tilemap_editor.h:493](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L493)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_eeac7db476c9d225).

- [`image\stbte_set_spacing`](../../docs/core_catalog/bindings/image.lm2#L69877)

  call this once to set the left & right side widths. don't call it again since the user can change it

  **Форма вызова:**

  ```lm2
  image\stb\stbte_set_spacing(tm := input_tm; spacing_x := input_spacing_x; spacing_y := input_spacing_y; palette_spacing_x := input_palette_spacing_x; palette_spacing_y := input_palette_spacing_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:494](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L494) · [stb_tilemap_editor.h:497](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L497)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_05f69fb1070ac321).

- [`image\stbte_set_tile`](../../docs/core_catalog/bindings/image.lm2#L69841)

  clears the map, including the region outside the defined region, so if the user expands the map, they won't see garbage there

  **Форма вызова:**

  ```lm2
  image\stb\stbte_set_tile(tm := input_tm; x := input_x; y := input_y; layer := input_layer; tile := input_tile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:471](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L471) · [stb_tilemap_editor.h:474](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8b7857ec52df51c1).

- [`image\stbte_tick`](../../docs/core_catalog/bindings/image.lm2#L69748)

  **Форма вызова:**

  ```lm2
  image\stb\stbte_tick(tm := input_tm; time_in_seconds_since_last_frame := input_time_in_seconds_since_last_frame)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_tilemap_editor.h:398](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a6f92922be9c6daf).

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
