# Размещение и размеры

Размещение и размеры — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Размещение делит доступную область на строки, столбцы и вложенные контейнеры. Перед добавлением элементов задают размеры и правила строки; clip ограничивает видимую часть, а прокрутка смещает содержимое внутри области.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L12) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L1293) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

<a id="purpose-layout"></a>
## Размещение и размеры

### Строки, столбцы и контейнеры

Правила размещения распределяют доступную область между последующими элементами.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст, в котором строится размещение элементов и выбирается текущее окно. |
| `name`, `opt` | Name выбирает окно/панель; opt задаёт свойства панели Microui. |
| `height`, `width`, `pixel_width`, `row_height`, `item_width`, `row_height` (`height`), `min_width` | Размеры элементов и строк. Static-ширина задаётся в пикселях; min_width ограничивает переменную колонку снизу. Ratio_from_pixel переводит pixel_width в долю доступной ширины. |
| `items`, `widths`, `arg2` (`fmt`), `cols`, `ratio`, `fmt`, `value` (`ratio_or_width`) | Items/cols — число колонок, widths/ratio — их ширины. NK_STATIC использует пиксели, NK_DYNAMIC — доли ширины; row_push получает соответствующее value. |
| `r`, `relative` | Mu_layout_set_next получает следующий прямоугольник r; relative выбирает смещение относительно текущей раскладки. |
| `widget_count`, `bounds` (`rect`), `bounds` | Layout_space_begin задаёт высоту области и число элементов; push получает прямоугольник элемента. Window_set_bounds задаёт прямоугольник окна. |
| `vec`, `pos`, `size` | Входной вектор для преобразования локальных/экранных координат либо новая позиция/размер именованного окна. |
| `arg1` (`b`), `arg2` (`r`) | Nk_push_scissor добавляет прямоугольник отсечения r в буфер команд b. |

