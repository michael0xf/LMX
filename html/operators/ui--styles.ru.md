# Стили и цвета

Стили и цвета — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Стиль хранит цвета, размеры, отступы и оформление элементов. Постоянную тему задают в состоянии интерфейса; временное изменение применяют парой push/pop вокруг нужной группы элементов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L12) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L1293) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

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

- [`ui\mu_color`](../../docs/core_catalog/bindings/ui.lm2#L19763)
- [`ui\nk_color_cf`](../../docs/core_catalog/bindings/ui.lm2#L19878)
- [`ui\nk_color_d`](../../docs/core_catalog/bindings/ui.lm2#L19879)
- [`ui\nk_color_dv`](../../docs/core_catalog/bindings/ui.lm2#L19880)
- [`ui\nk_color_f`](../../docs/core_catalog/bindings/ui.lm2#L19881)
- [`ui\nk_color_fv`](../../docs/core_catalog/bindings/ui.lm2#L19882)
- [`ui\nk_color_hex_rgb`](../../docs/core_catalog/bindings/ui.lm2#L19883)
- [`ui\nk_color_hex_rgba`](../../docs/core_catalog/bindings/ui.lm2#L19884)
- [`ui\nk_color_hsv_b`](../../docs/core_catalog/bindings/ui.lm2#L19885)
- [`ui\nk_color_hsv_bv`](../../docs/core_catalog/bindings/ui.lm2#L19886)
- [`ui\nk_color_hsv_f`](../../docs/core_catalog/bindings/ui.lm2#L19887)
- [`ui\nk_color_hsv_fv`](../../docs/core_catalog/bindings/ui.lm2#L19888)
- [`ui\nk_color_hsv_i`](../../docs/core_catalog/bindings/ui.lm2#L19889)
- [`ui\nk_color_hsv_iv`](../../docs/core_catalog/bindings/ui.lm2#L19890)
- [`ui\nk_color_hsva_b`](../../docs/core_catalog/bindings/ui.lm2#L19891)
- [`ui\nk_color_hsva_bv`](../../docs/core_catalog/bindings/ui.lm2#L19892)
- [`ui\nk_color_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L19893)
- [`ui\nk_color_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L19894)
- [`ui\nk_color_hsva_i`](../../docs/core_catalog/bindings/ui.lm2#L19895)
- [`ui\nk_color_hsva_iv`](../../docs/core_catalog/bindings/ui.lm2#L19896)
- [`ui\nk_color_u32`](../../docs/core_catalog/bindings/ui.lm2#L19899)
- [`ui\nk_colorf_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L19900)
- [`ui\nk_colorf_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L19901)
- [`ui\nk_hsv`](../../docs/core_catalog/bindings/ui.lm2#L20018)
- [`ui\nk_hsv_bv`](../../docs/core_catalog/bindings/ui.lm2#L20019)
- [`ui\nk_hsv_f`](../../docs/core_catalog/bindings/ui.lm2#L20020)
- [`ui\nk_hsv_fv`](../../docs/core_catalog/bindings/ui.lm2#L20021)
- [`ui\nk_hsv_iv`](../../docs/core_catalog/bindings/ui.lm2#L20022)
- [`ui\nk_hsva`](../../docs/core_catalog/bindings/ui.lm2#L20023)
- [`ui\nk_hsva_bv`](../../docs/core_catalog/bindings/ui.lm2#L20024)
- [`ui\nk_hsva_colorf`](../../docs/core_catalog/bindings/ui.lm2#L20025)
- [`ui\nk_hsva_colorfv`](../../docs/core_catalog/bindings/ui.lm2#L20026)
- [`ui\nk_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L20027)
- [`ui\nk_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L20028)
- [`ui\nk_hsva_iv`](../../docs/core_catalog/bindings/ui.lm2#L20029)
- [`ui\nk_rgb`](../../docs/core_catalog/bindings/ui.lm2#L20177)
- [`ui\nk_rgb_bv`](../../docs/core_catalog/bindings/ui.lm2#L20178)
- [`ui\nk_rgb_cf`](../../docs/core_catalog/bindings/ui.lm2#L20179)
- [`ui\nk_rgb_f`](../../docs/core_catalog/bindings/ui.lm2#L20180)
- [`ui\nk_rgb_factor`](../../docs/core_catalog/bindings/ui.lm2#L20181)
- [`ui\nk_rgb_fv`](../../docs/core_catalog/bindings/ui.lm2#L20182)
- [`ui\nk_rgb_hex`](../../docs/core_catalog/bindings/ui.lm2#L20183)
- [`ui\nk_rgb_iv`](../../docs/core_catalog/bindings/ui.lm2#L20184)
- [`ui\nk_rgba`](../../docs/core_catalog/bindings/ui.lm2#L20185)
- [`ui\nk_rgba_bv`](../../docs/core_catalog/bindings/ui.lm2#L20186)
- [`ui\nk_rgba_cf`](../../docs/core_catalog/bindings/ui.lm2#L20187)
- [`ui\nk_rgba_f`](../../docs/core_catalog/bindings/ui.lm2#L20188)
- [`ui\nk_rgba_fv`](../../docs/core_catalog/bindings/ui.lm2#L20189)
- [`ui\nk_rgba_hex`](../../docs/core_catalog/bindings/ui.lm2#L20190)
- [`ui\nk_rgba_iv`](../../docs/core_catalog/bindings/ui.lm2#L20191)
- [`ui\nk_rgba_u32`](../../docs/core_catalog/bindings/ui.lm2#L20192)
- [`ui\nk_style_get_color_by_name`](../../docs/core_catalog/bindings/ui.lm2#L20264)
- [`ui\nk_style_item_color`](../../docs/core_catalog/bindings/ui.lm2#L20266)
- [`ui\nk_style_pop_color`](../../docs/core_catalog/bindings/ui.lm2#L20272)
- [`ui\nk_style_push_color`](../../docs/core_catalog/bindings/ui.lm2#L20278)

### Состояние стиля

Настройки стиля применяются к следующим элементам; временные изменения образуют пары push/pop.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`) | Контекст, в котором устанавливается стиль или курсор. |
| `arg2` (`table`) | Входная таблица из NK_COLOR_COUNT цветов для style_from_table. |
| `arg2` (`cursors`), `arg2` (`cursor`), `arg3` (`c`), `arg2` (`c`) | Load_all_cursors читает массив из NK_CURSOR_COUNT структур nk_cursor. Load_cursor получает ID cursor и описание c; set_cursor получает ID в своём c. |
| `arg1`, `arg2`, `arg3` | В style_push_* arg1 — контекст, arg2 — адрес изменяемого поля, arg3 — новое значение соответствующего типа. Парный pop получает arg1 и восстанавливает поле. |

- [`ui\nk_style_default`](../../docs/core_catalog/bindings/ui.lm2#L20262)
- [`ui\nk_style_from_table`](../../docs/core_catalog/bindings/ui.lm2#L20263)
- [`ui\nk_style_load_all_cursors`](../../docs/core_catalog/bindings/ui.lm2#L20270)
- [`ui\nk_style_load_cursor`](../../docs/core_catalog/bindings/ui.lm2#L20271)
- [`ui\nk_style_pop_flags`](../../docs/core_catalog/bindings/ui.lm2#L20273)
- [`ui\nk_style_pop_float`](../../docs/core_catalog/bindings/ui.lm2#L20274)
- [`ui\nk_style_pop_style_item`](../../docs/core_catalog/bindings/ui.lm2#L20276)
- [`ui\nk_style_pop_vec2`](../../docs/core_catalog/bindings/ui.lm2#L20277)
- [`ui\nk_style_push_flags`](../../docs/core_catalog/bindings/ui.lm2#L20279)
- [`ui\nk_style_push_float`](../../docs/core_catalog/bindings/ui.lm2#L20280)
- [`ui\nk_style_push_style_item`](../../docs/core_catalog/bindings/ui.lm2#L20282)
- [`ui\nk_style_push_vec2`](../../docs/core_catalog/bindings/ui.lm2#L20283)
- [`ui\nk_style_set_cursor`](../../docs/core_catalog/bindings/ui.lm2#L20284)

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
