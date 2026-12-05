# Плитки, воксели и связность

Плитки, воксели и связность — библиотеки cute_png и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | Работа с PNG и распаковка DEFLATE. |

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

- [`image\cp_make_atlas`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L311)

<a id="family-tiles-connect"></a>
### Связность клеток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `g`, `map`, `w`, `h` | Сетка связности, исходная карта и её размеры. |
| `x`, `y`, `x1`, `y1`, `x2`, `y2` | Координаты клетки или двух проверяемых клеток. |
| `solid` | Признак занятой клетки при обновлении карты. |

- [`image\stbcc_get_unique_id`](../../docs/core_catalog/bindings/base_stb.lm3#L2955)
- [`image\stbcc_grid_sizeof`](../../docs/core_catalog/bindings/base_stb.lm3#L2969)
- [`image\stbcc_init_grid`](../../docs/core_catalog/bindings/base_stb.lm3#L2980)
- [`image\stbcc_query_grid_node_connection`](../../docs/core_catalog/bindings/base_stb.lm3#L2995)
- [`image\stbcc_update_batch_begin`](../../docs/core_catalog/bindings/base_stb.lm3#L3025)
- [`image\stbcc_update_batch_end`](../../docs/core_catalog/bindings/base_stb.lm3#L3037)
- [`image\stbcc_update_grid`](../../docs/core_catalog/bindings/base_stb.lm3#L3049)
- [`image\stbcc_query_grid_open`](../../docs/core_catalog/bindings/base_stb.lm3#L3011)

<a id="family-tiles-tiles"></a>
### Создание и использование плиток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c`, `ts` | Настройки генерации и набор плиток. |
| `data`, `pixels`, `w`, `h`, `stride_in_bytes` | Пиксельные данные, размеры изображения и шаг строки в байтах. |
| `weighting` | Весовые коэффициенты выбора вариантов плиток. |

- [`image\stbhw_build_tileset_from_image`](../../docs/core_catalog/bindings/base_stb.lm3#L3284)
- [`image\stbhw_free_tileset`](../../docs/core_catalog/bindings/base_stb.lm3#L3300)
- [`image\stbhw_generate_image`](../../docs/core_catalog/bindings/base_stb.lm3#L3312)
- [`image\stbhw_get_last_error`](../../docs/core_catalog/bindings/base_stb.lm3#L3329)
- [`image\stbhw_get_template_size`](../../docs/core_catalog/bindings/base_stb.lm3#L3340)
- [`image\stbhw_make_template`](../../docs/core_catalog/bindings/base_stb.lm3#L3354)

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

- [`image\stbvox_get_buffer_count`](../../docs/core_catalog/bindings/base_stb.lm3#L6314)
- [`image\stbvox_get_buffer_size_per_quad`](../../docs/core_catalog/bindings/base_stb.lm3#L6326)
- [`image\stbvox_get_fragment_shader`](../../docs/core_catalog/bindings/base_stb.lm3#L6339)
- [`image\stbvox_get_input_description`](../../docs/core_catalog/bindings/base_stb.lm3#L6361)
- [`image\stbvox_get_quad_count`](../../docs/core_catalog/bindings/base_stb.lm3#L6373)
- [`image\stbvox_get_transform`](../../docs/core_catalog/bindings/base_stb.lm3#L6386)
- [`image\stbvox_get_uniform_info`](../../docs/core_catalog/bindings/base_stb.lm3#L6399)
- [`image\stbvox_get_vertex_shader`](../../docs/core_catalog/bindings/base_stb.lm3#L6412)
- [`image\stbvox_init_mesh_maker`](../../docs/core_catalog/bindings/base_stb.lm3#L6423)
- [`image\stbvox_make_mesh`](../../docs/core_catalog/bindings/base_stb.lm3#L6435)
- [`image\stbvox_reset_buffers`](../../docs/core_catalog/bindings/base_stb.lm3#L6447)
- [`image\stbvox_set_buffer`](../../docs/core_catalog/bindings/base_stb.lm3#L6459)
- [`image\stbvox_set_default_mesh`](../../docs/core_catalog/bindings/base_stb.lm3#L6475)
- [`image\stbvox_set_input_range`](../../docs/core_catalog/bindings/base_stb.lm3#L6488)
- [`image\stbvox_set_input_stride`](../../docs/core_catalog/bindings/base_stb.lm3#L6506)
- [`image\stbvox_set_mesh_coordinates`](../../docs/core_catalog/bindings/base_stb.lm3#L6520)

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

- [`image\stbte_action`](../../docs/core_catalog/bindings/base_stb.lm3#L4915)
- [`image\stbte_clear_map`](../../docs/core_catalog/bindings/base_stb.lm3#L4928)
- [`image\stbte_create_map`](../../docs/core_catalog/bindings/base_stb.lm3#L4940)
- [`image\stbte_define_tile`](../../docs/core_catalog/bindings/base_stb.lm3#L4957)
- [`image\stbte_draw`](../../docs/core_catalog/bindings/base_stb.lm3#L4972)
- [`image\stbte_get_dimensions`](../../docs/core_catalog/bindings/base_stb.lm3#L4984)
- [`image\stbte_get_link`](../../docs/core_catalog/bindings/base_stb.lm3#L4998)
- [`image\stbte_get_properties`](../../docs/core_catalog/bindings/base_stb.lm3#L5014)
- [`image\stbte_get_tile`](../../docs/core_catalog/bindings/base_stb.lm3#L5028)
- [`image\stbte_mouse_button`](../../docs/core_catalog/bindings/base_stb.lm3#L5042)
- [`image\stbte_mouse_move`](../../docs/core_catalog/bindings/base_stb.lm3#L5060)
- [`image\stbte_mouse_sdl`](../../docs/core_catalog/bindings/base_stb.lm3#L5076)
- [`image\stbte_mouse_wheel`](../../docs/core_catalog/bindings/base_stb.lm3#L5093)
- [`image\stbte_set_background_tile`](../../docs/core_catalog/bindings/base_stb.lm3#L5108)
- [`image\stbte_set_dimensions`](../../docs/core_catalog/bindings/base_stb.lm3#L5121)
- [`image\stbte_set_display`](../../docs/core_catalog/bindings/base_stb.lm3#L5135)
- [`image\stbte_set_layername`](../../docs/core_catalog/bindings/base_stb.lm3#L5150)
- [`image\stbte_set_link`](../../docs/core_catalog/bindings/base_stb.lm3#L5164)
- [`image\stbte_set_property`](../../docs/core_catalog/bindings/base_stb.lm3#L5180)
- [`image\stbte_set_sidewidths`](../../docs/core_catalog/bindings/base_stb.lm3#L5196)
- [`image\stbte_set_spacing`](../../docs/core_catalog/bindings/base_stb.lm3#L5209)
- [`image\stbte_set_tile`](../../docs/core_catalog/bindings/base_stb.lm3#L5225)
- [`image\stbte_tick`](../../docs/core_catalog/bindings/base_stb.lm3#L5241)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
