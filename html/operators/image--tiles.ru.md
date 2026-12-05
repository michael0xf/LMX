# Плитки, воксели и связность

Плитки, воксели и связность — библиотеки cute_png и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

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

- `image\cp_make_atlas`

<a id="family-tiles-connect"></a>
### Связность клеток

- `image\stbcc_get_unique_id`
- `image\stbcc_grid_sizeof`
- `image\stbcc_init_grid`
- `image\stbcc_query_grid_node_connection`
- `image\stbcc_update_batch_begin`
- `image\stbcc_update_batch_end`
- `image\stbcc_update_grid`
- `image\stbcc_query_grid_open`

<a id="family-tiles-tiles"></a>
### Создание и использование плиток

- `image\stbhw_build_tileset_from_image`
- `image\stbhw_free_tileset`
- `image\stbhw_generate_image`
- `image\stbhw_get_last_error`
- `image\stbhw_get_template_size`
- `image\stbhw_make_template`

<a id="family-tiles-voxel"></a>
### Воксельные блоки и mesh

- `image\stbvox_get_buffer_count`
- `image\stbvox_get_buffer_size_per_quad`
- `image\stbvox_get_fragment_shader`
- `image\stbvox_get_input_description`
- `image\stbvox_get_quad_count`
- `image\stbvox_get_transform`
- `image\stbvox_get_uniform_info`
- `image\stbvox_get_vertex_shader`
- `image\stbvox_init_mesh_maker`
- `image\stbvox_make_mesh`
- `image\stbvox_reset_buffers`
- `image\stbvox_set_buffer`
- `image\stbvox_set_default_mesh`
- `image\stbvox_set_input_range`
- `image\stbvox_set_input_stride`
- `image\stbvox_set_mesh_coordinates`

<a id="family-tiles-editor"></a>
### Редактирование карты плиток

- `image\stbte_action`
- `image\stbte_clear_map`
- `image\stbte_create_map`
- `image\stbte_define_tile`
- `image\stbte_draw`
- `image\stbte_get_dimensions`
- `image\stbte_get_link`
- `image\stbte_get_properties`
- `image\stbte_get_tile`
- `image\stbte_mouse_button`
- `image\stbte_mouse_move`
- `image\stbte_mouse_sdl`
- `image\stbte_mouse_wheel`
- `image\stbte_set_background_tile`
- `image\stbte_set_dimensions`
- `image\stbte_set_display`
- `image\stbte_set_layername`
- `image\stbte_set_link`
- `image\stbte_set_property`
- `image\stbte_set_sidewidths`
- `image\stbte_set_spacing`
- `image\stbte_set_tile`
- `image\stbte_tick`

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
