# Размещение и размеры

Размещение и размеры — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Размещение делит доступную область на строки, столбцы и вложенные контейнеры. Перед добавлением элементов задают размеры и правила строки; clip ограничивает видимую часть, а прокрутка смещает содержимое внутри области.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_microui.lm3) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_nuklear.lm3) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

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

- [`ui\mu_begin_panel_ex`](../../docs/core_catalog/bindings/graphics_microui.lm3#L588)
- [`ui\mu_end_panel`](../../docs/core_catalog/bindings/graphics_microui.lm3#L818)
- [`ui\mu_layout_begin_column`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1053)
- [`ui\mu_layout_end_column`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1065)
- [`ui\mu_layout_height`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1077)
- [`ui\mu_layout_next`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1090)
- [`ui\mu_layout_row`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1102)
- [`ui\mu_layout_set_next`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1117)
- [`ui\mu_layout_width`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1131)
- [`ui\nk_layout_ratio_from_pixel`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8937) — Вычислить долю размера окна по размеру в пикселях.
- [`ui\nk_layout_reset_min_row_height`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8950) — Сбросить минимальную высоту строки к `font_height + text_padding + padding`.
- [`ui\nk_layout_row`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8962) — Задать столбцы строки массивом размеров или долей ширины окна.
- [`ui\nk_layout_row_begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8978) — Начать динамическую или фиксированную строку с заданными высотой и столбцами.
- [`ui\nk_layout_row_dynamic`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8993) — Равномерно распределить ширину строки между `cols` виджетами.
- [`ui\nk_layout_row_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9007) — Завершить ранее начатую строку.
- [`ui\nk_layout_row_push`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9019)
- [`ui\nk_layout_row_static`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9032) — Разместить в строке `cols` виджетов одинаковой ширины `item_width`.
- [`ui\nk_layout_row_template_begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9047)
- [`ui\nk_layout_row_template_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9060)
- [`ui\nk_layout_row_template_push_dynamic`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9072)
- [`ui\nk_layout_row_template_push_static`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9084)
- [`ui\nk_layout_row_template_push_variable`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9097)
- [`ui\nk_layout_set_min_row_height`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9110) — Установить минимальную высоту строки.
- [`ui\nk_layout_space_begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9123)
- [`ui\nk_layout_space_bounds`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9138)
- [`ui\nk_layout_space_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9150)
- [`ui\nk_layout_space_push`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9162)
- [`ui\nk_layout_space_to_local`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9201)
- [`ui\nk_layout_space_to_screen`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9214)
- [`ui\nk_layout_widget_bounds`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9227) — Получить ширину следующей строки, выделяемой функцией компоновки.
- [`ui\nk_push_scissor`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10104)
- [`ui\nk_spacer`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10758)
- [`ui\nk_spacing`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10770)
- [`ui\nk_widget_bounds`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12615)
- [`ui\nk_widget_position`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12702)
- [`ui\nk_widget_size`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12714)
- [`ui\nk_window_get_bounds`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12793)
- [`ui\nk_window_get_content_region_size`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12853)
- [`ui\nk_window_get_panel`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12877)
- [`ui\nk_window_get_position`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12889)
- [`ui\nk_window_get_size`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12915)
- [`ui\nk_window_set_bounds`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L13027)
- [`ui\nk_window_set_position`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L13054)
- [`ui\nk_window_set_size`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L13082)

### Видимая область и прокрутка

Ограничение области и смещение прокрутки определяют видимую часть содержимого.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст, содержащий окно, группу или всплывающее окно. |
| `r`, `rect` | Прямоугольник для проверки пересечения с областью отсечения или установки нового отсечения. |
| `x`, `y`, `val` | Входное смещение колеса/прокрутки: отдельные компоненты x/y в Microui, вектор val в Nuklear. |
| `id`, `title`, `arg4` (`flags`), `flags` | Id/title выбирает группу, flags задаёт её свойства при начале. |
| `x_offset`, `y_offset`, `off` (`scroll`), `offset_x`, `offset_y` | Get_* записывает текущую прокрутку через выходные указатели, set_* получает новые значения. Group_scrolled_begin/offset_begin читает и обновляет предоставленное состояние прокрутки. |

- [`ui\mu_check_clip`](../../docs/core_catalog/bindings/graphics_microui.lm3#L672)
- [`ui\mu_input_scroll`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1013)
- [`ui\mu_set_clip`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1323)
- [`ui\nk_group_get_scroll`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7920)
- [`ui\nk_group_scrolled_begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7935)
- [`ui\nk_group_scrolled_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7950)
- [`ui\nk_group_scrolled_offset_begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7962)
- [`ui\nk_group_set_scroll`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7978)
- [`ui\nk_input_scroll`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8687) — Передать последнее значение прокрутки мыши.
- [`ui\nk_popup_get_scroll`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9923)
- [`ui\nk_popup_set_scroll`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9937)
- [`ui\nk_window_get_scroll`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12901)
- [`ui\nk_window_set_scroll`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L13068)

<a id="example-capi_05763b940ffc14fe"></a>
#### Пример: `ui\mu_check_clip`

Прямоугольник [20,20,2,2] полностью отсекается областью [0,0,10,10].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_microui\capi_05763b940ffc14fe(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `ctx` | Живой `mu_Context` с непустым стеком отсечения, вершина которого задаёт `x = 0`, `y = 0`, `w = 10`, `h = 10`. |
| `r` | Передаваемый по значению `mu_Rect` с `x = 20`, `y = 20`, `w = 2`, `h = 2` и размещением полей по выбранному ABI. |

В проверке примера ожидается: `2`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_microui.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_microui.help.lmx#L63)


[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