- [`ui\mu_begin_panel_ex`](../../docs/core_catalog/bindings/ui.lm2#L19755)
- [`ui\mu_end_panel`](../../docs/core_catalog/bindings/ui.lm2#L19771)
- [`ui\mu_layout_begin_column`](../../docs/core_catalog/bindings/ui.lm2#L19789)
- [`ui\mu_layout_end_column`](../../docs/core_catalog/bindings/ui.lm2#L19790)
- [`ui\mu_layout_height`](../../docs/core_catalog/bindings/ui.lm2#L19791)
- [`ui\mu_layout_next`](../../docs/core_catalog/bindings/ui.lm2#L19792)
- [`ui\mu_layout_row`](../../docs/core_catalog/bindings/ui.lm2#L19793)
- [`ui\mu_layout_set_next`](../../docs/core_catalog/bindings/ui.lm2#L19794)
- [`ui\mu_layout_width`](../../docs/core_catalog/bindings/ui.lm2#L19795)
- [`ui\nk_layout_ratio_from_pixel`](../../docs/core_catalog/bindings/ui.lm2#L20085) — Вычислить долю размера окна по размеру в пикселях.
- [`ui\nk_layout_reset_min_row_height`](../../docs/core_catalog/bindings/ui.lm2#L20086) — Сбросить минимальную высоту строки к `font_height + text_padding + padding`.
- [`ui\nk_layout_row`](../../docs/core_catalog/bindings/ui.lm2#L20087) — Задать столбцы строки массивом размеров или долей ширины окна.
- [`ui\nk_layout_row_begin`](../../docs/core_catalog/bindings/ui.lm2#L20088) — Начать динамическую или фиксированную строку с заданными высотой и столбцами.
- [`ui\nk_layout_row_dynamic`](../../docs/core_catalog/bindings/ui.lm2#L20089) — Равномерно распределить ширину строки между `cols` виджетами.
- [`ui\nk_layout_row_end`](../../docs/core_catalog/bindings/ui.lm2#L20090) — Завершить ранее начатую строку.
- [`ui\nk_layout_row_push`](../../docs/core_catalog/bindings/ui.lm2#L20091)
- [`ui\nk_layout_row_static`](../../docs/core_catalog/bindings/ui.lm2#L20092) — Разместить в строке `cols` виджетов одинаковой ширины `item_width`.
- [`ui\nk_layout_row_template_begin`](../../docs/core_catalog/bindings/ui.lm2#L20093)
- [`ui\nk_layout_row_template_end`](../../docs/core_catalog/bindings/ui.lm2#L20094)
- [`ui\nk_layout_row_template_push_dynamic`](../../docs/core_catalog/bindings/ui.lm2#L20095)
- [`ui\nk_layout_row_template_push_static`](../../docs/core_catalog/bindings/ui.lm2#L20096)
- [`ui\nk_layout_row_template_push_variable`](../../docs/core_catalog/bindings/ui.lm2#L20097)
- [`ui\nk_layout_set_min_row_height`](../../docs/core_catalog/bindings/ui.lm2#L20098) — Установить минимальную высоту строки.
- [`ui\nk_layout_space_begin`](../../docs/core_catalog/bindings/ui.lm2#L20099)
- [`ui\nk_layout_space_bounds`](../../docs/core_catalog/bindings/ui.lm2#L20100)
- [`ui\nk_layout_space_end`](../../docs/core_catalog/bindings/ui.lm2#L20101)
- [`ui\nk_layout_space_push`](../../docs/core_catalog/bindings/ui.lm2#L20102)
- [`ui\nk_layout_space_to_local`](../../docs/core_catalog/bindings/ui.lm2#L20105)
- [`ui\nk_layout_space_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L20106)
- [`ui\nk_layout_widget_bounds`](../../docs/core_catalog/bindings/ui.lm2#L20107) — Получить ширину следующей строки, выделяемой функцией компоновки.
- [`ui\nk_push_scissor`](../../docs/core_catalog/bindings/ui.lm2#L20165)
- [`ui\nk_spacer`](../../docs/core_catalog/bindings/ui.lm2#L20211)
- [`ui\nk_spacing`](../../docs/core_catalog/bindings/ui.lm2#L20212)
- [`ui\nk_widget_bounds`](../../docs/core_catalog/bindings/ui.lm2#L20344)
- [`ui\nk_widget_position`](../../docs/core_catalog/bindings/ui.lm2#L20351)
- [`ui\nk_widget_size`](../../docs/core_catalog/bindings/ui.lm2#L20352)
- [`ui\nk_window_get_bounds`](../../docs/core_catalog/bindings/ui.lm2#L20358)
- [`ui\nk_window_get_content_region_size`](../../docs/core_catalog/bindings/ui.lm2#L20363)
- [`ui\nk_window_get_panel`](../../docs/core_catalog/bindings/ui.lm2#L20365)
- [`ui\nk_window_get_position`](../../docs/core_catalog/bindings/ui.lm2#L20366)
- [`ui\nk_window_get_size`](../../docs/core_catalog/bindings/ui.lm2#L20368)
- [`ui\nk_window_set_bounds`](../../docs/core_catalog/bindings/ui.lm2#L20377)
- [`ui\nk_window_set_position`](../../docs/core_catalog/bindings/ui.lm2#L20379)
- [`ui\nk_window_set_size`](../../docs/core_catalog/bindings/ui.lm2#L20381)

### Видимая область и прокрутка

Ограничение области и смещение прокрутки определяют видимую часть содержимого.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст, содержащий окно, группу или всплывающее окно. |
| `r`, `rect` | Прямоугольник для проверки пересечения с областью отсечения или установки нового отсечения. |
| `x`, `y`, `val` | Входное смещение колеса/прокрутки: отдельные компоненты x/y в Microui, вектор val в Nuklear. |
| `id`, `title`, `arg4` (`flags`), `flags` | Id/title выбирает группу, flags задаёт её свойства при начале. |
| `x_offset`, `y_offset`, `off` (`scroll`), `offset_x`, `offset_y` | Get_* записывает текущую прокрутку через выходные указатели, set_* получает новые значения. Group_scrolled_begin/offset_begin читает и обновляет предоставленное состояние прокрутки. |

- [`ui\mu_check_clip`](../../docs/core_catalog/bindings/ui.lm2#L19761)
- [`ui\mu_input_scroll`](../../docs/core_catalog/bindings/ui.lm2#L19786)
- [`ui\mu_set_clip`](../../docs/core_catalog/bindings/ui.lm2#L19809)
- [`ui\nk_group_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L20011)
- [`ui\nk_group_scrolled_begin`](../../docs/core_catalog/bindings/ui.lm2#L20012)
- [`ui\nk_group_scrolled_end`](../../docs/core_catalog/bindings/ui.lm2#L20013)
- [`ui\nk_group_scrolled_offset_begin`](../../docs/core_catalog/bindings/ui.lm2#L20014)
- [`ui\nk_group_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L20015)
- [`ui\nk_input_scroll`](../../docs/core_catalog/bindings/ui.lm2#L20068) — Передать последнее значение прокрутки мыши.
- [`ui\nk_popup_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L20154)
- [`ui\nk_popup_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L20155)
- [`ui\nk_window_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L20367)
- [`ui\nk_window_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L20380)

<a id="example-capi_05763b940ffc14fe"></a>
#### Пример: `ui\mu_check_clip`

Прямоугольник [20,20,2,2] полностью отсекается областью [0,0,10,10].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: ui\microui\prepared\mu_check_clip(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `ctx` | Живой `mu_Context` с непустым стеком отсечения, вершина которого задаёт `x = 0`, `y = 0`, `w = 10`, `h = 10`. |
| `r` | Передаваемый по значению `mu_Rect` с `x = 20`, `y = 20`, `w = 2`, `h = 2` и размещением полей по выбранному ABI. |

В проверке примера ожидается: `2`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_microui.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_microui.help.lmx#L64)


[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
