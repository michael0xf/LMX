# Элементы управления

Элементы управления — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Элемент управления получает текущее состояние и возвращает результат взаимодействия. Разместите его в активном окне или контейнере, передайте редактируемое значение и обработайте изменение; выпадающие списки и popup добавляют собственную область содержимого.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L9) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L1164) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

<a id="purpose-widgets"></a>
## Элементы управления

### Деревья и раскрываемые разделы

Узел дерева или заголовок раскрывает вложенную область элементов.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст дерева; каждому успешному push/begin соответствует pop/end. |
| `label`, `opt`, `arg2` (`type`), `title` | Текст узла и вид элемента дерева; opt задаёт параметры Microui. |
| `initial_state`, `selected`, `state` | Initial_state задаёт начальную свёрнутость. State и selected передаются указателями: элемент читает и обновляет раскрытие и выделение. |
| `hash`, `len`, `seed`, `seed` (`line`) | Входные len байтов hash и seed формируют стабильный ID узла, независимый от отображаемого заголовка. |

- [`ui\mu_begin_treenode_ex`](../../docs/core_catalog/bindings/ui.lm2#L280)
- [`ui\mu_end_treenode`](../../docs/core_catalog/bindings/ui.lm2#L492)
- [`ui\mu_header_ex`](../../docs/core_catalog/bindings/ui.lm2#L285)
- [`ui\nk_tree_element_pop`](../../docs/core_catalog/bindings/ui.lm2#L6131)
- [`ui\nk_tree_element_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L2572)
- [`ui\nk_tree_pop`](../../docs/core_catalog/bindings/ui.lm2#L6136)
- [`ui\nk_tree_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L2636)
- [`ui\nk_tree_state_pop`](../../docs/core_catalog/bindings/ui.lm2#L6141)
- [`ui\nk_tree_state_push`](../../docs/core_catalog/bindings/ui.lm2#L2586)

### Кнопки и переключатели

Кнопка сообщает об активации, а переключатель редактирует состояние выбора.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст, в котором создаётся кнопка или учитывается событие мыши. |
| `label`, `icon`, `opt`, `state`, `arg2` (`color`) | Microui получает подпись, ID значка и параметры; checkbox обновляет state через указатель. Nk_button_color получает цвет кнопки. |
| `arg2` (`behavior`) | Режим реакции кнопок NK_BUTTON_DEFAULT или NK_BUTTON_REPEATER; push/pop временно меняет его. |
| `arg2` (`id`), `x`, `y`, `down` | Input_button получает ID кнопки мыши, координаты и новое состояние down. |

- [`ui\mu_button_ex`](../../docs/core_catalog/bindings/ui.lm2#L324)
- [`ui\mu_checkbox`](../../docs/core_catalog/bindings/ui.lm2#L571)
- [`ui\nk_button_color`](../../docs/core_catalog/bindings/ui.lm2#L2697)
- [`ui\nk_button_pop_behavior`](../../docs/core_catalog/bindings/ui.lm2#L5846)
- [`ui\nk_button_push_behavior`](../../docs/core_catalog/bindings/ui.lm2#L2077)
- [`ui\nk_button_set_behavior`](../../docs/core_catalog/bindings/ui.lm2#L2082)
- [`ui\nk_input_button`](../../docs/core_catalog/bindings/ui.lm2#L2234) — Передать состояние заданной кнопки мыши.

### Числовые значения

Элемент задаёт диапазон и шаг изменения редактируемого значения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст числового элемента или выбора цвета. |
| `value`, `val` (`value`), `val`, `cur` | В *_slider, knob, property_* и progress указатель содержит текущее значение и принимает новое. Slide/propertyf/i/d/prog принимает значение напрямую и возвращает изменённое. |
| `step`, `low`, `high`, `min` (`min_value`), `max` (`max_value`), `step` (`value_step`), `min`, `max` | Границы допустимого диапазона и шаг изменения в единицах самого значения. |
| `fmt`, `opt`, `arg3` (`fmt`), `name` | Name — подпись property; fmt в Microui — формат числа, opt — параметры. Fmt у выбора цвета — NK_RGB или NK_RGBA. |
| `zero_direction`, `dead_zone_degrees`, `inc_per_pixel` | Inc_per_pixel — изменение значения на пиксель движения. Zero_direction задаёт направление нуля knob, dead_zone_degrees — размер неактивного сектора в градусах. |
| `arg2` (`color`) | Color_picker принимает цвет значением и возвращает выбранный; color_pick читает и обновляет цвет через указатель. Компоненты nk_colorf нормированы от 0 до 1. |
| `modifyable`, `modifyable` (`is_modifyable`) | Разрешает пользователю менять значение индикатора progress. |

- [`ui\mu_number_ex`](../../docs/core_catalog/bindings/ui.lm2#L388)
- [`ui\mu_slider_ex`](../../docs/core_catalog/bindings/ui.lm2#L420)
- [`ui\nk_color_pick`](../../docs/core_catalog/bindings/ui.lm2#L4606)
- [`ui\nk_color_picker`](../../docs/core_catalog/bindings/ui.lm2#L3492)
- [`ui\nk_knob_float`](../../docs/core_catalog/bindings/ui.lm2#L1744)
- [`ui\nk_knob_int`](../../docs/core_catalog/bindings/ui.lm2#L1984)
- [`ui\nk_prog`](../../docs/core_catalog/bindings/ui.lm2#L3715)
- [`ui\nk_progress`](../../docs/core_catalog/bindings/ui.lm2#L5258)
- [`ui\nk_property_double`](../../docs/core_catalog/bindings/ui.lm2#L3883)
- [`ui\nk_property_float`](../../docs/core_catalog/bindings/ui.lm2#L3942)
- [`ui\nk_property_int`](../../docs/core_catalog/bindings/ui.lm2#L4316)
- [`ui\nk_propertyd`](../../docs/core_catalog/bindings/ui.lm2#L3866)
- [`ui\nk_propertyf`](../../docs/core_catalog/bindings/ui.lm2#L3925)
- [`ui\nk_propertyi`](../../docs/core_catalog/bindings/ui.lm2#L4161)
- [`ui\nk_slide_float`](../../docs/core_catalog/bindings/ui.lm2#L1553)
- [`ui\nk_slide_int`](../../docs/core_catalog/bindings/ui.lm2#L1882)
- [`ui\nk_slider_float`](../../docs/core_catalog/bindings/ui.lm2#L1759)
- [`ui\nk_slider_int`](../../docs/core_catalog/bindings/ui.lm2#L1999)

### Состояние и размеры элемента

Запросы читают область и взаимодействие с элементом; настройки управляют его доступностью.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg2` (`ctx`), `arg1` (`ctx`) | Контекст текущего элемента; disable_begin/end временно запрещает взаимодействие с вложенными элементами. |
| `id`, `rect`, `opt` | Mu_update_control получает ID, прямоугольник и параметры элемента для обновления взаимодействия с ним. |
| `arg1` (`bounds`) | Nk_widget записывает выделенный элементу прямоугольник в выходной bounds. |
| `arg2` (`btn`), `down` | Выбранная кнопка мыши и проверяемое состояние нажатия. |

- [`ui\mu_update_control`](../../docs/core_catalog/bindings/ui.lm2#L446)
- [`ui\nk_widget`](../../docs/core_catalog/bindings/ui.lm2#L6272)
- [`ui\nk_widget_disable_begin`](../../docs/core_catalog/bindings/ui.lm2#L6453)
- [`ui\nk_widget_disable_end`](../../docs/core_catalog/bindings/ui.lm2#L6458)
- [`ui\nk_widget_has_mouse_click_down`](../../docs/core_catalog/bindings/ui.lm2#L2526)
- [`ui\nk_widget_height`](../../docs/core_catalog/bindings/ui.lm2#L6151)
- [`ui\nk_widget_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L6156)
- [`ui\nk_widget_is_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L2132)
- [`ui\nk_widget_width`](../../docs/core_catalog/bindings/ui.lm2#L6171)

### Графики и числовые индикаторы

График принимает последовательность значений, а индикатор отображает текущее значение.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст графика или текстового индикатора значения. |
| `arg2` (`type`), `count`, `min_value`, `max_value`, `num` (`count`), `min` (`min_value`), `max` (`max_value`) | Вид графика, число точек и границы шкалы. |
| `arg3` (`color`), `active` (`highlight`), `arg3` (`c`) | Цвет линии/столбцов и цвет активной точки; у value_color — выводимый цвет. |
| `arg2` (`value`), `arg3` (`slot`), `values`, `offset`, `arg3` (`value`) | Push добавляет одну точку value в slot; plot читает массив values. Offset задаёт начальную позицию циклического чтения массива. |
| `userdata`, `value_getter` | Plot_function вызывает value_getter с userdata и индексом точки вместо чтения готового массива. |
| `prefix`, `prefix` (`p`) | Текст перед выводимым значением. |

- [`ui\nk_chart_add_slot`](../../docs/core_catalog/bindings/ui.lm2#L2219)
- [`ui\nk_chart_add_slot_colored`](../../docs/core_catalog/bindings/ui.lm2#L2452)
- [`ui\nk_chart_begin`](../../docs/core_catalog/bindings/ui.lm2#L2205)
- [`ui\nk_chart_begin_colored`](../../docs/core_catalog/bindings/ui.lm2#L2436)
- [`ui\nk_chart_end`](../../docs/core_catalog/bindings/ui.lm2#L5851)
- [`ui\nk_chart_push`](../../docs/core_catalog/bindings/ui.lm2#L1467)
- [`ui\nk_chart_push_slot`](../../docs/core_catalog/bindings/ui.lm2#L1674)
- [`ui\nk_plot`](../../docs/core_catalog/bindings/ui.lm2#L2554)
- [`ui\nk_plot_function`](../../docs/core_catalog/bindings/ui.lm2#L2344)
- [`ui\nk_value_bool`](../../docs/core_catalog/bindings/ui.lm2#L4038)
- [`ui\nk_value_color_byte`](../../docs/core_catalog/bindings/ui.lm2#L4699)
- [`ui\nk_value_color_float`](../../docs/core_catalog/bindings/ui.lm2#L4704)
- [`ui\nk_value_color_hex`](../../docs/core_catalog/bindings/ui.lm2#L4709)
- [`ui\nk_value_float`](../../docs/core_catalog/bindings/ui.lm2#L3908)
- [`ui\nk_value_int`](../../docs/core_catalog/bindings/ui.lm2#L4043)
- [`ui\nk_value_uint`](../../docs/core_catalog/bindings/ui.lm2#L5601)

### Меню, popup и списки

Контейнер открывает область выбора и связывает её с текущим элементом интерфейса.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`), `ctx` | Контекст меню, раскрываемого списка или подсказки. |
| `items`, `count`, `items_separated_by_separator`, `separator` | Входные пункты: массив строк либо строка с separator. Count задаёт число пунктов. |
| `item_getter`, `userdata`, `arg3` (`userdata`) | Обработчик получает userdata и индекс, затем записывает указатель на текст пункта. |
| `selected` | Combo получает индекс значением и возвращает новый; combobox читает и обновляет selected через указатель. |
| `item_height`, `size`, `color` | Высота пункта и размер списка; combo_begin_color использует color для его свёрнутой кнопки. |
| `arg2` (`text`), `arg3` (`bounds`), `arg4` (`timer`), `timer`, `arg5` (`clicked`), `text` | Текст подсказки и область наведения. Delay-формы читают и обновляют timer между кадрами; clicked подавляет подсказку после нажатия и сбрасывается при движении мыши. |
| `width`, `arg2` (`width`), `arg3` (`position`), `arg4` (`offset`), `position`, `offset`, `arg2` (`position`), `arg3` (`offset`) | Ширина подсказки, её положение относительно опорной точки и дополнительное смещение. |
| `arg2` (`fmt`), `arg3` (`args`), `arg4` (`fmt`), `arg5` (`args`) | Формат и список значений для tooltipfv-форм. |
| `arg1`, `arg2`, `varargs` | Tooltipf: arg1 — контекст, arg2 — формат, varargs — значения. |
| `arg1`, `arg2`, `arg3`, `arg4`, `varargs` | Tooltipf_offset: arg1 — контекст, arg2 — положение, arg3 — смещение, arg4 — формат, varargs — значения. |

- [`ui\nk_combo`](../../docs/core_catalog/bindings/ui.lm2#L4129)
- [`ui\nk_combo_begin_color`](../../docs/core_catalog/bindings/ui.lm2#L3151)
- [`ui\nk_combo_callback`](../../docs/core_catalog/bindings/ui.lm2#L2048)
- [`ui\nk_combo_close`](../../docs/core_catalog/bindings/ui.lm2#L5861)
- [`ui\nk_combo_end`](../../docs/core_catalog/bindings/ui.lm2#L5866)
- [`ui\nk_combo_separator`](../../docs/core_catalog/bindings/ui.lm2#L4113)
- [`ui\nk_combobox`](../../docs/core_catalog/bindings/ui.lm2#L4193)
- [`ui\nk_combobox_callback`](../../docs/core_catalog/bindings/ui.lm2#L2065)
- [`ui\nk_combobox_separator`](../../docs/core_catalog/bindings/ui.lm2#L4348)
- [`ui\nk_do_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L4655)
- [`ui\nk_do_tooltip_delay`](../../docs/core_catalog/bindings/ui.lm2#L5443)
- [`ui\nk_do_tooltip_delay_clicked`](../../docs/core_catalog/bindings/ui.lm2#L5286)
- [`ui\nk_menu_close`](../../docs/core_catalog/bindings/ui.lm2#L5981)
- [`ui\nk_menu_end`](../../docs/core_catalog/bindings/ui.lm2#L5986)
- [`ui\nk_menubar_begin`](../../docs/core_catalog/bindings/ui.lm2#L5991)
- [`ui\nk_menubar_end`](../../docs/core_catalog/bindings/ui.lm2#L5996)
- [`ui\nk_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L6267)
- [`ui\nk_tooltip_begin`](../../docs/core_catalog/bindings/ui.lm2#L1527)
- [`ui\nk_tooltip_begin_offset`](../../docs/core_catalog/bindings/ui.lm2#L1714)
- [`ui\nk_tooltip_end`](../../docs/core_catalog/bindings/ui.lm2#L6126)
- [`ui\nk_tooltip_offset`](../../docs/core_catalog/bindings/ui.lm2#L4985)
- [`ui\nk_tooltipf`](../../docs/core_catalog/bindings/ui.lm2#L3849)
- [`ui\nk_tooltipf_offset`](../../docs/core_catalog/bindings/ui.lm2#L2291)
- [`ui\nk_tooltipfv`](../../docs/core_catalog/bindings/ui.lm2#L4945)
- [`ui\nk_tooltipfv_offset`](../../docs/core_catalog/bindings/ui.lm2#L2390)

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
