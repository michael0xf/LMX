# Плитки, воксели и связность

Плитки, воксели и связность — библиотеки cute_png и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L83596) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2430) | Работа с PNG и распаковка DEFLATE. |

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

- [`image\cp_make_atlas`](../../docs/core_catalog/bindings/image.lm2#L2452)

<a id="family-tiles-connect"></a>
### Связность клеток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `g`, `map`, `w`, `h` | Сетка связности, исходная карта и её размеры. |
| `x`, `y`, `x1`, `y1`, `x2`, `y2` | Координаты клетки или двух проверяемых клеток. |
| `solid` | Признак занятой клетки при обновлении карты. |

- [`image\stbcc_get_unique_id`](../../docs/core_catalog/bindings/image.lm2#L84018)
- [`image\stbcc_grid_sizeof`](../../docs/core_catalog/bindings/image.lm2#L85118)
- [`image\stbcc_init_grid`](../../docs/core_catalog/bindings/image.lm2#L84806)
- [`image\stbcc_query_grid_node_connection`](../../docs/core_catalog/bindings/image.lm2#L84146)
- [`image\stbcc_update_batch_begin`](../../docs/core_catalog/bindings/image.lm2#L85289)
- [`image\stbcc_update_batch_end`](../../docs/core_catalog/bindings/image.lm2#L85294)
- [`image\stbcc_update_grid`](../../docs/core_catalog/bindings/image.lm2#L84090)
- [`image\stbcc_query_grid_open`](../../docs/core_catalog/bindings/image.lm2#L84023)

<a id="family-tiles-tiles"></a>
### Создание и использование плиток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c`, `ts` | Настройки генерации и набор плиток. |
| `data`, `pixels`, `w`, `h`, `stride_in_bytes` | Пиксельные данные, размеры изображения и шаг строки в байтах. |
| `weighting` | Весовые коэффициенты выбора вариантов плиток. |

- [`image\stbhw_build_tileset_from_image`](../../docs/core_catalog/bindings/image.lm2#L84848)
- [`image\stbhw_free_tileset`](../../docs/core_catalog/bindings/image.lm2#L85460)
- [`image\stbhw_generate_image`](../../docs/core_catalog/bindings/image.lm2#L84885)
- [`image\stbhw_get_last_error`](../../docs/core_catalog/bindings/image.lm2#L85123)
- [`image\stbhw_get_template_size`](../../docs/core_catalog/bindings/image.lm2#L85156)
- [`image\stbhw_make_template`](../../docs/core_catalog/bindings/image.lm2#L84834)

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

- [`image\stbvox_get_buffer_count`](../../docs/core_catalog/bindings/image.lm2#L85326)
- [`image\stbvox_get_buffer_size_per_quad`](../../docs/core_catalog/bindings/image.lm2#L83963)
- [`image\stbvox_get_fragment_shader`](../../docs/core_catalog/bindings/image.lm2#L85133)
- [`image\stbvox_get_input_description`](../../docs/core_catalog/bindings/image.lm2#L85331)
- [`image\stbvox_get_quad_count`](../../docs/core_catalog/bindings/image.lm2#L83947)
- [`image\stbvox_get_transform`](../../docs/core_catalog/bindings/image.lm2#L84686)
- [`image\stbvox_get_uniform_info`](../../docs/core_catalog/bindings/image.lm2#L83936)
- [`image\stbvox_get_vertex_shader`](../../docs/core_catalog/bindings/image.lm2#L85143)
- [`image\stbvox_init_mesh_maker`](../../docs/core_catalog/bindings/image.lm2#L85336)
- [`image\stbvox_make_mesh`](../../docs/core_catalog/bindings/image.lm2#L85341)
- [`image\stbvox_reset_buffers`](../../docs/core_catalog/bindings/image.lm2#L85346)
- [`image\stbvox_set_buffer`](../../docs/core_catalog/bindings/image.lm2#L84468)
- [`image\stbvox_set_default_mesh`](../../docs/core_catalog/bindings/image.lm2#L83952)
- [`image\stbvox_set_input_range`](../../docs/core_catalog/bindings/image.lm2#L84224)
- [`image\stbvox_set_input_stride`](../../docs/core_catalog/bindings/image.lm2#L84035)
- [`image\stbvox_set_mesh_coordinates`](../../docs/core_catalog/bindings/image.lm2#L84103)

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

- [`image\stbte_action`](../../docs/core_catalog/bindings/image.lm2#L84663)
- [`image\stbte_clear_map`](../../docs/core_catalog/bindings/image.lm2#L85433)
- [`image\stbte_create_map`](../../docs/core_catalog/bindings/image.lm2#L83704)
- [`image\stbte_define_tile`](../../docs/core_catalog/bindings/image.lm2#L85076)
- [`image\stbte_draw`](../../docs/core_catalog/bindings/image.lm2#L85438)
- [`image\stbte_get_dimensions`](../../docs/core_catalog/bindings/image.lm2#L85450)
- [`image\stbte_get_link`](../../docs/core_catalog/bindings/image.lm2#L84453)
- [`image\stbte_get_properties`](../../docs/core_catalog/bindings/image.lm2#L84071)
- [`image\stbte_get_tile`](../../docs/core_catalog/bindings/image.lm2#L84076)
- [`image\stbte_mouse_button`](../../docs/core_catalog/bindings/image.lm2#L84240)
- [`image\stbte_mouse_move`](../../docs/core_catalog/bindings/image.lm2#L84207)
- [`image\stbte_mouse_sdl`](../../docs/core_catalog/bindings/image.lm2#L84766)
- [`image\stbte_mouse_wheel`](../../docs/core_catalog/bindings/image.lm2#L84116)
- [`image\stbte_set_background_tile`](../../docs/core_catalog/bindings/image.lm2#L85030)
- [`image\stbte_set_dimensions`](../../docs/core_catalog/bindings/image.lm2#L84059)
- [`image\stbte_set_display`](../../docs/core_catalog/bindings/image.lm2#L83763)
- [`image\stbte_set_layername`](../../docs/core_catalog/bindings/image.lm2#L84498)
- [`image\stbte_set_link`](../../docs/core_catalog/bindings/image.lm2#L84193)
- [`image\stbte_set_property`](../../docs/core_catalog/bindings/image.lm2#L84131)
- [`image\stbte_set_sidewidths`](../../docs/core_catalog/bindings/image.lm2#L83689)
- [`image\stbte_set_spacing`](../../docs/core_catalog/bindings/image.lm2#L84179)
- [`image\stbte_set_tile`](../../docs/core_catalog/bindings/image.lm2#L84344)
- [`image\stbte_tick`](../../docs/core_catalog/bindings/image.lm2#L83881)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
