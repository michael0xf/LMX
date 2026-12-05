# Стили и цвета

Стили и цвета — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и применение |
| --- | --- |
| `r`, `g`, `b`, `a`, `h`, `s`, `v`, `hsv`, `hsva`, `c`, `rgb`, `rgba` | Конструкторы RGB/HSV читают компоненты или массив из 3/4 компонентов. Целые и байтовые компоненты задаются от 0 до 255, float — от 0 до 1; hex-формы читают 6/8 шестнадцатеричных знаков. |
| `arg1` (`in`), `arg5` (`in`), `arg2` (`in`), `arg2` (`col`), `arg4` (`in`), `in` | Входной цвет для извлечения компонентов, упаковки или преобразования. Nk_rgba_u32, наоборот, принимает упакованное целое. |
| `r`, `g`, `b`, `a`, `rgba_out` (`c`) | Nk_color_f/d и *_fv/dv записывают нормированные RGBA-компоненты через указатели или в массив из четырёх элементов. |
| `out_h`, `out_s`, `out_v`, `hsv_out` (`out`), `h`, `s`, `v`, `a`, `hsva_out` (`out`), `out_a`, `h` (`out_h`), `s` (`out_s`), `v` (`out_v`), `a` (`out_a`), `hsva` | Преобразования color→HSV/HSVA записывают 3/4 компонента. Выходы float находятся в 0…1, выходы byte/int — в 0…255. |
| `output` | Hex RGB/RGBA записывает 6/8 знаков и завершающий NUL: буфер должен вмещать 7/9 байтов. |
| `col`, `factor` | Rgb_factor получает исходный цвет col и множитель его RGB-компонентов factor. |
| `arg1` (`c`), `arg1` (`col`) | Style_get_color_by_name получает ID цвета и возвращает имя; style_item_color получает цвет и возвращает элемент стиля. |
| `arg1`, `arg2`, `arg3` | У style_push_color arg1 — контекст, arg2 — адрес поля цвета, arg3 — временное значение. Style_pop_color получает arg1 и восстанавливает прежнее значение. |

- [`ui\mu_color`](../../docs/core_catalog/bindings/graphics_microui.lm3#L699)
- [`ui\nk_color_cf`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5981)
- [`ui\nk_color_d`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5993)
- [`ui\nk_color_dv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6009)
- [`ui\nk_color_f`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6022)
- [`ui\nk_color_fv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6038)
- [`ui\nk_color_hex_rgb`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6051)
- [`ui\nk_color_hex_rgba`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6064)
- [`ui\nk_color_hsv_b`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6077)
- [`ui\nk_color_hsv_bv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6092)
- [`ui\nk_color_hsv_f`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6105)
- [`ui\nk_color_hsv_fv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6120)
- [`ui\nk_color_hsv_i`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6133)
- [`ui\nk_color_hsv_iv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6148)
- [`ui\nk_color_hsva_b`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6161)
- [`ui\nk_color_hsva_bv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6177)
- [`ui\nk_color_hsva_f`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6190)
- [`ui\nk_color_hsva_fv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6206)
- [`ui\nk_color_hsva_i`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6219)
- [`ui\nk_color_hsva_iv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6235)
- [`ui\nk_color_u32`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6276)
- [`ui\nk_colorf_hsva_f`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6288)
- [`ui\nk_colorf_hsva_fv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6304)
- [`ui\nk_hsv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8017)
- [`ui\nk_hsv_bv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8031)
- [`ui\nk_hsv_f`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8043)
- [`ui\nk_hsv_fv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8057)
- [`ui\nk_hsv_iv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8069)
- [`ui\nk_hsva`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8081)
- [`ui\nk_hsva_bv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8096)
- [`ui\nk_hsva_colorf`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8108)
- [`ui\nk_hsva_colorfv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8123)
- [`ui\nk_hsva_f`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8135)
- [`ui\nk_hsva_fv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8150)
- [`ui\nk_hsva_iv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8162)
- [`ui\nk_rgb`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10270)
- [`ui\nk_rgb_bv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10284)
- [`ui\nk_rgb_cf`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10296)
- [`ui\nk_rgb_f`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10308)
- [`ui\nk_rgb_factor`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10322)
- [`ui\nk_rgb_fv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10335)
- [`ui\nk_rgb_hex`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10347)
- [`ui\nk_rgb_iv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10359)
- [`ui\nk_rgba`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10371)
- [`ui\nk_rgba_bv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10386)
- [`ui\nk_rgba_cf`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10398)
- [`ui\nk_rgba_f`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10410)
- [`ui\nk_rgba_fv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10425)
- [`ui\nk_rgba_hex`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10437)
- [`ui\nk_rgba_iv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10449)
- [`ui\nk_rgba_u32`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10461)
- [`ui\nk_style_get_color_by_name`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11503)
- [`ui\nk_style_item_color`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11527)
- [`ui\nk_style_pop_color`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11601)
- [`ui\nk_style_push_color`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11673)

### Состояние стиля

Настройки стиля применяются к следующим элементам; временные изменения образуют пары push/pop.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`) | Контекст, в котором устанавливается стиль или курсор. |
| `arg2` (`table`) | Входная таблица из NK_COLOR_COUNT цветов для style_from_table. |
| `arg2` (`cursors`), `arg2` (`cursor`), `arg3` (`c`), `arg2` (`c`) | Load_all_cursors читает массив из NK_CURSOR_COUNT структур nk_cursor. Load_cursor получает ID cursor и описание c; set_cursor получает ID в своём c. |
| `arg1`, `arg2`, `arg3` | В style_push_* arg1 — контекст, arg2 — адрес изменяемого поля, arg3 — новое значение соответствующего типа. Парный pop получает arg1 и восстанавливает поле. |

- [`ui\nk_style_default`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11478)
- [`ui\nk_style_from_table`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11490)
- [`ui\nk_style_load_all_cursors`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11574)
- [`ui\nk_style_load_cursor`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11587)
- [`ui\nk_style_pop_flags`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11613)
- [`ui\nk_style_pop_float`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11625)
- [`ui\nk_style_pop_style_item`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11649)
- [`ui\nk_style_pop_vec2`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11661)
- [`ui\nk_style_push_flags`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11687)
- [`ui\nk_style_push_float`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11701)
- [`ui\nk_style_push_style_item`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11728)
- [`ui\nk_style_push_vec2`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11742)
- [`ui\nk_style_set_cursor`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11756)

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
