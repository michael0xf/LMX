# Стили и цвета

Стили и цвета — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Группа: `ui`.

Стиль хранит цвета, размеры, отступы и оформление элементов. Постоянную тему задают в состоянии интерфейса; временное изменение применяют парой push/pop вокруг нужной группы элементов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_microui.lm3) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_nuklear.lm3) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

<a id="purpose-styles"></a>
## Стили и цвета

### Цвета и преобразования

Цветовые операции задают компоненты и преобразуют их между поддерживаемыми представлениями.

- `ui\mu_color`
- `ui\nk_color_cf`
- `ui\nk_color_d`
- `ui\nk_color_dv`
- `ui\nk_color_f`
- `ui\nk_color_fv`
- `ui\nk_color_hex_rgb`
- `ui\nk_color_hex_rgba`
- `ui\nk_color_hsv_b`
- `ui\nk_color_hsv_bv`
- `ui\nk_color_hsv_f`
- `ui\nk_color_hsv_fv`
- `ui\nk_color_hsv_i`
- `ui\nk_color_hsv_iv`
- `ui\nk_color_hsva_b`
- `ui\nk_color_hsva_bv`
- `ui\nk_color_hsva_f`
- `ui\nk_color_hsva_fv`
- `ui\nk_color_hsva_i`
- `ui\nk_color_hsva_iv`
- `ui\nk_color_u32`
- `ui\nk_colorf_hsva_f`
- `ui\nk_colorf_hsva_fv`
- `ui\nk_hsv`
- `ui\nk_hsv_bv`
- `ui\nk_hsv_f`
- `ui\nk_hsv_fv`
- `ui\nk_hsv_iv`
- `ui\nk_hsva`
- `ui\nk_hsva_bv`
- `ui\nk_hsva_colorf`
- `ui\nk_hsva_colorfv`
- `ui\nk_hsva_f`
- `ui\nk_hsva_fv`
- `ui\nk_hsva_iv`
- `ui\nk_rgb`
- `ui\nk_rgb_bv`
- `ui\nk_rgb_cf`
- `ui\nk_rgb_f`
- `ui\nk_rgb_factor`
- `ui\nk_rgb_fv`
- `ui\nk_rgb_hex`
- `ui\nk_rgb_iv`
- `ui\nk_rgba`
- `ui\nk_rgba_bv`
- `ui\nk_rgba_cf`
- `ui\nk_rgba_f`
- `ui\nk_rgba_fv`
- `ui\nk_rgba_hex`
- `ui\nk_rgba_iv`
- `ui\nk_rgba_u32`
- `ui\nk_style_get_color_by_name`
- `ui\nk_style_item_color`
- `ui\nk_style_pop_color`
- `ui\nk_style_push_color`

### Состояние стиля

Настройки стиля применяются к следующим элементам; временные изменения образуют пары push/pop.

- `ui\nk_style_default`
- `ui\nk_style_from_table`
- `ui\nk_style_load_all_cursors`
- `ui\nk_style_load_cursor`
- `ui\nk_style_pop_flags`
- `ui\nk_style_pop_float`
- `ui\nk_style_pop_style_item`
- `ui\nk_style_pop_vec2`
- `ui\nk_style_push_flags`
- `ui\nk_style_push_float`
- `ui\nk_style_push_style_item`
- `ui\nk_style_push_vec2`
- `ui\nk_style_set_cursor`

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
