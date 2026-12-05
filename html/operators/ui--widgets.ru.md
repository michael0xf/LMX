# Элементы управления

Элементы управления — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Элемент управления получает текущее состояние и возвращает результат взаимодействия. Разместите его в активном окне или контейнере, передайте редактируемое значение и обработайте изменение; выпадающие списки и popup добавляют собственную область содержимого.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L12) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L1293) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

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

- [`ui\mu_begin_treenode_ex`](../../docs/core_catalog/bindings/ui.lm2#L19757)
- [`ui\mu_end_treenode`](../../docs/core_catalog/bindings/ui.lm2#L19773)
- [`ui\mu_header_ex`](../../docs/core_catalog/bindings/ui.lm2#L19779)
- [`ui\nk_tree_element_pop`](../../docs/core_catalog/bindings/ui.lm2#L20319)
- [`ui\nk_tree_element_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L20320)
- [`ui\nk_tree_pop`](../../docs/core_catalog/bindings/ui.lm2#L20322)
- [`ui\nk_tree_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L20323)
- [`ui\nk_tree_state_pop`](../../docs/core_catalog/bindings/ui.lm2#L20325)
- [`ui\nk_tree_state_push`](../../docs/core_catalog/bindings/ui.lm2#L20326)

### Кнопки и переключатели

Кнопка сообщает об активации, а переключатель редактирует состояние выбора.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст, в котором создаётся кнопка или учитывается событие мыши. |
| `label`, `icon`, `opt`, `state`, `arg2` (`color`) | Microui получает подпись, ID значка и параметры; checkbox обновляет state через указатель. Nk_button_color получает цвет кнопки. |
| `arg2` (`behavior`) | Режим реакции кнопок NK_BUTTON_DEFAULT или NK_BUTTON_REPEATER; push/pop временно меняет его. |
| `arg2` (`id`), `x`, `y`, `down` | Input_button получает ID кнопки мыши, координаты и новое состояние down. |

- [`ui\mu_button_ex`](../../docs/core_catalog/bindings/ui.lm2#L19760)
- [`ui\mu_checkbox`](../../docs/core_catalog/bindings/ui.lm2#L19762)
- [`ui\nk_button_color`](../../docs/core_catalog/bindings/ui.lm2#L19839)
- [`ui\nk_button_pop_behavior`](../../docs/core_catalog/bindings/ui.lm2#L19848)
- [`ui\nk_button_push_behavior`](../../docs/core_catalog/bindings/ui.lm2#L19849)
- [`ui\nk_button_set_behavior`](../../docs/core_catalog/bindings/ui.lm2#L19850)
- [`ui\nk_input_button`](../../docs/core_catalog/bindings/ui.lm2#L20042) — Передать состояние заданной кнопки мыши.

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

- [`ui\mu_number_ex`](../../docs/core_catalog/bindings/ui.lm2#L19798)
- [`ui\mu_slider_ex`](../../docs/core_catalog/bindings/ui.lm2#L19811)
- [`ui\nk_color_pick`](../../docs/core_catalog/bindings/ui.lm2#L19897)
- [`ui\nk_color_picker`](../../docs/core_catalog/bindings/ui.lm2#L19898)
- [`ui\nk_knob_float`](../../docs/core_catalog/bindings/ui.lm2#L20071)
- [`ui\nk_knob_int`](../../docs/core_catalog/bindings/ui.lm2#L20072)
- [`ui\nk_prog`](../../docs/core_catalog/bindings/ui.lm2#L20156)
- [`ui\nk_progress`](../../docs/core_catalog/bindings/ui.lm2#L20157)
- [`ui\nk_property_double`](../../docs/core_catalog/bindings/ui.lm2#L20158)
- [`ui\nk_property_float`](../../docs/core_catalog/bindings/ui.lm2#L20159)
- [`ui\nk_property_int`](../../docs/core_catalog/bindings/ui.lm2#L20160)
- [`ui\nk_propertyd`](../../docs/core_catalog/bindings/ui.lm2#L20161)
- [`ui\nk_propertyf`](../../docs/core_catalog/bindings/ui.lm2#L20162)
- [`ui\nk_propertyi`](../../docs/core_catalog/bindings/ui.lm2#L20163)
- [`ui\nk_slide_float`](../../docs/core_catalog/bindings/ui.lm2#L20207)
- [`ui\nk_slide_int`](../../docs/core_catalog/bindings/ui.lm2#L20208)
- [`ui\nk_slider_float`](../../docs/core_catalog/bindings/ui.lm2#L20209)
- [`ui\nk_slider_int`](../../docs/core_catalog/bindings/ui.lm2#L20210)

### Состояние и размеры элемента

Запросы читают область и взаимодействие с элементом; настройки управляют его доступностью.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg2` (`ctx`), `arg1` (`ctx`) | Контекст текущего элемента; disable_begin/end временно запрещает взаимодействие с вложенными элементами. |
| `id`, `rect`, `opt` | Mu_update_control получает ID, прямоугольник и параметры элемента для обновления взаимодействия с ним. |
| `arg1` (`bounds`) | Nk_widget записывает выделенный элементу прямоугольник в выходной bounds. |
| `arg2` (`btn`), `down` | Выбранная кнопка мыши и проверяемое состояние нажатия. |

- [`ui\mu_update_control`](../../docs/core_catalog/bindings/ui.lm2#L19815)
- [`ui\nk_widget`](../../docs/core_catalog/bindings/ui.lm2#L20343)
- [`ui\nk_widget_disable_begin`](../../docs/core_catalog/bindings/ui.lm2#L20345)
- [`ui\nk_widget_disable_end`](../../docs/core_catalog/bindings/ui.lm2#L20346)
- [`ui\nk_widget_has_mouse_click_down`](../../docs/core_catalog/bindings/ui.lm2#L20347)
- [`ui\nk_widget_height`](../../docs/core_catalog/bindings/ui.lm2#L20348)
- [`ui\nk_widget_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L20349)
- [`ui\nk_widget_is_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L20350)
- [`ui\nk_widget_width`](../../docs/core_catalog/bindings/ui.lm2#L20353)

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

- [`ui\nk_chart_add_slot`](../../docs/core_catalog/bindings/ui.lm2#L19859)
- [`ui\nk_chart_add_slot_colored`](../../docs/core_catalog/bindings/ui.lm2#L19860)
- [`ui\nk_chart_begin`](../../docs/core_catalog/bindings/ui.lm2#L19861)
- [`ui\nk_chart_begin_colored`](../../docs/core_catalog/bindings/ui.lm2#L19862)
- [`ui\nk_chart_end`](../../docs/core_catalog/bindings/ui.lm2#L19863)
- [`ui\nk_chart_push`](../../docs/core_catalog/bindings/ui.lm2#L19864)
- [`ui\nk_chart_push_slot`](../../docs/core_catalog/bindings/ui.lm2#L19865)
- [`ui\nk_plot`](../../docs/core_catalog/bindings/ui.lm2#L20149)
- [`ui\nk_plot_function`](../../docs/core_catalog/bindings/ui.lm2#L20150)
- [`ui\nk_value_bool`](../../docs/core_catalog/bindings/ui.lm2#L20332)
- [`ui\nk_value_color_byte`](../../docs/core_catalog/bindings/ui.lm2#L20333)
- [`ui\nk_value_color_float`](../../docs/core_catalog/bindings/ui.lm2#L20334)
- [`ui\nk_value_color_hex`](../../docs/core_catalog/bindings/ui.lm2#L20335)
- [`ui\nk_value_float`](../../docs/core_catalog/bindings/ui.lm2#L20336)
- [`ui\nk_value_int`](../../docs/core_catalog/bindings/ui.lm2#L20337)
- [`ui\nk_value_uint`](../../docs/core_catalog/bindings/ui.lm2#L20338)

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

- [`ui\nk_combo`](../../docs/core_catalog/bindings/ui.lm2#L19902)
- [`ui\nk_combo_begin_color`](../../docs/core_catalog/bindings/ui.lm2#L19903)
- [`ui\nk_combo_callback`](../../docs/core_catalog/bindings/ui.lm2#L19912)
- [`ui\nk_combo_close`](../../docs/core_catalog/bindings/ui.lm2#L19913)
- [`ui\nk_combo_end`](../../docs/core_catalog/bindings/ui.lm2#L19914)
- [`ui\nk_combo_separator`](../../docs/core_catalog/bindings/ui.lm2#L19921)
- [`ui\nk_combobox`](../../docs/core_catalog/bindings/ui.lm2#L19923)
- [`ui\nk_combobox_callback`](../../docs/core_catalog/bindings/ui.lm2#L19924)
- [`ui\nk_combobox_separator`](../../docs/core_catalog/bindings/ui.lm2#L19925)
- [`ui\nk_do_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L19937)
- [`ui\nk_do_tooltip_delay`](../../docs/core_catalog/bindings/ui.lm2#L19938)
- [`ui\nk_do_tooltip_delay_clicked`](../../docs/core_catalog/bindings/ui.lm2#L19939)
- [`ui\nk_menu_close`](../../docs/core_catalog/bindings/ui.lm2#L20130)
- [`ui\nk_menu_end`](../../docs/core_catalog/bindings/ui.lm2#L20131)
- [`ui\nk_menubar_begin`](../../docs/core_catalog/bindings/ui.lm2#L20138)
- [`ui\nk_menubar_end`](../../docs/core_catalog/bindings/ui.lm2#L20139)
- [`ui\nk_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L20309)
- [`ui\nk_tooltip_begin`](../../docs/core_catalog/bindings/ui.lm2#L20310)
- [`ui\nk_tooltip_begin_offset`](../../docs/core_catalog/bindings/ui.lm2#L20311)
- [`ui\nk_tooltip_end`](../../docs/core_catalog/bindings/ui.lm2#L20312)
- [`ui\nk_tooltip_offset`](../../docs/core_catalog/bindings/ui.lm2#L20313)
- [`ui\nk_tooltipf`](../../docs/core_catalog/bindings/ui.lm2#L20314)
- [`ui\nk_tooltipf_offset`](../../docs/core_catalog/bindings/ui.lm2#L20315)
- [`ui\nk_tooltipfv`](../../docs/core_catalog/bindings/ui.lm2#L20316)
- [`ui\nk_tooltipfv_offset`](../../docs/core_catalog/bindings/ui.lm2#L20317)

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
