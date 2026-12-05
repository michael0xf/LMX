# Стили и цвета

Стили и цвета — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Стиль хранит цвета, размеры, отступы и оформление элементов. Постоянную тему задают в состоянии интерфейса; временное изменение применяют парой push/pop вокруг нужной группы элементов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L9) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L1164) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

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

- [`ui\mu_color`](../../docs/core_catalog/bindings/ui.lm2#L18)
- [`ui\nk_color_cf`](../../docs/core_catalog/bindings/ui.lm2#L5704)
- [`ui\nk_color_d`](../../docs/core_catalog/bindings/ui.lm2#L5424)
- [`ui\nk_color_dv`](../../docs/core_catalog/bindings/ui.lm2#L2888)
- [`ui\nk_color_f`](../../docs/core_catalog/bindings/ui.lm2#L5429)
- [`ui\nk_color_fv`](../../docs/core_catalog/bindings/ui.lm2#L2893)
- [`ui\nk_color_hex_rgb`](../../docs/core_catalog/bindings/ui.lm2#L2872)
- [`ui\nk_color_hex_rgba`](../../docs/core_catalog/bindings/ui.lm2#L2877)
- [`ui\nk_color_hsv_b`](../../docs/core_catalog/bindings/ui.lm2#L5191)
- [`ui\nk_color_hsv_bv`](../../docs/core_catalog/bindings/ui.lm2#L2819)
- [`ui\nk_color_hsv_f`](../../docs/core_catalog/bindings/ui.lm2#L5196)
- [`ui\nk_color_hsv_fv`](../../docs/core_catalog/bindings/ui.lm2#L2824)
- [`ui\nk_color_hsv_i`](../../docs/core_catalog/bindings/ui.lm2#L5201)
- [`ui\nk_color_hsv_iv`](../../docs/core_catalog/bindings/ui.lm2#L2829)
- [`ui\nk_color_hsva_b`](../../docs/core_catalog/bindings/ui.lm2#L5377)
- [`ui\nk_color_hsva_bv`](../../docs/core_catalog/bindings/ui.lm2#L2851)
- [`ui\nk_color_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L5396)
- [`ui\nk_color_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L2856)
- [`ui\nk_color_hsva_i`](../../docs/core_catalog/bindings/ui.lm2#L5382)
- [`ui\nk_color_hsva_iv`](../../docs/core_catalog/bindings/ui.lm2#L2861)
- [`ui\nk_color_u32`](../../docs/core_catalog/bindings/ui.lm2#L5709)
- [`ui\nk_colorf_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L5410)
- [`ui\nk_colorf_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L2840)
- [`ui\nk_hsv`](../../docs/core_catalog/bindings/ui.lm2#L1277)
- [`ui\nk_hsv_bv`](../../docs/core_catalog/bindings/ui.lm2#L6591)
- [`ui\nk_hsv_f`](../../docs/core_catalog/bindings/ui.lm2#L1172)
- [`ui\nk_hsv_fv`](../../docs/core_catalog/bindings/ui.lm2#L6596)
- [`ui\nk_hsv_iv`](../../docs/core_catalog/bindings/ui.lm2#L6601)
- [`ui\nk_hsva`](../../docs/core_catalog/bindings/ui.lm2#L1290)
- [`ui\nk_hsva_bv`](../../docs/core_catalog/bindings/ui.lm2#L6611)
- [`ui\nk_hsva_colorf`](../../docs/core_catalog/bindings/ui.lm2#L1185)
- [`ui\nk_hsva_colorfv`](../../docs/core_catalog/bindings/ui.lm2#L6418)
- [`ui\nk_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L1190)
- [`ui\nk_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L6616)
- [`ui\nk_hsva_iv`](../../docs/core_catalog/bindings/ui.lm2#L6621)
- [`ui\nk_rgb`](../../docs/core_catalog/bindings/ui.lm2#L1302)
- [`ui\nk_rgb_bv`](../../docs/core_catalog/bindings/ui.lm2#L6646)
- [`ui\nk_rgb_cf`](../../docs/core_catalog/bindings/ui.lm2#L5734)
- [`ui\nk_rgb_f`](../../docs/core_catalog/bindings/ui.lm2#L1212)
- [`ui\nk_rgb_factor`](../../docs/core_catalog/bindings/ui.lm2#L1398)
- [`ui\nk_rgb_fv`](../../docs/core_catalog/bindings/ui.lm2#L6651)
- [`ui\nk_rgb_hex`](../../docs/core_catalog/bindings/ui.lm2#L6656)
- [`ui\nk_rgb_iv`](../../docs/core_catalog/bindings/ui.lm2#L6661)
- [`ui\nk_rgba`](../../docs/core_catalog/bindings/ui.lm2#L1315)
- [`ui\nk_rgba_bv`](../../docs/core_catalog/bindings/ui.lm2#L6676)
- [`ui\nk_rgba_cf`](../../docs/core_catalog/bindings/ui.lm2#L5739)
- [`ui\nk_rgba_f`](../../docs/core_catalog/bindings/ui.lm2#L1225)
- [`ui\nk_rgba_fv`](../../docs/core_catalog/bindings/ui.lm2#L6681)
- [`ui\nk_rgba_hex`](../../docs/core_catalog/bindings/ui.lm2#L6666)
- [`ui\nk_rgba_iv`](../../docs/core_catalog/bindings/ui.lm2#L6686)
- [`ui\nk_rgba_u32`](../../docs/core_catalog/bindings/ui.lm2#L5786)
- [`ui\nk_style_get_color_by_name`](../../docs/core_catalog/bindings/ui.lm2#L5693)
- [`ui\nk_style_item_color`](../../docs/core_catalog/bindings/ui.lm2#L5724)
- [`ui\nk_style_pop_color`](../../docs/core_catalog/bindings/ui.lm2#L6056)
- [`ui\nk_style_push_color`](../../docs/core_catalog/bindings/ui.lm2#L4665)

### Состояние стиля

Настройки стиля применяются к следующим элементам; временные изменения образуют пары push/pop.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`) | Контекст, в котором устанавливается стиль или курсор. |
| `arg2` (`table`) | Входная таблица из NK_COLOR_COUNT цветов для style_from_table. |
| `arg2` (`cursors`), `arg2` (`cursor`), `arg3` (`c`), `arg2` (`c`) | Load_all_cursors читает массив из NK_CURSOR_COUNT структур nk_cursor. Load_cursor получает ID cursor и описание c; set_cursor получает ID в своём c. |
| `arg1`, `arg2`, `arg3` | В style_push_* arg1 — контекст, arg2 — адрес изменяемого поля, arg3 — новое значение соответствующего типа. Парный pop получает arg1 и восстанавливает поле. |

- [`ui\nk_style_default`](../../docs/core_catalog/bindings/ui.lm2#L6046)
- [`ui\nk_style_from_table`](../../docs/core_catalog/bindings/ui.lm2#L6247)
- [`ui\nk_style_load_all_cursors`](../../docs/core_catalog/bindings/ui.lm2#L6252)
- [`ui\nk_style_load_cursor`](../../docs/core_catalog/bindings/ui.lm2#L2539)
- [`ui\nk_style_pop_flags`](../../docs/core_catalog/bindings/ui.lm2#L6061)
- [`ui\nk_style_pop_float`](../../docs/core_catalog/bindings/ui.lm2#L6066)
- [`ui\nk_style_pop_style_item`](../../docs/core_catalog/bindings/ui.lm2#L6076)
- [`ui\nk_style_pop_vec2`](../../docs/core_catalog/bindings/ui.lm2#L6081)
- [`ui\nk_style_push_flags`](../../docs/core_catalog/bindings/ui.lm2#L4821)
- [`ui\nk_style_push_float`](../../docs/core_catalog/bindings/ui.lm2#L3896)
- [`ui\nk_style_push_style_item`](../../docs/core_catalog/bindings/ui.lm2#L4670)
- [`ui\nk_style_push_vec2`](../../docs/core_catalog/bindings/ui.lm2#L4675)
- [`ui\nk_style_set_cursor`](../../docs/core_catalog/bindings/ui.lm2#L2127)

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
