# Размещение и размеры

Размещение и размеры — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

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

- `ui\mu_begin_panel_ex`
- `ui\mu_end_panel`
- `ui\mu_layout_begin_column`
- `ui\mu_layout_end_column`
- `ui\mu_layout_height`
- `ui\mu_layout_next`
- `ui\mu_layout_row`
- `ui\mu_layout_set_next`
- `ui\mu_layout_width`
- `ui\nk_layout_ratio_from_pixel` — Вычислить долю размера окна по размеру в пикселях.
- `ui\nk_layout_reset_min_row_height` — Сбросить минимальную высоту строки к `font_height + text_padding + padding`.
- `ui\nk_layout_row` — Задать столбцы строки массивом размеров или долей ширины окна.
- `ui\nk_layout_row_begin` — Начать динамическую или фиксированную строку с заданными высотой и столбцами.
- `ui\nk_layout_row_dynamic` — Равномерно распределить ширину строки между `cols` виджетами.
- `ui\nk_layout_row_end` — Завершить ранее начатую строку.
- `ui\nk_layout_row_push`
- `ui\nk_layout_row_static` — Разместить в строке `cols` виджетов одинаковой ширины `item_width`.
- `ui\nk_layout_row_template_begin`
- `ui\nk_layout_row_template_end`
- `ui\nk_layout_row_template_push_dynamic`
- `ui\nk_layout_row_template_push_static`
- `ui\nk_layout_row_template_push_variable`
- `ui\nk_layout_set_min_row_height` — Установить минимальную высоту строки.
- `ui\nk_layout_space_begin`
- `ui\nk_layout_space_bounds`
- `ui\nk_layout_space_end`
- `ui\nk_layout_space_push`
- `ui\nk_layout_space_to_local`
- `ui\nk_layout_space_to_screen`
- `ui\nk_layout_widget_bounds` — Получить ширину следующей строки, выделяемой функцией компоновки.
- `ui\nk_push_scissor`
- `ui\nk_spacer`
- `ui\nk_spacing`
- `ui\nk_widget_bounds`
- `ui\nk_widget_position`
- `ui\nk_widget_size`
- `ui\nk_window_get_bounds`
- `ui\nk_window_get_content_region_size`
- `ui\nk_window_get_panel`
- `ui\nk_window_get_position`
- `ui\nk_window_get_size`
- `ui\nk_window_set_bounds`
- `ui\nk_window_set_position`
- `ui\nk_window_set_size`

### Видимая область и прокрутка

Ограничение области и смещение прокрутки определяют видимую часть содержимого.

- `ui\mu_check_clip`
- `ui\mu_input_scroll`
- `ui\mu_set_clip`
- `ui\nk_group_get_scroll`
- `ui\nk_group_scrolled_begin`
- `ui\nk_group_scrolled_end`
- `ui\nk_group_scrolled_offset_begin`
- `ui\nk_group_set_scroll`
- `ui\nk_input_scroll` — Передать последнее значение прокрутки мыши.
- `ui\nk_popup_get_scroll`
- `ui\nk_popup_set_scroll`
- `ui\nk_window_get_scroll`
- `ui\nk_window_set_scroll`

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
